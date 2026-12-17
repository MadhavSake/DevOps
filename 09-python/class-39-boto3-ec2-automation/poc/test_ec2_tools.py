"""Tests for ec2_tools.py. They use moto, so no AWS account is needed.

Run:  python3 -m pytest -v
"""
from datetime import datetime, timedelta, timezone

import boto3
import pytest
from moto import mock_aws

import ec2_tools


@pytest.fixture
def ec2():
    with mock_aws():
        yield boto3.client("ec2", region_name="us-east-1")


def launch(ec2, count, env, name="web"):
    image_id = ec2.describe_images()["Images"][0]["ImageId"]
    response = ec2.run_instances(
        ImageId=image_id,
        MinCount=count,
        MaxCount=count,
        InstanceType="t3.micro",
        TagSpecifications=[{
            "ResourceType": "instance",
            "Tags": [{"Key": "Environment", "Value": env}, {"Key": "Name", "Value": name}],
        }],
    )
    return [i["InstanceId"] for i in response["Instances"]]


def state_of(ec2, instance_id):
    reservations = ec2.describe_instances(InstanceIds=[instance_id])["Reservations"]
    return reservations[0]["Instances"][0]["State"]["Name"]


def test_tag_value_reads_a_tag_and_handles_missing_tags():
    tags = [{"Key": "Environment", "Value": "dev"}]
    assert ec2_tools.tag_value(tags, "Environment") == "dev"
    assert ec2_tools.tag_value(tags, "Owner") is None
    assert ec2_tools.tag_value(None, "Owner") is None


def test_age_days():
    now = datetime(2027, 1, 15, tzinfo=timezone.utc)
    assert ec2_tools.age_days(now - timedelta(days=10, hours=3), now) == 10


def test_list_instances_returns_tags_and_state(ec2):
    launch(ec2, 2, "dev")
    rows = ec2_tools.list_instances(ec2)
    assert len(rows) == 2
    assert {r["env"] for r in rows} == {"dev"}
    assert {r["state"] for r in rows} == {"running"}


def test_find_to_stop_matches_only_the_tag(ec2):
    dev_ids = launch(ec2, 2, "dev")
    launch(ec2, 1, "prod")
    assert sorted(ec2_tools.find_to_stop(ec2, "Environment", "dev")) == sorted(dev_ids)


def test_find_to_stop_requires_a_tag(ec2):
    with pytest.raises(ValueError):
        ec2_tools.find_to_stop(ec2, "", "")


def test_dry_run_stops_nothing(ec2):
    ids = launch(ec2, 2, "dev")
    planned = ec2_tools.stop_instances(ec2, ids, apply=False)
    assert sorted(planned) == sorted(ids)
    assert all(state_of(ec2, i) == "running" for i in ids)


def test_apply_stops_only_the_matching_instances(ec2):
    dev_ids = launch(ec2, 2, "dev")
    prod_ids = launch(ec2, 1, "prod")
    ids = ec2_tools.find_to_stop(ec2, "Environment", "dev")
    ec2_tools.stop_instances(ec2, ids, apply=True)
    assert all(state_of(ec2, i) == "stopped" for i in dev_ids)
    assert all(state_of(ec2, i) == "running" for i in prod_ids)


def test_unattached_volumes_and_unassociated_addresses(ec2):
    ec2.create_volume(AvailabilityZone="us-east-1a", Size=8, VolumeType="gp3")
    ec2.allocate_address(Domain="vpc")
    assert len(ec2_tools.unattached_volumes(ec2)) == 1
    assert len(ec2_tools.unassociated_addresses(ec2)) == 1


def test_parse_tag_accepts_key_value_and_rejects_bad_input():
    assert ec2_tools.parse_tag("Environment=dev") == ("Environment", "dev")
    with pytest.raises(Exception):
        ec2_tools.parse_tag("Environment")
    with pytest.raises(Exception):
        ec2_tools.parse_tag("=dev")
