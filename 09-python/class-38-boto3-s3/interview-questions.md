# Interview questions: Class 38 (boto3 and S3)

## 🟢 Basic

<details>
<summary>1. What is boto3 and how does it find credentials?</summary>

The AWS SDK for Python. It uses the default credential chain: code parameters, environment variables, shared config and credentials files (profiles, SSO, assumed roles), then container and EC2 instance credentials. Scripts should not hold keys.
</details>

<details>
<summary>2. Client or resource?</summary>

A client is a low-level interface that maps one to one to the API and covers all services. A resource is a higher-level object interface for a few services. Most new code uses clients.
</details>

<details>
<summary>3. Why do you need paginators?</summary>

List APIs return one page (for example 1,000 keys). A paginator follows the continuation tokens so you see all results.
</details>

<details>
<summary>4. How do you handle AWS errors in boto3?</summary>

Catch `botocore.exceptions.ClientError` and read `error.response["Error"]["Code"]` to decide: handle expected cases (404, NoSuchKey), and re-raise or report the rest. Also handle `NoCredentialsError` and network errors.
</details>

## 🟡 Practical

<details>
<summary>5. How do you test code that calls AWS?</summary>

Keep AWS calls behind functions that take a client, test the logic with moto (an in-memory AWS mock) or stubs, and then try the script once in a sandbox account. Moto does not test IAM enforcement or real networking.
</details>

<details>
<summary>6. How do you make a cleanup script safe?</summary>

Dry-run by default with an explicit `--apply`, filter by tag or prefix, print the plan, log each action with resource IDs, use a least-privilege role, and test with moto first.
</details>

<details>
<summary>7. How would you speed up an upload of thousands of files?</summary>

Use `upload_file` (multipart for large files), upload in parallel with a thread pool sharing one client, skip files that are unchanged (size or checksum), and consider the CLI `s3 sync` or S3 Transfer features for very large jobs.
</details>

## 🔴 Scenario

<details>
<summary>8. A script that lists objects returns 1,000 results and never more. What is wrong?</summary>

It calls `list_objects_v2` once and does not follow pagination. Use `get_paginator("list_objects_v2")` or follow `NextContinuationToken`. Add a test with more than 1,000 objects.

**Interviewer looks for:** knowing the 1,000-item limit and testing for it.
</details>

<details>
<summary>9. Your Lambda or EC2 script gets AccessDenied on S3. How do you debug?</summary>

Print the caller identity (`sts.get_caller_identity`) to confirm the role. Read the error message for the action and resource. Check the role's policy, the bucket policy for explicit denies, KMS key permissions for SSE-KMS buckets, VPC endpoint policies, and SCPs. Use CloudTrail and the IAM policy simulator.

**Interviewer looks for:** every place a deny can come from.
</details>

<details>
<summary>10. How would you run a boto3 script in CI without storing keys?</summary>

Use OIDC federation: the CI provider (GitHub Actions) gets a short-lived identity token, assumes an IAM role with a trust policy limited to your repository and branch, and boto3 picks up the temporary credentials from the environment. No long-lived keys are stored.

**Interviewer looks for:** OIDC and a narrow trust condition.
</details>
