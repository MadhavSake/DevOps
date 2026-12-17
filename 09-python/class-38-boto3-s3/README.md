# Class 38: boto3 and S3

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 31](../../08-aws/class-31-iam-and-least-privilege/README.md), [Class 34](../../08-aws/class-34-s3-and-rds/README.md), [Class 37](../class-37-python-for-ops/README.md)

**boto3** is the AWS SDK for Python. With it you can do from a script everything the CLI does, and build real tooling: reports, cleanups, automation, Lambda functions. This class covers how boto3 authenticates, how to call S3 safely, and how to **test AWS code without an AWS account** using moto.

## 1. Credentials: where boto3 looks

boto3 uses the same credential chain as the AWS CLI. In order:

1. Parameters passed in code (avoid this)
2. Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SESSION_TOKEN`, `AWS_PROFILE`)
3. The shared files `~/.aws/credentials` and `~/.aws/config` (profiles, SSO, assumed roles)
4. Container credentials (ECS, EKS Pod Identity) and the EC2 instance profile

So the same script works on your laptop, in CI (OIDC role), and on EC2 or EKS, with **no keys in code**.

```python
import boto3

session = boto3.Session(profile_name="default", region_name="ap-south-1")
s3 = session.client("s3")
print(boto3.client("sts").get_caller_identity()["Arn"])      # who am I?
```

## 2. Client vs resource

| | Client | Resource |
|---|--------|----------|
| Style | Low level, maps 1:1 to the API (`list_objects_v2`) | Object style (`bucket.objects.all()`) |
| Coverage | All services and operations | Only some services |
| Recommendation | **Use clients** for new code and for most ops work | Convenient for S3 and EC2 basics |

## 3. Common S3 calls

```python
s3 = boto3.client("s3")

s3.list_buckets()["Buckets"]
s3.put_object(Bucket=b, Key="docs/a.txt", Body=b"hello")
s3.upload_file("local.txt", b, "docs/local.txt")            # large files use multipart automatically
s3.download_file(b, "docs/a.txt", "a.txt")
s3.head_object(Bucket=b, Key=k)                             # metadata, or ClientError 404
s3.delete_object(Bucket=b, Key=k)
s3.generate_presigned_url("get_object", Params={"Bucket": b, "Key": k}, ExpiresIn=300)
```

## 4. Pagination

Most list calls return at most 1,000 items. Use a **paginator** so you do not miss data:

```python
paginator = s3.get_paginator("list_objects_v2")
for page in paginator.paginate(Bucket=bucket, Prefix="logs/"):
    for obj in page.get("Contents", []):          # "Contents" is missing when the bucket is empty
        print(obj["Key"], obj["Size"])
```

Forgetting pagination is a classic bug: the script works in tests and silently misses objects in production.

## 5. Errors

AWS errors arrive as `botocore.exceptions.ClientError`:

```python
from botocore.exceptions import ClientError

try:
    s3.head_object(Bucket=b, Key=k)
except ClientError as error:
    code = error.response["Error"]["Code"]            # "404", "NoSuchBucket", "AccessDenied"
    if code in ("404", "NoSuchKey"):
        print("missing")
    elif code == "AccessDenied":
        print("check the IAM policy")
    else:
        raise
```

Also: `NoCredentialsError` (no credentials found), `EndpointConnectionError` (network), and retry settings in `botocore.config.Config(retries={"max_attempts": 5, "mode": "standard"})`.

## 6. Design for testability

Pass the client into your functions:

```python
def bucket_stats(s3, bucket):
    ...
```

The real script creates `boto3.client("s3")` in `main`. Tests pass a fake or a **moto** client.

## 7. Testing with moto

**moto** mocks AWS in memory. No account, no cost, and no network:

```python
import boto3
from moto import mock_aws

@mock_aws
def test_something():
    s3 = boto3.client("s3", region_name="us-east-1")
    s3.create_bucket(Bucket="test-bucket")
    ...
```

Use moto to test the logic (pagination, error paths, dry-run behavior). Do not trust it for IAM enforcement or real networking, and still try the script once against a real test account.

## 8. Safe scripting rules for cloud automation

| Rule | Why |
|------|-----|
| **Dry-run by default**, with `--apply` to change things | A wrong filter must not delete anything |
| Print what will change before you change it | Review and audit |
| Filter by **tag** or prefix, never "everything" | Limit the blast radius |
| Use least-privilege roles for scripts | A bug cannot do more than the role allows |
| Handle pagination and throttling (retries) | Correct results at scale |
| Log every action with the resource ID | Traceability |
| Test with moto, then in a sandbox account | Confidence before production |

## Real projects

- Reports: bucket sizes, public buckets, untagged resources
- Cleanup jobs: delete old objects, snapshots, and unused volumes (with dry-run)
- Lambda functions that react to S3 events
- Backup and sync tools, and tools that move data during a migration (Class 40)

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Access keys in the script | The credential chain: profile, role, or environment |
| No pagination | Use `get_paginator` |
| `obj["Contents"]` fails on an empty bucket | `page.get("Contents", [])` |
| Catching every exception | Catch `ClientError` and check the error code |
| Deleting without a dry run | `--apply` flag, print the plan first |
| Wrong region, so `NoSuchBucket` or redirect errors | Set `region_name`, or read the bucket's location |
| Creating clients inside tight loops | Create once and pass it in |

## Recap

- boto3 follows the AWS credential chain, so scripts need no keys.
- Use clients, paginators, and `ClientError` codes.
- Pass the client into functions, test with moto, and make changes opt-in with dry-run by default.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
