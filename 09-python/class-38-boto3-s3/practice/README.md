# Practice: Class 38

## 🟢 Easy

1. List the places boto3 looks for credentials, in order.
2. What is the difference between a boto3 client and a resource?
3. Why must you use a paginator for `list_objects_v2`?
4. What does `ClientError` contain, and how do you read the error code?

## 🟡 Medium

5. Write `list_public_buckets(s3)` that returns the buckets whose Block Public Access is not fully enabled (`get_public_access_block`). Test it with moto.
6. Write `delete_old_objects(s3, bucket, prefix, days, apply=False)` that returns the keys older than N days and deletes them only when `apply=True`. Test both modes.
7. Add retries: create the client with `Config(retries={"max_attempts": 5, "mode": "standard"})`. Explain what it protects against.
8. Write `presign(s3, bucket, key, seconds)` and test that the URL contains the key and an expiry.
9. Use `boto3.Session(profile_name=...)` and show how a script works with two profiles without any code change (only the `--profile` option).

## 🔴 Hard

10. Break-and-fix: a script works on your laptop but fails on EC2 with `NoCredentialsError`. List three causes (no instance profile, IMDSv2 blocked by hop limit in a container, wrong profile name) and how to check each.
11. Break-and-fix: `upload_file` raises `AccessDenied` although the role has `s3:PutObject` on the bucket. Name three causes (a bucket policy deny, a KMS key policy, a wrong prefix in the policy) and how to find them.
12. Write a script that finds the 10 largest objects in a bucket (with a paginator and `heapq.nlargest`) without loading all keys into memory.
13. Make `s3_sync.py` upload in parallel (`ThreadPoolExecutor`) and write a test that checks all files arrived. Discuss thread safety of the boto3 client (clients are thread-safe, sessions are not).

## Self-check

- No credentials in my code.
- Every list call uses a paginator.
- Destructive actions are opt-in and tested.

Solutions: [solutions/README.md](solutions/README.md)
