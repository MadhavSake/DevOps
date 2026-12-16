# Interview questions: Class 30 (Kubernetes troubleshooting)

These are the scenario questions that Kubernetes interviews use most.

## 🟢 Basic

<details>
<summary>1. A Pod is in `Pending`. What do you check?</summary>

`kubectl describe pod` and read Events. Likely causes: not enough CPU or memory on any node, a node selector, taint, or affinity that does not match, an unbound PersistentVolumeClaim, or a quota. Check `kubectl get nodes` and the resource requests.
</details>

<details>
<summary>2. What is `CrashLoopBackOff` and how do you debug it?</summary>

The container starts, exits, and Kubernetes restarts it with growing delays. Check `kubectl logs --previous` for the app's error, `kubectl describe pod` for the exit code and events, and the config, command, and dependencies.
</details>

<details>
<summary>3. What does `ImagePullBackOff` mean?</summary>

Kubernetes cannot pull the image: wrong name or tag, the image does not exist, or no permission for the registry. `describe pod` shows the exact error. Fix the tag or add pull credentials (on EKS the node or Pod role needs ECR access).
</details>

<details>
<summary>4. What does `OOMKilled` (exit code 137) mean?</summary>

The container exceeded its memory limit and the kernel killed it. Find out whether it is a leak or a limit that is too low, adjust, and monitor.
</details>

## 🟡 Practical

<details>
<summary>5. A Pod is `Running` but `0/1 Ready`. Why?</summary>

The readiness probe fails (wrong path or port, the app is not listening yet, a dependency is down). `describe pod` shows `Readiness probe failed`. It gets no Service traffic until it passes.
</details>

<details>
<summary>6. How do you debug a Service that returns errors?</summary>

Check endpoints (`kubectl get endpoints`), compare the selector with the Pod labels, verify `targetPort`, check Pod readiness, test from a temporary Pod, and read the logs of the app and the Ingress controller.
</details>

<details>
<summary>7. What does `CreateContainerConfigError` mean?</summary>

The kubelet cannot build the container configuration, usually a missing ConfigMap, Secret, or key. `describe pod` names the missing object.
</details>

## 🔴 Scenario

<details>
<summary>8. After a deployment users see `503`, but the Deployment shows as successful. How do you troubleshoot?</summary>

Trace the path: Ingress or load balancer, Service, endpoints, Pods. Find which component returns the 503. Check endpoints (empty means selector or readiness issues), readiness probes, `targetPort`, controller logs, and recent changes. If the release is the cause, roll back first, then investigate. Do not restart everything, because that destroys evidence.

**Interviewer looks for:** a path-based approach and rollback before deep debugging.
</details>

<details>
<summary>9. A worker node fails in production. What happens and what do you do?</summary>

The node becomes `NotReady`. After the eviction timeout the Pods owned by controllers are rescheduled on other nodes (bare Pods are lost). Check capacity (are there enough nodes?), PodDisruptionBudgets, and storage attached to that node. Cordon and drain it, replace it (on EKS the node group or Karpenter does this), and review why it failed.

**Interviewer looks for:** knowing eviction, rescheduling, and capacity.
</details>

<details>
<summary>10. Describe your general approach to any production incident.</summary>

Assess impact and communicate. Collect evidence (events, logs, metrics, recent changes). Isolate the cause. Recover safely, often by rolling back. Verify with metrics and tests. Then write a blameless postmortem and add prevention such as alerts, tests, and guardrails.

**Interviewer looks for:** the order: restore service, then root cause, then prevent.
</details>
