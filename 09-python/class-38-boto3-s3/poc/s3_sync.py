#!/usr/bin/env python3
"""Upload a local folder to S3, skipping files that are already there with the same size.

Usage:
  python3 s3_sync.py ./site my-bucket --prefix site/           # dry run: prints the plan only
  python3 s3_sync.py ./site my-bucket --prefix site/ --apply   # really uploads

Exit codes: 0 ok, 1 an upload failed, 2 usage error.
"""
import argparse
import sys
from pathlib import Path

import boto3
from botocore.exceptions import ClientError


def remote_size(s3, bucket, key):
    """Return the size of an object, or None when it does not exist."""
    try:
        return s3.head_object(Bucket=bucket, Key=key)["ContentLength"]
    except ClientError as exc:
        if exc.response["Error"]["Code"] in ("404", "NoSuchKey", "NotFound"):
            return None
        raise


def plan_sync(s3, directory, bucket, prefix=""):
    """Return a list of (action, key, path) where action is 'upload' or 'skip'."""
    root = Path(directory)
    plan = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        key = prefix + path.relative_to(root).as_posix()
        if remote_size(s3, bucket, key) == path.stat().st_size:
            plan.append(("skip", key, path))
        else:
            plan.append(("upload", key, path))
    return plan


def apply_plan(s3, bucket, plan):
    """Upload what the plan says. Returns the number of uploaded files."""
    uploaded = 0
    for action, key, path in plan:
        if action == "upload":
            s3.upload_file(str(path), bucket, key)
            uploaded += 1
    return uploaded


def main(argv):
    parser = argparse.ArgumentParser(description="Upload a folder to S3 (dry run by default)")
    parser.add_argument("directory")
    parser.add_argument("bucket")
    parser.add_argument("--prefix", default="", help="key prefix, for example site/")
    parser.add_argument("--apply", action="store_true", help="really upload (default is a dry run)")
    args = parser.parse_args(argv)

    if not Path(args.directory).is_dir():
        print(f"{args.directory} is not a folder", file=sys.stderr)
        return 2

    s3 = boto3.client("s3")
    try:
        plan = plan_sync(s3, args.directory, args.bucket, args.prefix)
        for action, key, _path in plan:
            print(f"{action:<7} s3://{args.bucket}/{key}")
        if not args.apply:
            print("Dry run. Add --apply to upload.")
            return 0
        count = apply_plan(s3, args.bucket, plan)
        print(f"Uploaded {count} file(s).")
    except ClientError as exc:
        print(f"AWS error: {exc.response['Error']['Code']}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
