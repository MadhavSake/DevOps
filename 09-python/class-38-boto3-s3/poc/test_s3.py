"""Tests for s3_report.py and s3_sync.py. They run against moto, so no AWS account is needed.

Run:  python3 -m pytest -v
"""
import boto3
import pytest
from moto import mock_aws

from s3_report import bucket_stats, human, report
from s3_sync import apply_plan, plan_sync


@pytest.fixture
def s3():
    with mock_aws():
        client = boto3.client("s3", region_name="us-east-1")
        client.create_bucket(Bucket="test-bucket")
        yield client


def test_empty_bucket_has_no_objects(s3):
    assert bucket_stats(s3, "test-bucket") == (0, 0)


def test_bucket_stats_counts_objects_and_bytes(s3):
    s3.put_object(Bucket="test-bucket", Key="a.txt", Body=b"12345")
    s3.put_object(Bucket="test-bucket", Key="logs/b.txt", Body=b"123")
    assert bucket_stats(s3, "test-bucket") == (2, 8)
    assert bucket_stats(s3, "test-bucket", prefix="logs/") == (1, 3)


def test_pagination_counts_more_than_one_page(s3):
    for i in range(1105):
        s3.put_object(Bucket="test-bucket", Key=f"k/{i}", Body=b"x")
    assert bucket_stats(s3, "test-bucket")[0] == 1105


def test_report_marks_a_missing_bucket_instead_of_crashing(s3):
    results = report(s3, ["test-bucket", "does-not-exist-123"])
    assert results[0]["error"] is None
    assert results[1]["error"] == "NoSuchBucket"


def test_human_readable_sizes():
    assert human(512) == "512 B"
    assert human(2048) == "2.0 KB"
    assert human(5 * 1024 * 1024) == "5.0 MB"


def test_sync_plans_uploads_then_skips_unchanged_files(s3, tmp_path):
    (tmp_path / "index.html").write_text("<h1>hi</h1>")
    (tmp_path / "css").mkdir()
    (tmp_path / "css" / "style.css").write_text("body{}")

    plan = plan_sync(s3, tmp_path, "test-bucket", "site/")
    assert [a for a, _k, _p in plan] == ["upload", "upload"]
    assert apply_plan(s3, "test-bucket", plan) == 2

    plan_again = plan_sync(s3, tmp_path, "test-bucket", "site/")
    assert [a for a, _k, _p in plan_again] == ["skip", "skip"]

    (tmp_path / "index.html").write_text("<h1>changed text</h1>")
    plan_changed = plan_sync(s3, tmp_path, "test-bucket", "site/")
    actions = {key: action for action, key, _p in plan_changed}
    assert actions["site/index.html"] == "upload"
    assert actions["site/css/style.css"] == "skip"


def test_dry_run_does_not_upload(s3, tmp_path):
    (tmp_path / "a.txt").write_text("a")
    plan_sync(s3, tmp_path, "test-bucket")          # planning alone must change nothing
    assert bucket_stats(s3, "test-bucket") == (0, 0)
