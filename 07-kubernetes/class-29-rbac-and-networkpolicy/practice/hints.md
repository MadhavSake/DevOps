# Hints: Class 29

- **Task 3:** It selects every Pod in the namespace. With `policyTypes: [Ingress]` and no ingress rules, all incoming traffic is denied.
- **Task 5:** `apiGroups: ["apps"]`, `resources: ["deployments"]`, `verbs: ["get","list","patch","update"]`.
- **Task 6:** Nodes are cluster-scoped, so a namespaced Role cannot grant them.
- **Task 7:** Set `automountServiceAccountToken: true` for this test. The token is at `/var/run/secrets/kubernetes.io/serviceaccount/token`, the API at `https://kubernetes.default.svc`.
- **Task 8:** Use `to` with `namespaceSelector` for `kube-system` and port 53 for both UDP and TCP, plus a `podSelector` for redis.
- **Task 9:** `namespaceSelector: {matchLabels: {team: frontend}}`. Label the namespace first.
- **Task 10:** Egress to the DNS service is blocked too.
- **Task 12:** Mount an `emptyDir` at `/tmp` and set `--worker-tmp-dir /dev/shm` for gunicorn, or add a writable volume.
- **Task 13:** Run a temporary Pod with the frontend labels and try `nc -zv db 5432`. Keep the policy files and the test output as evidence.
