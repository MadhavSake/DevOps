# Hints: Class 31

- **Task 2:** Trust says who may assume. Permissions say what the role may do afterward.
- **Task 5:** `Action: s3:PutObject`, `Resource: arn:aws:s3:::BUCKET/uploads/*`.
- **Task 6:** Condition `StringEquals` with `aws:ResourceTag/Project`.
- **Task 7:** A `Deny` with `StringNotEquals` on `aws:RequestedRegion` wins even if another policy allows the action. Global services (IAM, STS) need exceptions through `NotAction`.
- **Task 8:** EC2 uses an instance profile that contains the role.
- **Task 9:** `aws iam generate-credential-report` then `aws iam get-credential-report`.
- **Task 10:** `ListBucket` applies to the bucket ARN (no `/*`). `GetObject` applies to the object ARN.
- **Task 11:** The caller needs `sts:AssumeRole` allowed (identity policy), and the role's trust policy must name the caller.
- **Task 12:** The boundary sets the maximum. The developer can only create roles within that boundary.
- **Task 13:** Deactivate first, investigate with CloudTrail `LookupEvents`, then delete and replace the key with a role.
