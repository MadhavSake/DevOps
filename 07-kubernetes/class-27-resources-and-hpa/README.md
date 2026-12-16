# Class 27: Resources, Quotas, and Autoscaling (HPA)

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 22](../class-22-pods-and-deployments/README.md), [Class 26](../class-26-ingress-and-probes/README.md)

Right-sized resources keep apps stable and bills small. Autoscaling adds and removes Pods when load changes. Both are common interview topics.

## 1. Requests and limits, again

| | Meaning | Effect |
|---|---------|--------|
| `requests` | The amount reserved for the container | Used by the **scheduler** to place the Pod |
| `limits` | The most the container may use | CPU: throttled. Memory: the container is **OOMKilled** |

CPU is compressible (a process can be slowed down). Memory is not (a process that needs more than the limit is killed).

### QoS classes

Kubernetes ranks Pods for eviction when a node runs out of memory:

| Class | When | Eviction order |
|-------|------|----------------|
| **Guaranteed** | Requests equal limits for every container (CPU and memory) | Last |
| **Burstable** | At least one request or limit is set | Middle |
| **BestEffort** | No requests and no limits | First |

Production apps should be at least Burstable, and critical ones Guaranteed.

### Setting good values

1. Measure real usage (`kubectl top`, Prometheus in Week 12).
2. Set the **request** near typical usage.
3. Set the memory **limit** with headroom above the peak. Be careful with very tight CPU limits (throttling hurts latency).
4. Review after each major release.

## 2. LimitRange and ResourceQuota

| Object | What it does |
|--------|--------------|
| **LimitRange** | Default and maximum requests and limits per container in a namespace |
| **ResourceQuota** | Total CPU, memory, and object counts allowed in a namespace |

They stop one team or one mistake from using the whole cluster.

## 3. metrics-server and `kubectl top`

metrics-server collects CPU and memory usage from the kubelets. HPA and `kubectl top` need it.

```bash
kubectl top nodes
kubectl top pods -n journey
```

On kind, install metrics-server and allow its insecure kubelet TLS (see the POC).

## 4. Horizontal Pod Autoscaler (HPA)

HPA changes the number of replicas of a Deployment based on metrics.

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: web
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: web
  minReplicas: 2
  maxReplicas: 8
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 50
```

How it decides:

```
desiredReplicas = ceil( currentReplicas * currentMetric / targetMetric )
```

Example: 2 Pods at 100 percent CPU with a target of 50 percent gives ceil(2 * 100 / 50) = 4 Pods.

Important facts:

- Utilization is measured **against the CPU request**. No request means HPA cannot work.
- Scale up is fast. Scale down waits (about 5 minutes by default, the stabilization window) to avoid flapping.
- Do not set `replicas` in the Deployment manifest when an HPA owns the count, or each `apply` fights the HPA.
- HPA can use memory, custom metrics (requests per second), and external metrics (queue length, with KEDA).

## 5. Other kinds of scaling

| Tool | What it scales |
|------|----------------|
| **HPA** | Pod count |
| **VPA** | Pod CPU and memory requests |
| **Cluster Autoscaler or Karpenter** | Nodes. Pods that cannot be scheduled trigger new nodes (EKS, Week 10) |
| **KEDA** | Pods from event sources, such as SQS queue length |

HPA needs room: if nodes are full, new Pods stay `Pending` until the cluster adds nodes.

## Real projects

- Web services scale on CPU or requests per second, workers on queue length
- Resource requests drive both scheduling and cost
- Interview scenarios: OOMKilled, throttling, a traffic spike, nodes full
- Karpenter on EKS adds nodes in about a minute for Pending Pods

## Common mistakes

| Mistake | Fix |
|---------|-----|
| No CPU request, so HPA shows `<unknown>` | Set requests |
| Requests far above real usage | Wasted money, poor packing. Right-size |
| Memory limit equal to typical use | OOMKills during peaks. Add headroom |
| Very low CPU limits | Throttling and latency. Consider no CPU limit with proper requests |
| `replicas` fixed in YAML and an HPA | Remove `replicas` from the manifest |
| HPA with `minReplicas: 1` for a critical service | Use at least 2 for availability |
| No cluster capacity | HPA scales Pods, but they stay Pending. Add a node autoscaler |

## Recap

- Requests are for scheduling, limits are caps. Memory over the limit means OOMKilled.
- QoS classes decide who is evicted first.
- HPA scales replicas on utilization of the request. Node autoscalers scale machines.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
