# Solutions: Class 27

**1.** A request is the amount reserved for scheduling. A limit is the maximum allowed. Over the CPU limit the container is throttled (slowed). Over the memory limit it is OOMKilled.

**2.** Guaranteed (requests equal limits), Burstable (some requests or limits), BestEffort (none). BestEffort Pods are evicted first, Guaranteed last.

**3.** `ceil(3 * 90 / 60) = ceil(4.5) = 5` Pods.

**4.** HPA computes utilization as usage divided by the request. With no request there is no baseline, so the value is `<unknown>` and no scaling happens.

**5.**
```bash
kubectl run g --image=nginx:1.27 --restart=Never --overrides='{"spec":{"containers":[{"name":"g","image":"nginx:1.27","resources":{"requests":{"cpu":"100m","memory":"64Mi"},"limits":{"cpu":"100m","memory":"64Mi"}}}]}}'
kubectl run b --image=nginx:1.27 --restart=Never
kubectl get pod g b -o custom-columns=NAME:.metadata.name,QOS:.status.qosClass
```
`g` is Guaranteed and `b` is BestEffort.

**6.** Add:
```yaml
- type: Resource
  resource:
    name: memory
    target: { type: Utilization, averageUtilization: 70 }
```
Memory is a poor signal for many apps, because memory often does not drop when load drops (caches, garbage collection), so the HPA may not scale down, or may oscillate.

**7.**
```yaml
behavior:
  scaleUp:
    policies:
      - type: Pods
        value: 2
        periodSeconds: 60
```

**8.** The API server returns `maximum memory usage per Container is 256Mi, but limit is 512Mi`, and the Pod is not created.

**9.** `kubectl top pods --containers` shows real usage. If a container uses about 30m CPU and 90Mi memory but requests 500m and 512Mi, set requests near 50m and 128Mi, with a memory limit with headroom such as 256Mi, then watch for a few days.

**10.** First find the bottleneck: is the app slow (profile, caching, database queries) or just busy? Then raise `maxReplicas` if the nodes and the downstream systems can handle more, and add node capacity. Check that the scaling is not hiding a bug.

**11.** The HPA only changes the replica count. The scheduler must find room. If nodes are full the Pods stay `Pending`. On EKS, Cluster Autoscaler or Karpenter watches for Pending Pods and adds nodes.

**12.** `apply` writes `replicas: 3`, which the HPA then changes again. Remove `replicas` from the Deployment manifest (the HPA owns it), or manage the manifest with the HPA in the same chart and never set `replicas` there.

**13.** (1) Lower the CPU target (for example 40 percent) so scaling starts earlier. (2) Raise `minReplicas` before known peaks, or use scheduled scaling (KEDA cron). (3) Make scale-up policies faster. (4) Reduce startup time (smaller images, warm caches), and use a queue or cache to absorb spikes. On EKS, keep spare node capacity (Karpenter or a small buffer) so new Pods do not wait for nodes.
