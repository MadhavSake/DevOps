#!/usr/bin/env python3
"""Report the object count and size of S3 buckets (read-only).

Usage:
  python3 s3_report.py                  # all buckets
  python3 s3_report.py --bucket NAME    # one bucket
  python3 s3_report.py --prefix logs/ --bucket NAME

Exit codes: 0 ok, 1 at least one bucket could not be read, 2 usage or credentials problem.
"""
import argparse
import sys

import boto3
from botocore.exceptions import ClientError, NoCredentialsError


def bucket_stats(s3, bucket, prefix=""):
    """Return (object_count, total_bytes) for a bucket, following every page of results."""
    count = 0
    total = 0
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get("Contents", []):
            count += 1
            total += obj["Size"]
    return count, total


def human(size):
    """Turn bytes into a short text such as 1.5 MB."""
    value = float(size)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.0f} {unit}" if unit == "B" else f"{value:.1f} {unit}"
        value /= 1024


def list_bucket_names(s3):
    return [b["Name"] for b in s3.list_buckets()["Buckets"]]


def report(s3, buckets, prefix=""):
    """Return a list of result dicts. A failing bucket gets an 'error' entry, not an exception."""
    results = []
    for name in buckets:
        try:
            count, total = bucket_stats(s3, name, prefix)
            results.append({"bucket": name, "objects": count, "bytes": total, "error": None})
        except ClientError as exc:
            code = exc.response["Error"]["Code"]
            results.append({"bucket": name, "objects": None, "bytes": None, "error": code})
    return results


def main(argv):
    parser = argparse.ArgumentParser(description="Report S3 bucket sizes")
    parser.add_argument("--bucket", help="one bucket name (default: all buckets)")
    parser.add_argument("--prefix", default="", help="only count keys with this prefix")
    parser.add_argument("--profile", help="AWS profile name")
    parser.add_argument("--region", help="AWS region")
    args = parser.parse_args(argv)

    session = boto3.Session(profile_name=args.profile, region_name=args.region)
    s3 = session.client("s3")

    try:
        buckets = [args.bucket] if args.bucket else list_bucket_names(s3)
    except NoCredentialsError:
        print("No AWS credentials found. Run aws login or set AWS_PROFILE.", file=sys.stderr)
        return 2
    except ClientError as exc:
        print(f"Cannot list buckets: {exc.response['Error']['Code']}", file=sys.stderr)
        return 2

    results = report(s3, buckets, args.prefix)
    print(f"{'BUCKET':<40} {'OBJECTS':>9} {'SIZE':>10}")
    for r in results:
        if r["error"]:
            print(f"{r['bucket']:<40} {'-':>9} {r['error']:>10}")
        else:
            print(f"{r['bucket']:<40} {r['objects']:>9} {human(r['bytes']):>10}")

    return 1 if any(r["error"] for r in results) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
