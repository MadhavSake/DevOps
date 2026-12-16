# Interview questions: Class 29 (RBAC and NetworkPolicy)

## 🟢 Basic

<details>
<summary>1. What is RBAC in Kubernetes?</summary>

Role-Based Access Control decides which identities (users, groups, ServiceAccounts) may perform which actions (verbs) on which resources. It is built from Roles or ClusterRoles and their bindings.
</details>

<details>
<summary>2. Role vs ClusterRole?</summary>

A Role grants permissions inside one namespace. A ClusterRole grants permissions cluster-wide, or on cluster-scoped resources such as nodes. A ClusterRole can also be bound inside one namespace with a RoleBinding.
</details>

<details>
<summary>3. What is a ServiceAccount?</summary>

An identity for Pods and automation. A Pod uses it to authenticate to the API server. Give each app its own ServiceAccount with only the permissions it needs.
</details>

<details>
<summary>4. What is a NetworkPolicy?</summary>

A namespaced object that selects Pods and defines which ingress and egress traffic is allowed, by Pod labels, namespaces, IP blocks, and ports. Traffic not allowed is denied once a policy selects the Pod.
</details>

## 🟡 Practical

<details>
<summary>5. How do you check what a user or ServiceAccount can do?</summary>

`kubectl auth can-i <verb> <resource> -n <ns> --as=<identity>` and `kubectl auth can-i --list --as=<identity>`.
</details>

<details>
<summary>6. How would you secure the traffic between the frontend, backend, and database?</summary>

Default-deny ingress in the namespace, then allow frontend to backend and backend to database on specific ports, with NetworkPolicy. Add egress restrictions (allow DNS), use separate namespaces if useful, and ensure the CNI enforces policies.
</details>

<details>
<summary>7. Why did a NetworkPolicy have no effect?</summary>

The cluster's CNI may not enforce NetworkPolicy, the policy may be in the wrong namespace, the selectors may not match the Pods, or another policy already allows the traffic. Test with a throwaway Pod.
</details>

## 🔴 Scenario

<details>
<summary>8. A CI pipeline deploys with `cluster-admin`. What is the risk and what do you do instead?</summary>

If the pipeline or its credentials are compromised, the attacker controls the whole cluster. Create a ServiceAccount (or IAM-mapped role) with a Role limited to the target namespace and the objects it deploys (for example Deployments, Services, ConfigMaps), keep credentials short-lived (OIDC), and audit its activity. With GitOps, the cluster pulls changes, so CI needs no cluster access.

**Interviewer looks for:** least privilege and short-lived credentials.
</details>

<details>
<summary>9. How do people authenticate to EKS and what can they do?</summary>

IAM authenticates them (through EKS access entries or the `aws-auth` ConfigMap, using `aws eks get-token`), and Kubernetes RBAC authorizes their actions based on the groups or policies they are mapped to. Pods get AWS permissions through IRSA or EKS Pod Identity, not through node roles.

**Interviewer looks for:** the two layers, IAM then RBAC.
</details>

<details>
<summary>10. An attacker gets shell access in one Pod. How do you limit the damage?</summary>

Non-root, read-only root filesystem, dropped capabilities, no privilege escalation, and Pod Security Standards. A ServiceAccount with no token mounted (or minimal rights). NetworkPolicy so the Pod can reach only what it needs, including egress limits. No secrets in env vars where possible, short-lived credentials, runtime monitoring, and quick patching.

**Interviewer looks for:** defense in depth.
</details>
