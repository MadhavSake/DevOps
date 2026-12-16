# Practice: Class 31

## 🟢 Easy

1. Explain a user, a group, a role, and a policy in one sentence each.
2. What is the difference between a trust policy and a permissions policy?
3. Explain the evaluation rule: default deny, explicit deny, allow.
4. Why are temporary credentials safer than access keys?

## 🟡 Medium

5. Write a policy that lets an app put objects only under `uploads/` in one bucket, and nothing else.
6. Write a policy that allows `ec2:StartInstances` and `ec2:StopInstances` only on instances tagged `Project=devops-course`. (Use the `aws:ResourceTag/Project` condition key.)
7. Write a policy that denies everything outside two regions (`aws:RequestedRegion`). Why is a `Deny` better than a missing `Allow` here?
8. Create a role that EC2 can assume (trust policy with `Service: ec2.amazonaws.com`). Name the extra object you need to attach it to an instance (an instance profile).
9. Use `aws iam get-account-authorization-details` (read-only) or the console to find users with access keys older than 90 days. How would you handle them?

## 🔴 Hard

10. Break-and-fix: a role gets `AccessDenied` on `s3:ListBucket` although the policy says `s3:GetObject` on `arn:aws:s3:::bucket/*`. Explain and fix it.
11. Break-and-fix: `AssumeRole` fails with `not authorized to perform sts:AssumeRole`. List the two places to check (the caller's identity policy and the role's trust policy).
12. Scenario: a developer needs to create IAM roles for their app, but you do not want them to become an admin. Describe how a **permissions boundary** solves this.
13. Scenario: an access key was found on GitHub. Write the response, in order, with the AWS CLI commands (list keys, deactivate, check CloudTrail, delete, rotate to a role).

## Self-check

- I can read a policy and say what it allows.
- I use roles for workloads and never commit keys.
- I test policies with the simulator before using them.

Solutions: [solutions/README.md](solutions/README.md)
