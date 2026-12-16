# Interview questions: Class 27 (Resources and HPA)

## 🟢 Basic

<details>
<summary>1. What is the difference between requests and limits?</summary>

Requests are the guaranteed amount the scheduler reserves. Limits are the maximum a container may use. Exceeding the CPU limit throttles it, and exceeding the memory limit kills it (OOMKilled).
</details>

<details>
<summary>2. What is an HPA?</summary>

The Horizontal Pod Autoscaler changes the number of Pod replicas of a Deployment based on metrics such as CPU utilization, memory, or custom metrics.
</details>

<details>
<summary>3. What are the QoS classes?</summary>

Guaranteed, Burstable, and BestEffort. They decide which Pods are evicted first when a node is under memory pressure, with BestEffort first and Guaranteed last.
</details>

<details>
<summary>4. What does metrics-server do?</summary>

It collects resource usage from kubelets and exposes it through the Metrics API. `kubectl top` and the HPA depend on it.
</details>

## 🟡 Practical

<details>
<summary>5. How does the HPA decide how many replicas to run?</summary>

`desired = ceil(current * currentMetric / targetMetric)`, limited by `minReplicas` and `maxReplicas`. It scales up quickly and scales down after a stabilization window.
</details>

<details>
<summary>6. What is the difference between HPA, VPA, and Cluster Autoscaler?</summary>

HPA adds or removes Pods. VPA adjusts the resource requests of Pods. Cluster Autoscaler (or Karpenter) adds or removes nodes when Pods cannot be scheduled or nodes are underused.
</details>

<details>
<summary>7. What are LimitRange and ResourceQuota?</summary>

LimitRange sets default and maximum requests and limits per container. ResourceQuota caps total resources and object counts in a namespace. Together they protect a shared cluster.
</details>

## 🔴 Scenario

<details>
<summary>8. HPA scaled up, but new Pods are stuck in Pending. Why?</summary>

There is no node capacity for the requested CPU or memory. The HPA only changes replicas. Add nodes with Cluster Autoscaler or Karpenter, or reduce requests if they are too high.

**Interviewer looks for:** the link between Pod and node autoscaling.
</details>

<details>
<summary>9. A service has high latency even though CPU usage is only 40 percent. What could be wrong?</summary>

CPU throttling from a low CPU limit (check `container_cpu_cfs_throttled_seconds_total`), a downstream dependency, garbage collection, or too few replicas. Check throttling metrics and consider raising or removing the CPU limit while keeping a correct request.

**Interviewer looks for:** knowing CPU throttling is separate from utilization.
</details>

<details>
<summary>10. How do you right-size resources for a new service?</summary>

Start with conservative estimates, load test, measure real usage (metrics, `kubectl top`, Prometheus), set requests near typical usage and memory limits with headroom, add an HPA, and review regularly. VPA in recommendation mode can help.

**Interviewer looks for:** measurement over guessing, and cost awareness.
</details>
