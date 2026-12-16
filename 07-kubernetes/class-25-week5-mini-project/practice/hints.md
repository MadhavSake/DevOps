# Hints: Class 25

- **Task 2:** `get all` shows workloads and Services, not ConfigMaps, Secrets, PVCs, or Ingress.
- **Task 3:** Use selectors such as `kubectl get all -n journey -l part-of=journey`.
- **Task 4:** Change `replicas: 5` in `30-web.yaml` and apply.
- **Task 5:** Copy the folder, change `namespace:`, replicas, and `APP_VERSION`. Resource names can be the same in different namespaces.
- **Task 6:** `kubectl diff` shows what would change on the server, without changing anything.
- **Task 8:** Share the secret through a secret manager, not through Git.
- **Task 9:** Pods start in parallel, so the app may start before Redis is ready.
- **Task 10:** `namespaces "journey" not found`. Namespaces first, then namespaced objects. Number the files for this reason.
- **Task 11:** A PVC with `accessModes: [ReadWriteOnce]` and `resources.requests.storage: 1Gi`, mounted at `/data`, and `redis-server --appendonly yes`.
- **Task 12:** kind does not provide a cloud load balancer. Use `port-forward` locally, Ingress with the kind extra port mapping (Week 6), or a LoadBalancer on EKS.
