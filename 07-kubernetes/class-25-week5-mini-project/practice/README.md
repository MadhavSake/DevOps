# Practice: Class 25

## 🟢 Easy

1. Draw the architecture of the project: client, Services, Pods, ConfigMap, Secret. Mark which objects are in the `journey` namespace.
2. List all objects with one command (`kubectl get all,cm,secret -n journey`). Which of them does `get all` not show?
3. Show the labels of every object and explain what `part-of: journey` is useful for.

## 🟡 Medium

4. Scale `web` to 5 by editing the file (not with `kubectl scale`) and applying it. Prove it with `kubectl get deploy -n journey`.
5. Add a second environment: copy the manifests to a namespace `journey-dev` with 1 replica and a different `APP_VERSION`. Run both at the same time.
6. Use `kubectl diff -f k8s/` after editing a manifest, before you apply it. Explain what it shows.
7. Add `kubectl get events -n journey --sort-by=.lastTimestamp` to your debugging notes and use it during a failure test.
8. Replace the Secret `stringData` with `kubectl create secret ... --from-literal` and remove the Secret from your Git repo. How does a new teammate get the secret now?

## 🔴 Hard

9. Break-and-fix: after a restart, the web Pods log `Connection refused` to Redis for a few seconds. Explain why (start order) and how the app and Kubernetes can handle it (retries now, readiness probes next week).
10. Break-and-fix: you applied only `30-web.yaml` into a cluster without the namespace. Read the error and explain the order of `apply`.
11. Make Redis data survive a Pod restart with a PersistentVolumeClaim (kind has a default `standard` storage class). Test it.
12. Scenario: the Service works inside the cluster but you cannot reach it from your laptop. List what you check, and how you would expose it properly (Ingress next week, LoadBalancer on EKS).

## Self-check

- Everything is in YAML in Git, and `kubectl apply -f k8s/` rebuilds the stack.
- I tested failures on purpose and wrote down results.
- No real secrets are in the repo.

Solutions: [solutions/README.md](solutions/README.md)
