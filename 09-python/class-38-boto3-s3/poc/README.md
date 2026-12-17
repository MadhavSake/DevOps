# POC 38: S3 reports and sync with boto3, tested with moto

**Goal:** Run and test two boto3 scripts without an AWS account, then run them once against a real bucket.
**Time:** 30 min
**Track:**
- **Local (free):** Parts A to C use moto in tests, and Part D uses the moto server. No account, no cost.
- **AWS (optional):** Part E uses a real bucket. Cost: fractions of a cent. Run the cleanup.

Files: [s3_report.py](s3_report.py), [s3_sync.py](s3_sync.py), [test_s3.py](test_s3.py).

## Part A: set up

```bash
cd 09-python
source .venv/bin/activate         # created in Class 37
pip install -r requirements.txt
cd class-38-boto3-s3/poc
```

## Part B: read the code first

Answer on paper:

1. Where does each script get its credentials? (Look for keys in the code. There are none.)
2. Which function walks all pages of results? What would break without it?
3. How does `plan_sync` decide to skip a file?
4. Why is the default a dry run?

## Part C: run the tests

```bash
python3 -m pytest -v
```

Expected: 7 tests pass. They create buckets in memory, insert 1,105 objects to test pagination, and check dry-run behavior.

Break one thing on purpose and watch a test fail:

- Remove the paginator in `bucket_stats` and call `list_objects_v2` once. `test_pagination_counts_more_than_one_page` should fail with 1000 instead of 1105.

Put it back.

## Part D: run the scripts against the moto server

```bash
moto_server -p 5000 &
export AWS_ENDPOINT_URL=http://localhost:5000
export AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_DEFAULT_REGION=us-east-1

aws s3 mb s3://demo-bucket
mkdir -p site/css && echo "<h1>hi</h1>" > site/index.html && echo "body{}" > site/css/style.css

python3 s3_sync.py site demo-bucket --prefix site/            # dry run
python3 s3_sync.py site demo-bucket --prefix site/ --apply    # upload
python3 s3_sync.py site demo-bucket --prefix site/            # all skip
echo "<h1>changed</h1>" > site/index.html
python3 s3_sync.py site demo-bucket --prefix site/            # one upload, one skip
python3 s3_report.py
python3 s3_report.py --bucket demo-bucket --prefix site/
python3 s3_report.py --bucket not-a-bucket; echo "exit code: $?"
```

Expected: the dry run uploads nothing, the second run uploads two files, the third skips both, and a missing bucket gives `NoSuchBucket` and exit code 1.

Stop the server when you are done:

```bash
kill %1
unset AWS_ENDPOINT_URL AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_DEFAULT_REGION
```

## Part E: once against real AWS (optional)

```bash
aws sts get-caller-identity                       # your real account, not root
export BUCKET=course-boto-$(aws sts get-caller-identity --query Account --output text)
aws s3 mb s3://$BUCKET
python3 s3_sync.py site $BUCKET --prefix site/ --apply
python3 s3_report.py --bucket $BUCKET
```

Then give the script an identity with **less** permission and watch the error: assume the read-only role from [Class 31](../../../08-aws/class-31-iam-and-least-privilege/poc/README.md) and run `s3_sync.py --apply`. It should report `AccessDenied` and exit 1.

## Part F: extend it

Add one feature, with a test first:

- `--older-than DAYS` in `s3_report.py` that counts only objects older than N days, or
- `--delete-extra` in `s3_sync.py` that lists (dry run) remote files that are not in the local folder.

## Verify

- 7 tests pass, and one failed when you broke pagination.
- The scripts behaved the same against moto as the tests predicted.
- The dry run changed nothing, and the missing-bucket case returned a clean error.

## Cleanup

```bash
aws s3 rm s3://$BUCKET --recursive && aws s3 rb s3://$BUCKET     # only if you did Part E
rm -rf site
```
