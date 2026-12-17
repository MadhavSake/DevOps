# Class 39: boto3 and EC2, and the Automation Project

**Time:** 60 min (15 explanation, 40 project, 5 interview)
**Prerequisites:** [Class 38](../class-38-boto3-s3/README.md), [Class 33](../../08-aws/class-33-ec2-asg-alb/README.md), [Class 35](../../08-aws/class-35-cost-and-finops/README.md)

This class turns boto3 into a tool your team could use: an **EC2 report and cleanup helper** that lists instances, finds waste, and stops dev instances, with safe defaults and tests. It is the Week 8 project and a strong portfolio piece.

## 1. EC2 with boto3

```python
ec2 = boto3.client("ec2", region_name="ap-south-1")

# list, with a paginator
for page in ec2.get_paginator("describe_instances").paginate(
        Filters=[{"Name": "instance-state-name", "Values": ["running"]}]):
    for reservation in page["Reservations"]:
        for instance in reservation["Instances"]:
            print(instance["InstanceId"], instance["InstanceType"])

ec2.stop_instances(InstanceIds=["i-0abc..."])
ec2.start_instances(InstanceIds=[...])
ec2.create_tags(Resources=[...], Tags=[{"Key": "Owner", "Value": "madhav"}])
```

### Things to know

| Topic | Detail |
|-------|--------|
| **Reservations** | `describe_instances` groups instances into reservations. Loop twice |
| **Filters** | Server-side: `tag:Environment`, `instance-state-name`, `instance-type` |
| **Tags** | A list of `{"Key", "Value"}` dicts, or missing. Handle `None` |
| **DryRun** | EC2 calls accept `DryRun=True`. They raise `DryRunOperation` when you would be allowed. Good for permission checks |
| **Waiters** | `ec2.get_waiter("instance_stopped").wait(InstanceIds=[...])` blocks until a state is reached |
| **Regions** | EC2 is regional. Loop over regions to find stray resources |
| **Throttling** | Use retry config and paginate |

## 2. The project

Build `ec2_tools.py`, a CLI with three commands:

| Command | What it does | Safety |
|---------|--------------|--------|
| `report` | Lists instances: id, name, environment, type, state, age | Read-only |
| `waste` | Lists unattached EBS volumes and unassociated Elastic IPs | Read-only |
| `stop --tag Environment=dev` | Stops running instances with that tag | **Dry run by default.** Needs `--apply`. A tag is **required** |

Requirements:

1. Credentials from the normal AWS chain. No keys in code.
2. Paginated calls, and tag handling that survives instances without tags.
3. Logic in small functions that take a client, so they can be tested.
4. Unit tests with moto, including that a dry run changes nothing and that only the tagged instances stop.
5. Exit codes: 0 ok, 1 AWS error, 2 usage or credentials problem.
6. A README with examples, the IAM permissions it needs, and its safety rules.

## 3. Least-privilege policy for the tool

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Sid": "ReadOnly", "Effect": "Allow",
      "Action": ["ec2:DescribeInstances", "ec2:DescribeVolumes", "ec2:DescribeAddresses"],
      "Resource": "*" },
    { "Sid": "StopDevOnly", "Effect": "Allow",
      "Action": "ec2:StopInstances",
      "Resource": "arn:aws:ec2:*:*:instance/*",
      "Condition": { "StringEquals": { "aws:ResourceTag/Environment": "dev" } } }
  ]
}
```

The tool cannot stop a prod instance even if its code has a bug, because IAM blocks it. Safety lives in code **and** in permissions.

## 4. Running it on a schedule

| Option | Notes |
|--------|-------|
| cron on a small instance | Simple, but you now have a server |
| **EventBridge Scheduler + Lambda** | No servers. A Lambda role with the policy above, and a cron expression |
| GitHub Actions `schedule:` with an OIDC role | Easy for small teams (Week 11) |

A typical use: stop `Environment=dev` instances at 20:00 and start them at 08:00 on weekdays, to cut cost.

## 5. Lambda in one minute

```python
def lambda_handler(event, context):
    ec2 = boto3.client("ec2")
    ids = find_to_stop(ec2, "Environment", "dev")
    stop_instances(ec2, ids, apply=True)
    return {"stopped": ids}
```

The same functions work in Lambda, because the logic does not depend on `argparse`.

## Real projects

- Scheduled start and stop of non-production instances
- Tag audits and "who owns this resource" reports
- Orphan resource cleanup (volumes, snapshots, IPs) with approvals
- Incident tooling: collect instance data, isolate an instance (change its security group)

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Forgetting `reservations` in `describe_instances` | Two nested loops |
| Stopping every instance when the tag filter is empty | Require the tag, and test it |
| No dry run | `--apply` is opt-in |
| Reading `Tags` directly | It can be missing. Use a helper |
| Scanning only one region | Loop regions for a full report |
| An admin role for the tool | Least privilege and a resource-tag condition |
| No tests | Test with moto before it touches an account |

## Recap

- boto3 EC2: paginated `describe_*`, filters, tags, waiters, and `DryRun`.
- Build tools with small functions, a dry-run default, tests, and exit codes.
- Add IAM conditions as a second safety net.

## Next

- [Project steps (POC)](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
