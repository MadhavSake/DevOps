# Practice: Class 29

## 🟢 Easy

1. Explain Role, RoleBinding, ClusterRole, ClusterRoleBinding, and ServiceAccount.
2. What do `kubectl auth can-i ... --as=...` and `--list` show?
3. What does a NetworkPolicy with `podSelector: {}` and no rules do?
4. Why must a network plugin support NetworkPolicy for it to work?

## 🟡 Medium

5. Write a Role that lets a ServiceAccount `deployer` update Deployments (and nothing else) in one namespace. Bind it and test with `auth can-i`.
6. Write a ClusterRole that can read Nodes, and bind it to a ServiceAccount with a ClusterRoleBinding. Explain why a Role would not work.
7. Create a Pod that uses the ServiceAccount `reader` with its token mounted, call the API from inside with `curl` and the token, and list Pods in the namespace. Then try to delete one.
8. Add an egress policy to `web` that allows DNS (port 53 UDP and TCP to `kube-system`) and Redis only. Test that `curl https://example.com` from a `web` Pod now fails.
9. Write a policy that allows traffic to `web` only from Pods in a namespace labelled `team=frontend`.

## 🔴 Hard

10. Break-and-fix: after you add a default-deny egress policy, the app cannot resolve `redis`. Explain why and fix it.
11. Break-and-fix: a developer cannot `kubectl get secrets` and asks for `cluster-admin`. Propose the smallest permission that solves their real need, and how you would audit it.
12. Add `securityContext` to the web Deployment: `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, drop all capabilities. Fix whatever breaks (hint: gunicorn needs a writable temp dir).
13. Scenario: security asks, "can the frontend Pod reach the database directly?" Describe how you check it (a test Pod, `kubectl exec`, policies) and how you prove the fix to an auditor.

## Self-check

- I use `auth can-i` to test permissions.
- I start NetworkPolicy from default deny and add explicit allows.
- I know DNS must be allowed in egress policies.

Solutions: [solutions/README.md](solutions/README.md)
