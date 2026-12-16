# Practice: Class 27

## 🟢 Easy

1. Explain requests and limits in one sentence each. What happens when a container passes its CPU limit and when it passes its memory limit?
2. What are the three QoS classes? Which Pods are evicted first?
3. Compute the HPA result: 3 Pods at 90 percent CPU, target 60 percent. How many Pods?
4. Why does an HPA show `<unknown>` for CPU if the Deployment has no CPU request?

## 🟡 Medium

5. Create a Pod that is `Guaranteed` and one that is `BestEffort`. Show their QoS class with `kubectl get pod -o jsonpath='{.status.qosClass}'`.
6. Add a memory metric to the HPA (target 70 percent). Explain when memory-based autoscaling is a bad idea.
7. Change `behavior.scaleUp` so the HPA adds at most 2 Pods per minute. Test it under load.
8. Create a LimitRange with a `max` memory of 256Mi per container and try to create a Pod with 512Mi. Read the error.
9. Use `kubectl top pods --containers` and compare real usage with the requests of a Deployment. Propose better numbers.

## 🔴 Hard

10. Break-and-fix: the HPA is at `maxReplicas` and CPU is still high. List three possible actions (raise max, optimize the app, node capacity) and what you check first.
11. Break-and-fix: after scale up, some Pods stay `Pending` with `Insufficient cpu`. Explain why HPA cannot fix that alone and what adds capacity on EKS.
12. Break-and-fix: the Deployment has `replicas: 3` in YAML, and an HPA sets 6. Every `kubectl apply` resets it to 3 for a moment. Explain and fix it.
13. Scenario: a traffic spike lasts two minutes and your HPA reacts too late. List four ways to improve (lower target, higher min replicas, faster scale-up policy, scheduled or predictive scaling, caching or queueing, faster startup).

## Self-check

- I can compute the HPA formula.
- I know why a CPU request is needed for HPA.
- I can tell OOMKilled from throttling.

Solutions: [solutions/README.md](solutions/README.md)
