# Hints: Class 22

- **Task 2:** The ReplicaSet name is the Deployment name plus a hash of the Pod template. Pod names add a random suffix.
- **Task 3:** The scheduler uses `requests` to place a Pod. `limits` cap what it may use at runtime.
- **Task 4:** `kubectl get pods -l app=web -o wide`.
- **Task 5:** With `maxUnavailable: 0`, a new Pod must be ready before an old one stops.
- **Task 6:** `kubectl annotate deploy/web kubernetes.io/change-cause="update to 1.1"`.
- **Task 8:** While paused, changes are not rolled out until `kubectl rollout resume`.
- **Task 9:** A bare Pod is not recreated. A Deployment's Pod is.
- **Task 10:** The selector of an existing Deployment is immutable.
- **Task 11:** `kubectl describe pod` shows `Last State: Terminated, Reason: OOMKilled`.
- **Task 12:** Events show `Insufficient cpu`.
- **Task 13:** In GitOps the Git history is the truth, so revert the commit and let the tool sync.
