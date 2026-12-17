#!/usr/bin/env python3
"""EC2 report and cleanup helper (the Week 8 automation project).

Commands:
  report   List instances with name, environment, type, state, and age.
  waste    List unattached EBS volumes and unassociated Elastic IPs (read-only).
  stop     Stop RUNNING instances that carry a tag, for example Environment=dev.
           It is a dry run unless you add --apply.

Examples:
  python3 ec2_tools.py report
  python3 ec2_tools.py waste --json
  python3 ec2_tools.py stop --tag Environment=dev            # shows the plan
  python3 ec2_tools.py stop --tag Environment=dev --apply    # really stops them

Exit codes: 0 ok, 1 an AWS call failed, 2 usage or credentials problem.
"""
import argparse
import json
import sys
from datetime import datetime, timezone

import boto3
from botocore.exceptions import ClientError, NoCredentialsError


def tag_value(tags, key):
    """Return the value of a tag, or None."""
    for tag in tags or []:
        if tag["Key"] == key:
            return tag["Value"]
    return None


def list_instances(ec2, states=("running", "stopped")):
    """Return a list of dicts for instances in the given states."""
    instances = []
    paginator = ec2.get_paginator("describe_instances")
    filters = [{"Name": "instance-state-name", "Values": list(states)}]
    for page in paginator.paginate(Filters=filters):
        for reservation in page["Reservations"]:
            for item in reservation["Instances"]:
                tags = item.get("Tags")
                instances.append({
                    "id": item["InstanceId"],
                    "name": tag_value(tags, "Name"),
                    "env": tag_value(tags, "Environment"),
                    "type": item["InstanceType"],
                    "state": item["State"]["Name"],
                    "launched": item["LaunchTime"],
                })
    return instances


def age_days(launched, now=None):
    now = now or datetime.now(timezone.utc)
    return (now - launched).days


def find_to_stop(ec2, tag_key, tag_val):
    """Return the IDs of RUNNING instances whose tag matches. A tag is always required."""
    if not tag_key or not tag_val:
        raise ValueError("a tag key and value are required")
    ids = []
    paginator = ec2.get_paginator("describe_instances")
    filters = [
        {"Name": f"tag:{tag_key}", "Values": [tag_val]},
        {"Name": "instance-state-name", "Values": ["running"]},
    ]
    for page in paginator.paginate(Filters=filters):
        for reservation in page["Reservations"]:
            ids.extend(i["InstanceId"] for i in reservation["Instances"])
    return ids


def stop_instances(ec2, ids, apply=False):
    """Stop the instances only when apply is True. Always returns the IDs it acted on or planned."""
    if ids and apply:
        ec2.stop_instances(InstanceIds=list(ids))
    return list(ids)


def unattached_volumes(ec2):
    volumes = []
    paginator = ec2.get_paginator("describe_volumes")
    for page in paginator.paginate(Filters=[{"Name": "status", "Values": ["available"]}]):
        for v in page["Volumes"]:
            volumes.append({"id": v["VolumeId"], "size_gb": v["Size"], "type": v["VolumeType"]})
    return volumes


def unassociated_addresses(ec2):
    return [
        {"ip": a["PublicIp"], "allocation_id": a.get("AllocationId")}
        for a in ec2.describe_addresses()["Addresses"]
        if "AssociationId" not in a
    ]


def parse_tag(text):
    if "=" not in text:
        raise argparse.ArgumentTypeError("use KEY=VALUE, for example Environment=dev")
    key, value = text.split("=", 1)
    if not key or not value:
        raise argparse.ArgumentTypeError("use KEY=VALUE, for example Environment=dev")
    return key, value


def build_parser():
    parser = argparse.ArgumentParser(description="EC2 report and cleanup helper")
    parser.add_argument("--profile")
    parser.add_argument("--region")
    sub = parser.add_subparsers(dest="command", required=True)

    report = sub.add_parser("report", help="list instances")
    report.add_argument("--json", action="store_true", dest="as_json")

    waste = sub.add_parser("waste", help="find unattached volumes and unused Elastic IPs")
    waste.add_argument("--json", action="store_true", dest="as_json")

    stop = sub.add_parser("stop", help="stop running instances that match a tag")
    stop.add_argument("--tag", required=True, type=parse_tag, help="KEY=VALUE, for example Environment=dev")
    stop.add_argument("--apply", action="store_true", help="really stop (default is a dry run)")
    return parser


def run(ec2, args):
    if args.command == "report":
        rows = list_instances(ec2)
        if args.as_json:
            print(json.dumps(rows, indent=2, default=str))
        else:
            print(f"{'ID':<20} {'NAME':<16} {'ENV':<8} {'TYPE':<10} {'STATE':<9} {'AGE':>5}")
            for r in rows:
                print(f"{r['id']:<20} {(r['name'] or '-'):<16} {(r['env'] or '-'):<8} "
                      f"{r['type']:<10} {r['state']:<9} {age_days(r['launched']):>4}d")
        return 0

    if args.command == "waste":
        result = {"unattached_volumes": unattached_volumes(ec2),
                  "unassociated_addresses": unassociated_addresses(ec2)}
        if args.as_json:
            print(json.dumps(result, indent=2))
        else:
            print("Unattached volumes:", result["unattached_volumes"] or "none")
            print("Unassociated Elastic IPs:", result["unassociated_addresses"] or "none")
        return 0

    key, value = args.tag
    ids = find_to_stop(ec2, key, value)
    if not ids:
        print(f"No running instances with {key}={value}.")
        return 0
    verb = "Stopping" if args.apply else "Would stop (dry run)"
    for instance_id in stop_instances(ec2, ids, apply=args.apply):
        print(f"{verb}: {instance_id}")
    if not args.apply:
        print("Add --apply to stop them.")
    return 0


def main(argv):
    args = build_parser().parse_args(argv)
    session = boto3.Session(profile_name=args.profile, region_name=args.region)
    ec2 = session.client("ec2")
    try:
        return run(ec2, args)
    except NoCredentialsError:
        print("No AWS credentials found.", file=sys.stderr)
        return 2
    except ClientError as exc:
        print(f"AWS error: {exc.response['Error']['Code']}: {exc.response['Error']['Message']}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
