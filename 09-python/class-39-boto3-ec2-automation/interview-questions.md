# Interview questions: Class 39 (boto3, EC2, automation)

## 🟢 Basic

<details>
<summary>1. How do you list running EC2 instances with boto3?</summary>

Create an EC2 client, use a paginator for `describe_instances` with a filter on `instance-state-name=running`, and loop over reservations and then instances.
</details>

<details>
<summary>2. How do you target instances by tag?</summary>

Use a server-side filter: `Filters=[{"Name": "tag:Environment", "Values": ["dev"]}]`. Handle instances that have no tags.
</details>

<details>
<summary>3. What is a dry run, and why use one?</summary>

A mode that prints what would change without changing it. It lets a person review the plan before a destructive action. In cleanup tools it should be the default.
</details>

<details>
<summary>4. Where can a boto3 script run?</summary>

On a laptop, in CI, on EC2, in containers on EKS, and in Lambda. The credential chain provides the right identity in each place.
</details>

## 🟡 Practical

<details>
<summary>5. How would you stop all dev instances every evening?</summary>

An EventBridge Scheduler rule with a cron expression triggers a Lambda function that finds running instances tagged `Environment=dev` and stops them. The Lambda role is limited to stopping instances with that tag. A second schedule starts them in the morning. AWS also provides an Instance Scheduler solution.
</details>

<details>
<summary>6. How do you test code that stops instances?</summary>

Keep the logic in functions that take a client, then test with moto: create tagged instances, run the function in dry-run and apply mode, and assert that only the right instances changed and that the dry run changed nothing.
</details>

<details>
<summary>7. How do you limit what a cleanup script can do?</summary>

Give it a role with least privilege: describe permissions, and `StopInstances` only with a resource tag condition. Add a deny for production tags. IAM then protects you even when the code has a bug.
</details>

## 🔴 Scenario

<details>
<summary>8. Your cleanup script deleted something it should not have. What went wrong, and how do you prevent it?</summary>

Likely causes: a missing or wrong filter, no dry run, no confirmation, a broad IAM role, and no tests for the empty-filter case. Prevent it with a required tag filter, dry run by default, tests, an age limit, snapshots before deletion, least privilege, audit logs, and an approval step for destructive actions.

**Interviewer looks for:** defense in depth, in code and in permissions.
</details>

<details>
<summary>9. How would you find forgotten resources across 20 AWS accounts and several regions?</summary>

Use AWS Organizations and assume a read-only role in each account, loop over accounts and regions with boto3 (one client per region), collect results into a report (CSV or a dashboard), and use tags and AWS Config or Resource Explorer for inventory. Run it on a schedule and send a summary to the owners.

**Interviewer looks for:** multi-account, multi-region thinking and read-only roles.
</details>

<details>
<summary>10. An EC2 call in your script is throttled (RequestLimitExceeded). What do you do?</summary>

Use the SDK's standard or adaptive retry mode, paginate, reduce unnecessary calls (filter server-side, cache), add jitter and backoff in loops, and spread the work. Do not simply retry in a tight loop.

**Interviewer looks for:** backoff and fewer calls.
</details>
