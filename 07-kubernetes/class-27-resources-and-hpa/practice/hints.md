# Hints: Class 27

- **Task 1:** CPU over the limit is throttled. Memory over the limit is OOMKilled.
- **Task 3:** `ceil(3 * 90 / 60) = ceil(4.5) = 5`.
- **Task 4:** Utilization is a percentage of the request. Without a request there is nothing to divide by.
- **Task 5:** Guaranteed needs requests equal to limits for CPU and memory in every container.
- **Task 6:** Memory often does not fall after load drops (caches, garbage collectors), so memory-based scaling can keep Pods up or oscillate.
- **Task 7:** `behavior.scaleUp.policies: [{type: Pods, value: 2, periodSeconds: 60}]`.
- **Task 8:** The API server rejects the Pod: `maximum memory usage per Container is 256Mi`.
- **Task 10:** First check whether the app or a dependency is the bottleneck, not just add replicas.
- **Task 11:** HPA creates Pods, but the scheduler needs node capacity. Cluster Autoscaler or Karpenter adds nodes.
- **Task 12:** Remove `replicas` from the Deployment manifest when an HPA manages it.
- **Task 13:** Think about what happens in the first 60 to 120 seconds: metrics delay, Pod startup time, node provisioning.
