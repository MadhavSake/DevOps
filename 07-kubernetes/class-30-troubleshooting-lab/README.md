# Class 30: Kubernetes Troubleshooting Lab (Week 6 Project)

**Time:** 60 min (10 revision and method, 40 lab, 10 interview)
**Prerequisites:** Classes 21 to 29

This is the most interview-relevant class of the Kubernetes weeks. You get seven broken deployments and fix each one with a fixed method. The failures are the ones interviewers ask about: `Pending`, `ImagePullBackOff`, `CrashLoopBackOff`, `OOMKilled`, `503`, failing probes, and config errors.

## 1. Week 6 revision

| Class | You should be able to |
|-------|-----------------------|
| 26 | Route with an Ingress, and tell readiness from liveness |
| 27 | Set requests and limits, read `kubectl top`, and explain HPA |
| 28 | Install, upgrade, and roll back with Helm |
| 29 | Test RBAC with `can-i`, write default-deny NetworkPolicies |

Quick check (answer out loud):

1. What does a failing readiness probe change? What does a failing liveness probe change?
2. What does the HPA need on a Deployment to work?
3. What does `helm rollback` do?
4. Why must a default-deny egress policy allow DNS?

## 2. The method

```
Assess impact -> Collect evidence -> Find the cause -> Fix safely -> Verify -> Prevent
```

For a Kubernetes workload, collect evidence in this order:

| Step | Command | What it tells you |
|------|---------|-------------------|
| 1 | `kubectl get pods -n NS` | Status, `READY x/y`, `RESTARTS` |
| 2 | `kubectl describe pod NAME -n NS` | **Events** at the bottom: scheduling, image pull, probes, OOM |
| 3 | `kubectl logs NAME -n NS` and `--previous` | The app's own error, and the last crashed run |
| 4 | `kubectl get events -n NS --sort-by=.lastTimestamp` | Everything recent in the namespace |
| 5 | `kubectl get svc,endpoints,ingress -n NS` | Is traffic able to reach the Pods? |
| 6 | `kubectl top pods -n NS` | Resource use (needs metrics-server) |
| 7 | `kubectl get pod NAME -o yaml` | The exact spec and `status` |

## 3. Status to cause cheat sheet

| What you see | Usual meaning | First command |
|--------------|---------------|---------------|
| `Pending` | No node fits (resources, taints, selectors) or an unbound PVC | `describe pod`, read Events |
| `ContainerCreating` for long | Image pull slow, volume or secret mount problem | `describe pod` |
| `ErrImagePull`, `ImagePullBackOff` | Wrong image or tag, no registry access | `describe pod` |
| `CrashLoopBackOff` | The container starts and exits again and again | `logs --previous`, exit code |
| `OOMKilled` (exit 137) | Memory limit too low or a leak | `describe pod` |
| `CreateContainerConfigError` | Missing ConfigMap, Secret, or key | `describe pod` |
| `Running` but `0/1 Ready` | Readiness probe fails | `describe pod`, probe events |
| Restarts rising | Liveness failing, crashes, or OOM | `describe pod`, `logs --previous` |
| `503` or `502` through the Ingress | No ready endpoints, wrong Service, or slow backend | `get endpoints`, controller logs |
| `Evicted` | The node ran out of memory or disk | `describe pod`, node conditions |

## 4. Exit codes worth knowing

| Code | Meaning |
|------|---------|
| 0 | The process ended normally (a long-running app should not) |
| 1 | General application error |
| 137 | SIGKILL: out of memory, or killed after a failed termination |
| 139 | Segmentation fault |
| 143 | SIGTERM: a normal stop |

## 5. The lab

Seven broken objects are in [poc/broken](poc/broken/). Apply them all, then investigate each one, record your findings, and fix it. Instructions and the table are in the [POC](poc/README.md).

## 6. What good looks like

- You always start with `get`, then `describe`, then `logs`.
- You change one thing at a time and verify.
- You can say the cause in one sentence, and what would prevent it.
- You fix in YAML, not with ad-hoc `kubectl edit`.

## Recap

- Status plus events plus logs explain almost every failure.
- Know the common states and what each one points to.
- Fix, verify, and add prevention: probes, resource sizing, CI validation, alerts.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
