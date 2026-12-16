# Class 29: RBAC and NetworkPolicy

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 21 to 25

By default every Pod can talk to every other Pod, and many tools can call the Kubernetes API with wide permissions. Two features add least privilege: **RBAC** controls who may do what with the API, and **NetworkPolicy** controls which Pods may talk to which.

## 1. RBAC (Role-Based Access Control)

RBAC answers: **who** can do **which action** on **which resource**.

| Object | Meaning |
|--------|---------|
| **Role** | A set of permissions inside one namespace |
| **ClusterRole** | A set of permissions cluster-wide (or for cluster-scoped resources) |
| **RoleBinding** | Gives a Role (or ClusterRole) to users, groups, or ServiceAccounts in a namespace |
| **ClusterRoleBinding** | Gives a ClusterRole across the whole cluster |
| **ServiceAccount** | An identity for Pods and tools |

A Role lists rules: API groups, resources, and verbs (`get`, `list`, `watch`, `create`, `update`, `patch`, `delete`).

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: journey
rules:
  - apiGroups: [""]
    resources: ["pods", "pods/log"]
    verbs: ["get", "list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: reader-binding
  namespace: journey
subjects:
  - kind: ServiceAccount
    name: reader
    namespace: journey
roleRef:
  kind: Role
  name: pod-reader
  apiGroup: rbac.authorization.k8s.io
```

Permissions are **additive** (there are no deny rules). Nothing is allowed unless a rule says so.

Test with:

```bash
kubectl auth can-i list pods -n journey --as=system:serviceaccount:journey:reader
kubectl auth can-i delete pods -n journey --as=system:serviceaccount:journey:reader
kubectl auth can-i --list -n journey --as=system:serviceaccount:journey:reader
```

### RBAC rules of thumb

- Least privilege: only the verbs and resources needed.
- Prefer namespaced Roles to ClusterRoles.
- Avoid wildcards (`*`) and the built-in `cluster-admin` role for people and apps.
- Reading Secrets equals reading their values, so protect `secrets` carefully.
- Pods that do not call the API should not mount a token: `automountServiceAccountToken: false`.
- Use one ServiceAccount per app, not the `default` one.

### RBAC on EKS

On EKS, **IAM** decides who can reach the cluster (EKS access entries, or the older `aws-auth` ConfigMap), and **Kubernetes RBAC** decides what they can do inside. For Pods that need AWS permissions, use IAM Roles for Service Accounts (IRSA) or EKS Pod Identity (Week 10 and 12).

## 2. NetworkPolicy

By default all Pods can reach all Pods. A **NetworkPolicy** limits that, using label selectors:

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-redis-from-web
  namespace: journey
spec:
  podSelector:
    matchLabels:
      app: redis
  policyTypes: ["Ingress"]
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: web
      ports:
        - protocol: TCP
          port: 6379
```

Key facts:

- A policy selects Pods (`podSelector`) and lists allowed **ingress** (incoming) and/or **egress** (outgoing) traffic.
- Once **any** policy selects a Pod for a direction, everything not allowed is denied for that direction.
- Policies are additive allow rules. No deny rules.
- The network plugin (CNI) must **enforce** policies. Calico, Cilium, and the AWS VPC CNI (with network policy enabled) do. Some simple CNIs do not, so a policy can exist and do nothing.
- Egress policies must allow DNS (UDP and TCP 53 to `kube-system`), or names stop resolving.

### The standard pattern

1. **Default deny** all ingress in the namespace.
2. **Allow** only the flows you need: ingress controller to web, web to redis.
3. Add egress rules last, when you are ready to restrict outbound traffic.

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-ingress
  namespace: journey
spec:
  podSelector: {}
  policyTypes: ["Ingress"]
```

## 3. Related controls

| Control | What it adds |
|---------|--------------|
| Pod Security Standards (`restricted`) | Blocks privileged and root Pods |
| `securityContext` (`runAsNonRoot`, `readOnlyRootFilesystem`, drop capabilities) | Container hardening |
| Admission policies (Kyverno, OPA Gatekeeper, ValidatingAdmissionPolicy) | Enforce rules on every object (Week 12) |
| Security groups for Pods (EKS) | AWS-level network control |

## Real projects

- Each team gets a namespace, a Role for developers, and a read-only role for others
- CI uses a ServiceAccount with only deploy rights in one namespace
- Default-deny network policies with explicit allows are a common audit requirement
- "Who can read Secrets?" and "can the frontend reach the database directly?" are routine security questions

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Giving `cluster-admin` to apps or CI | A narrow Role in the needed namespace |
| Using the default ServiceAccount | Create one per app |
| Wildcards in rules | List exact resources and verbs |
| NetworkPolicy on a CNI that does not enforce it | Check enforcement with a test |
| Default deny that also blocks the ingress controller and DNS | Add explicit allows |
| Forgetting policies are namespaced | They only select Pods in their own namespace |
| Confusing RBAC (API access) with NetworkPolicy (Pod traffic) | They control different things |

## Recap

- RBAC: Role plus RoleBinding gives a subject specific verbs on specific resources. Test with `kubectl auth can-i`.
- NetworkPolicy: select Pods and allow only what is needed. Start with default deny.
- Both need a least-privilege mindset, and NetworkPolicy needs a CNI that enforces it.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
