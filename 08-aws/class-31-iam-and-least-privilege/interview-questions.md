# Interview questions: Class 31 (IAM and least privilege)

## 🟢 Basic

<details>
<summary>1. What is the difference between an IAM user and an IAM role?</summary>

A user is a long-term identity with its own credentials. A role has no long-term credentials. A trusted principal assumes it and receives temporary credentials. Workloads and automation should use roles.
</details>

<details>
<summary>2. How does IAM decide whether a request is allowed?</summary>

Requests are denied by default. An explicit Deny in any applicable policy overrides everything. Otherwise an Allow is needed from an identity-based or resource-based policy, and SCPs or permission boundaries must also allow it.
</details>

<details>
<summary>3. What is least privilege?</summary>

Granting only the actions on only the resources that a task needs, for only as long as needed.
</details>

<details>
<summary>4. Why not use the root user?</summary>

It has unrestricted access that cannot be limited by IAM policies. Protect it with MFA, lock away its credentials, and use limited identities for daily work.
</details>

## 🟡 Practical

<details>
<summary>5. What are the two policies on a role?</summary>

The trust policy (who may assume the role) and the permissions policy (what the role may do).
</details>

<details>
<summary>6. How does an EC2 instance or a Kubernetes Pod get AWS permissions?</summary>

EC2 uses an instance profile with a role, and credentials come from the instance metadata service (use IMDSv2). Pods on EKS use IRSA or EKS Pod Identity so each service account maps to an IAM role. No access keys are stored.
</details>

<details>
<summary>7. What is a permissions boundary and when do you use it?</summary>

A managed policy that sets the maximum permissions an identity can have. It is used to delegate IAM work (for example let developers create roles) without letting them grant more than the boundary.
</details>

## 🔴 Scenario

<details>
<summary>8. An access key was committed to a public GitHub repository. What do you do?</summary>

Deactivate the key immediately. Check CloudTrail for what it did, and contain any damage (unknown resources, new keys, changed policies). Delete the key and replace the workload's access with a role. Remove the secret from the repository history, enable secret scanning and push protection, and document the incident.

**Interviewer looks for:** deactivate first, investigate with CloudTrail, then prevent.
</details>

<details>
<summary>9. How would you give a GitHub Actions pipeline access to deploy to AWS?</summary>

Create an IAM OIDC identity provider for GitHub and a role whose trust policy allows only your repository and branch (using the `sub` claim). The workflow assumes the role and gets temporary credentials, so no access keys are stored. Give the role only the permissions the pipeline needs.

**Interviewer looks for:** OIDC, a narrow trust condition, and no stored keys.
</details>

<details>
<summary>10. A role gets AccessDenied. How do you debug it?</summary>

Read the error message (principal, action, resource). Check the identity policy, resource policies, permission boundaries, SCPs, and any explicit Deny. Use the IAM policy simulator, CloudTrail (the denied event shows the reason), and IAM Access Analyzer. Check bucket-versus-object resource ARNs and condition keys.

**Interviewer looks for:** knowing every policy layer that can deny.
</details>
