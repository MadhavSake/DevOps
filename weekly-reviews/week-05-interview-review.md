# Week 5 interview review

Answer each in 30 seconds out loud. Full answers are in each class's `interview-questions.md`.

## Architecture and kind ([Class 21](../07-kubernetes/class-21-architecture-and-kind/interview-questions.md))

1. What does Kubernetes do, and what is desired state?
2. Name the control-plane components and what runs on a node.
3. What happens when you run `kubectl apply -f pod.yaml`?
4. A Pod is stuck in `Pending`. How do you find out why?
5. How do you avoid running a command against the wrong cluster?

## Pods and Deployments ([Class 22](../07-kubernetes/class-22-pods-and-deployments/interview-questions.md))

6. Deployment vs ReplicaSet vs Pod?
7. Requests vs limits?
8. How does a rolling update work? How do you roll back?
9. New Pods are in `ImagePullBackOff` after a deploy. What do you do?
10. A Pod restarts with `OOMKilled`. What now?

## Services and DNS ([Class 23](../07-kubernetes/class-23-services-and-dns/interview-questions.md))

11. Why do we need a Service? What are the types?
12. `kubectl get endpoints` shows `<none>`. What is wrong?
13. Endpoints exist but connections are refused. What do you check?
14. Why is a ClusterIP not pingable?

## ConfigMaps and Secrets ([Class 24](../07-kubernetes/class-24-configmaps-and-secrets/interview-questions.md))

15. Is a Secret encrypted?
16. You changed a ConfigMap but the app still shows the old value. Why?
17. How would you manage production secrets on EKS?
18. Someone committed a Secret manifest with a real password. What do you do?

## Mini project ([Class 25](../07-kubernetes/class-25-week5-mini-project/interview-questions.md))

19. A release is broken in production. What are your first five minutes?
20. Redis restarted and data was lost. How do you prevent it?

## Self-score

| Score | Next step |
|-------|-----------|
| 16 to 20 answered clearly | Move on to Week 6 |
| 10 to 15 | Redo the practice tasks for the weak classes |
| Below 10 | Repeat the POCs, then retry |
