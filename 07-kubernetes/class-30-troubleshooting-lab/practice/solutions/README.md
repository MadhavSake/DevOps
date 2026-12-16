# Solutions: Class 30

## The seven lab cases

| # | What you see | Evidence | Cause | Fix | Prevention |
|---|--------------|----------|-------|-----|------------|
| 1 lab-pending | `Pending`, no node | `0/3 nodes are available: 3 Insufficient memory` | The Pod requests 100Gi of memory | Set a realistic request such as `memory: 64Mi` | Review requests in PRs, set LimitRange maximums |
| 2 lab-imagepull | `ErrImagePull`, then `ImagePullBackOff` | `manifest for nginx:1.27-does-not-exist not found` | The tag does not exist | Use `nginx:1.27` | CI checks that the image exists, pin tags from the build |
| 3 lab-crashloop | `CrashLoopBackOff`, restarts rising | `logs`: `FATAL: DATABASE_URL is not set`, exit code 1 | A required environment variable is missing | Add `env: DATABASE_URL` (from a ConfigMap or Secret) | Validate config at startup with a clear message, test manifests in CI |
| 4 lab-oom | `OOMKilled`, then `CrashLoopBackOff` | `describe`: `Last State: Terminated, Reason: OOMKilled, Exit Code: 137` | The app uses more memory than the 64Mi limit (it allocates without end) | Fix the leak. For a real service, size the limit from measurements | Memory alerts, load tests, VPA recommendations |
| 5 lab-web (503) | The Ingress returns 503 | `get endpoints lab-web` shows `<none>`. The Service selector is `app: lab-wbe`, the Pods are `app: lab-web` | A typo in the Service selector | Change the selector to `app: lab-web` | Helm templates share one selector helper, add an endpoints check in smoke tests |
| 6 lab-ready | `Running` but `0/1` Ready, empty endpoints | `describe`: `Readiness probe failed: HTTP probe failed with statuscode: 404` | The probe path `/healthz` does not exist in nginx | Use `path: /` (or add the endpoint to the app) | Test probes in staging, document the health endpoint |
| 7 lab-config | `CreateContainerConfigError` | `describe`: `configmap "lab-settings" not found` | The ConfigMap does not exist in the namespace | Create the ConfigMap (or fix the name) | Deploy ConfigMaps with the app (same chart), use `optional: true` only on purpose |

After the fixes `./triage.sh lab` shows no unhealthy Pods and no Services without endpoints, and `curl -H "Host: lab.local" http://localhost:8081/` returns `200`.

## Practice answers

**1.** `kubectl get pods -n NS` (status, ready count, restarts), `kubectl describe pod NAME -n NS` (events: scheduling, image pull, probes, OOM), and `kubectl logs NAME -n NS` (the app's own error).

**2.** It prints the logs of the previous container instance. Use it when a container has crashed and restarted, because the current instance may have no useful output yet.

**3.** 137 means SIGKILL (often the out-of-memory killer). 143 means SIGTERM, a normal stop request.

**4.** `ErrImagePull` and then `ImagePullBackOff`. `kubectl describe pod` shows the reason (not found, unauthorized, and so on).

**5.** `kubectl get pods -A --field-selector=status.phase!=Running`. Add a check on the ready column to include Pods that are `Running` but not Ready.

**6.** `kubectl get events -n NS --field-selector type=Warning --sort-by=.lastTimestamp`.

**7.** `kubectl debug -it POD --image=busybox:1.36 --target=CONTAINER -- sh`, then `nslookup kubernetes.default`.

**8.** `kubectl get pod POD -o jsonpath='{.status.containerStatuses[0].lastState.terminated.reason}{" "}{.status.containerStatuses[0].lastState.terminated.exitCode}{"\n"}'`.

**9.** Add to `triage.sh`:
```bash
echo "== Deployments not fully available"
kubectl get deploy -n "$ns" --no-headers | awk '{split($2,a,"/"); if (a[1]!=a[2]) print}'
```

**10.** (1) What changed? `kubectl rollout history`, the last merge. (2) Reproduce: `curl -v` against the Ingress host. (3) Controller logs: `kubectl logs -n ingress-nginx deploy/ingress-nginx-controller`. (4) `kubectl describe ingress`: backend and events. (5) `kubectl get svc,endpoints`: are there endpoints? (6) `kubectl get pods`: Ready? Restarts? (7) `describe pod`: readiness probe events. (8) `kubectl logs` of the app. (9) Roll back if the release is the cause (`rollout undo`), verify, then find the root cause.

**11.** A ConfigMap or Secret that exists in dev but not in prod, a different key name, a different namespace, and a deployment pipeline that creates config in one environment only (or permissions that block reading a Secret).

**12.** `kubectl describe node` (conditions: MemoryPressure, DiskPressure, Ready), kubelet and container runtime logs on the node, the cloud console (instance status checks). Pods on the node are evicted after a timeout and recreated elsewhere if a controller owns them. For planned work: `kubectl cordon NODE`, `kubectl drain NODE --ignore-daemonsets --delete-emptydir-data`, then replace or repair the node, and `kubectl uncordon`. PodDisruptionBudgets protect availability during a drain.

**13.** A runbook for CrashLoopBackOff: Symptoms (status, restarts), first commands (`describe`, `logs --previous`, exit code), common causes (missing config or secret, bad command, dependency down, OOMKilled, failing liveness, permission or read-only filesystem), fixes (config, resources, code), verification (`rollout status`, steady restarts), and escalation (owning team, on-call, link to dashboards).
