# Solutions: Class 31

**1.** A user is a long-term identity with credentials. A group is a set of users sharing policies. A role is an identity without long-term credentials that a principal assumes for temporary credentials. A policy is a JSON document that allows or denies actions.

**2.** The trust policy names who may assume the role. The permissions policy lists what the role may do after it is assumed.

**3.** Everything is denied by default. An explicit `Deny` in any applicable policy always wins. An `Allow` is needed for access, and SCPs or boundaries can limit it. No `Allow` means denied.

**4.** They expire (minutes to hours), so a leak has a short life. They are issued on demand, never stored in code, and every use is tied to a session in CloudTrail.

**5.**
```json
{ "Version": "2012-10-17", "Statement": [
  { "Effect": "Allow", "Action": "s3:PutObject", "Resource": "arn:aws:s3:::BUCKET/uploads/*" }
]}
```

**6.**
```json
{ "Version": "2012-10-17", "Statement": [
  { "Effect": "Allow",
    "Action": ["ec2:StartInstances", "ec2:StopInstances"],
    "Resource": "arn:aws:ec2:*:*:instance/*",
    "Condition": { "StringEquals": { "aws:ResourceTag/Project": "devops-course" } } }
]}
```

**7.**
```json
{ "Version": "2012-10-17", "Statement": [
  { "Effect": "Deny",
    "NotAction": ["iam:*", "sts:*", "organizations:*", "support:*"],
    "Resource": "*",
    "Condition": { "StringNotEquals": { "aws:RequestedRegion": ["ap-south-1", "us-east-1"] } } }
]}
```
A `Deny` cannot be overridden by any `Allow` elsewhere, so it is a real guardrail. A missing `Allow` can be filled by another policy.

**8.** Trust policy principal `{"Service": "ec2.amazonaws.com"}` with `sts:AssumeRole`. You also create an **instance profile** that holds the role and attach it to the instance (the console and `run-instances` handle this when you choose an IAM instance profile).

**9.** `aws iam generate-credential-report` and `aws iam get-credential-report --query Content --output text | base64 -d` list each user's key age and last use. Rotate or delete old and unused keys, replace them with roles, and make unused users inactive.

**10.** `s3:ListBucket` is a bucket-level action, so it needs `Resource: arn:aws:s3:::bucket` (without `/*`). Add a second statement for `s3:ListBucket` on the bucket ARN.

**11.** (1) The caller's identity policy must allow `sts:AssumeRole` on that role ARN. (2) The role's trust policy must list the caller (or its account) as a principal, and conditions such as MFA must be met.

**12.** Attach a **permissions boundary** to the developer's identity that limits what any role they create may do, and require that new roles carry the boundary (condition `iam:PermissionsBoundary`). The developer can create roles, but those roles can never exceed the boundary.

**13.**
```bash
aws iam list-access-keys --user-name USER
aws iam update-access-key --user-name USER --access-key-id KEY --status Inactive
aws cloudtrail lookup-events --lookup-attributes AttributeKey=AccessKeyId,AttributeValue=KEY --max-results 50
# review what was done with the key, undo or contain damage, then
aws iam delete-access-key --user-name USER --access-key-id KEY
```
Then move the workload to an IAM role, remove the secret from Git history, enable secret scanning, and write a short incident note.
