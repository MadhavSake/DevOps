# Class 25: Week 5 Mini Project (The App on kind)

**Time:** 60 min (10 revision, 40 project, 10 interview)
**Prerequisites:** Classes 21 to 24

Today you run a complete small application on Kubernetes: the sample web app plus Redis, in its own namespace, with a Deployment, Service, ConfigMap, and Secret for each part. You write the manifests yourself and keep them in your portfolio repo.

## 1. Week 5 revision

| Class | You should be able to |
|-------|-----------------------|
| 21 | Name the control-plane and node components, create a kind cluster, use kubectl and contexts |
| 22 | Write a Deployment, scale, roll out, and roll back |
| 23 | Write a Service, use cluster DNS, and debug empty endpoints |
| 24 | Inject ConfigMaps and Secrets, and explain why base64 is not encryption |

Quick check (answer out loud):

1. Which component decides on which node a Pod runs?
2. What does an empty `kubectl get endpoints` tell you?
3. Why do env var changes in a ConfigMap need a Pod restart?
4. Why is the same image used in dev and prod?

## 2. The project

Namespace `journey` with:

| # | Object | Details |
|---|--------|---------|
| 1 | Namespace | `journey` |
| 2 | Redis | A Deployment (1 replica) and a ClusterIP Service named `redis` |
| 3 | Web ConfigMap | `APP_VERSION`, `REDIS_HOST=redis` |
| 4 | Web Secret | A demo `API_TOKEN` (not a real one, and not committed with a real value) |
| 5 | Web Deployment | 3 replicas, image `devops-sample:1.0`, env from the ConfigMap and Secret, requests and limits, rolling update settings |
| 6 | Web Service | ClusterIP on port 80 to container port 8080 |
| 7 | Labels | `app` and `part-of: journey` on everything |

Requirements:

- `kubectl apply -f k8s/` creates everything. `kubectl delete -f k8s/` removes it.
- `curl` through `kubectl port-forward svc/web` shows the hit counter rising and different `host` values (different Pods).
- Deleting a web Pod does not break the app. Deleting the Redis Pod makes it recover.
- A bad image tag does not take the app down (rolling update protects it), and you can roll back.

Steps are in the [POC](poc/README.md). A reference solution is in [practice/solutions/k8s](practice/solutions/k8s/). Try it yourself first.

## 3. How to deliver it

- Put the manifests in your `devops-journey` repo under `k8s/journey/`.
- One PR for Redis, one for the web app, one for the README with a diagram and what you tested.
- Add a short "failure tests" table: what you broke, what happened, how you fixed it.

## 4. What good looks like

- Names, labels, and ports are consistent.
- Every container has requests and limits.
- No real secret is in Git.
- The README explains how to run and test it from zero.

## Recap

- You can describe, deploy, expose, configure, and debug an app on Kubernetes.
- Week 6 adds what production needs: Ingress, probes, autoscaling, Helm, RBAC, NetworkPolicy.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
