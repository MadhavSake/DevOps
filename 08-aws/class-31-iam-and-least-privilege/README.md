# Class 31: IAM and Least Privilege

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 02](../../01-foundations/class-02-lab-setup/README.md) (AWS CLI, non-root identity)

IAM (Identity and Access Management) decides **who** can do **what** on **which** AWS resources. Almost every AWS incident and interview question touches IAM. This class explains the model and teaches you to write least-privilege policies.

## 1. The building blocks

| Term | Meaning |
|------|---------|
| **Principal** | Someone who makes a request: an IAM user, an IAM role, a service, or an AWS account |
| **User** | A long-term identity with credentials. Prefer people to sign in through IAM Identity Center instead |
| **Group** | A set of users that share policies |
| **Role** | An identity with **no** long-term credentials. A principal **assumes** it and gets temporary credentials |
| **Policy** | A JSON document that allows or denies actions |
| **Root user** | The account owner. Unlimited power. Protect with MFA and do not use it daily |

## 2. Policy structure

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadOneBucket",
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::my-bucket/*",
      "Condition": {
        "Bool": { "aws:SecureTransport": "true" }
      }
    }
  ]
}
```

| Element | Meaning |
|---------|---------|
| `Effect` | `Allow` or `Deny` |
| `Action` | The API calls (`service:Action`). Wildcards allowed, but avoid them |
| `Resource` | Which resources (an ARN). `*` means all |
| `Condition` | Extra rules: source IP, MFA, region, tags, TLS |
| `Principal` | Who (only in resource-based and trust policies) |

An **ARN** names a resource: `arn:aws:s3:::my-bucket/file.txt`, `arn:aws:iam::123456789012:role/app-role`.

## 3. Policy types

| Type | Attached to | Use |
|------|-------------|-----|
| **Identity-based** | A user, group, or role | What this identity can do |
| **Resource-based** | A resource (S3 bucket policy, KMS key policy, SQS queue policy) | Who can use this resource, even from another account |
| **Trust policy** | A role | **Who may assume the role** |
| **Permissions boundary** | A user or role | The maximum permissions it can ever have |
| **Service control policy (SCP)** | An AWS Organizations account or OU | Guardrails for whole accounts |
| **Session policy** | An assume-role call | Further limits for one session |

## 4. How a request is decided

```
1. Start: everything is DENIED by default.
2. Is there an explicit DENY in any applicable policy?   -> DENIED. (Deny always wins.)
3. Do SCPs and permission boundaries allow it?           -> if not, DENIED.
4. Is there an ALLOW in an identity or resource policy?  -> ALLOWED.
5. Otherwise                                             -> DENIED.
```

Remember: **explicit deny beats allow, and no allow means deny.**

## 5. Roles and temporary credentials

A role has two policies:

- **Trust policy:** who may assume it (for example your account, an EC2 service, a GitHub OIDC provider).
- **Permissions policy:** what it may do after it is assumed.

```
User or service --sts:AssumeRole--> temporary credentials (access key, secret, session token)
                                    valid for 15 minutes to 12 hours
```

Why roles are better than access keys:

- Credentials expire by themselves, so a leak is short-lived.
- No keys in code, files, or Git.
- EC2, ECS, EKS Pods (IRSA, Pod Identity), and Lambda get a role automatically.
- CI systems (GitHub Actions) can assume a role through OIDC with no stored keys (Week 11).

```bash
aws sts assume-role --role-arn arn:aws:iam::ACCOUNT:role/ROLE --role-session-name lab
aws sts get-caller-identity
```

## 6. Writing least privilege

1. Start with the **task**: "this app reads objects from one bucket".
2. Allow only the **actions** it uses (`s3:GetObject`), not `s3:*`.
3. Limit **resources** to specific ARNs, not `*`.
4. Add **conditions** when useful (TLS only, MFA, region, source VPC).
5. Test with the **policy simulator** (`aws iam simulate-principal-policy`).
6. Tighten later: **IAM Access Analyzer** can generate a policy from CloudTrail activity, and **Access Advisor** shows unused permissions.
7. Review regularly, and remove unused users, keys, and roles.

Dangerous permissions to watch for: `iam:*`, `iam:PassRole` with `Resource: *`, `sts:AssumeRole` on `*`, `s3:*` on `*`, and `*:*`.

## 7. Good habits for accounts

| Habit | Why |
|-------|-----|
| MFA on root and on all people | Stolen passwords alone are not enough |
| IAM Identity Center (SSO) for people | Short-lived credentials, central access |
| Roles for workloads, no access keys | Nothing to leak |
| Separate accounts for prod and dev (Organizations) | Blast-radius control |
| CloudTrail on in all regions | Audit who did what |
| Rotate and delete old keys | Old keys are the common breach path |

## Real projects

- An application role per service, with only the buckets and queues it uses
- A CI role assumed through OIDC with permission to push to ECR and deploy to one cluster
- Break-glass admin roles with MFA and alerts
- Security reviews that ask for a justification of every `*`

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `"Action": "*", "Resource": "*"` for convenience | Write the specific actions and ARNs |
| Access keys in code or Git | Use roles. Rotate the key at once if leaked |
| Using the root user | Create an admin identity with MFA |
| Forgetting the `ListBucket` action on the bucket ARN (not `/*`) | Bucket-level and object-level actions need different resources |
| Confusing the trust policy with the permissions policy | Trust = who may assume. Permissions = what it can do |
| Long-lived user keys in CI | OIDC and roles |
| Never reviewing permissions | Use Access Analyzer and Access Advisor |

## Recap

- Default deny. Explicit deny wins. Allow only what is needed.
- Roles give temporary credentials. A role needs a trust policy and a permissions policy.
- Write policies from the task, test them, and tighten them with data.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
