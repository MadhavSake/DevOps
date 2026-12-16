# Week 6 interview review

Answer each in 30 seconds out loud. Full answers are in each class's `interview-questions.md`.

## Ingress and probes ([Class 26](../07-kubernetes/class-26-ingress-and-probes/interview-questions.md))

1. Ingress vs LoadBalancer Service?
2. Readiness vs liveness vs startup probes?
3. Pods restart every few minutes and the liveness probe calls the database. What is wrong?
4. Every deploy causes a few seconds of 502s. How do you fix it?
5. How does an Ingress become an ALB on EKS?

## Resources and HPA ([Class 27](../07-kubernetes/class-27-resources-and-hpa/interview-questions.md))

6. Requests vs limits? What are the QoS classes?
7. How does the HPA decide the replica count?
8. HPA scaled up but new Pods are Pending. Why?
9. High latency at 40 percent CPU. What could be wrong?

## Helm ([Class 28](../07-kubernetes/class-28-helm-basics/interview-questions.md))

10. Chart vs release vs values?
11. How do you roll back a release? What does `--atomic` do?
12. `helm upgrade` fails with "field is immutable". Why?
13. How do you use Helm in a CI/CD pipeline?

## RBAC and NetworkPolicy ([Class 29](../07-kubernetes/class-29-rbac-and-networkpolicy/interview-questions.md))

14. Role vs ClusterRole? How do you test permissions?
15. CI deploys with `cluster-admin`. What is the risk, and what do you do instead?
16. A NetworkPolicy has no effect. Why?
17. How do people authenticate to EKS, and what can they do?

## Troubleshooting ([Class 30](../07-kubernetes/class-30-troubleshooting-lab/interview-questions.md))

18. Pending, CrashLoopBackOff, ImagePullBackOff, OOMKilled: cause and first command for each.
19. 503 after a release but the Deployment looks fine. Walk me through it.
20. A worker node fails in production. What happens, and what do you do?

## Self-score

| Score | Next step |
|-------|-----------|
| 16 to 20 answered clearly | Move on to Week 7 |
| 10 to 15 | Redo the practice tasks for the weak classes |
| Below 10 | Repeat the POCs, then retry |
