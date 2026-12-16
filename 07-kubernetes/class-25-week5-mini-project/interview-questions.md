# Interview questions: Class 25 (Week 5 review)

## 🟢 Basic

<details>
<summary>1. What happens when you run `kubectl apply -f deployment.yaml`?</summary>

kubectl sends the object to the API server, which validates it and stores it in etcd. The Deployment controller creates a ReplicaSet, which creates Pods. The scheduler picks nodes, and the kubelets start the containers.
</details>

<details>
<summary>2. How do the pieces of an app connect: Deployment, Service, ConfigMap, Secret?</summary>

The Deployment runs the Pods. The Service selects them by label and gives a stable name. The ConfigMap and Secret provide environment variables or files to the Pods. Everything lives in a namespace.
</details>

<details>
<summary>3. Why is `kubectl apply` preferred over `kubectl create` or `kubectl edit`?</summary>

`apply` is declarative and repeatable, works with files in Git, and shows intent. `edit` and manual commands change live objects without a record.
</details>

## 🟡 Practical

<details>
<summary>4. How do you debug an app that is not reachable through its Service?</summary>

Check that Pods are Running and Ready, compare the Service selector with Pod labels, look at `kubectl get endpoints`, verify `targetPort`, test from a temporary Pod with `curl http://service`, then check logs and NetworkPolicy.
</details>

<details>
<summary>5. How do you deploy the same app to dev and prod?</summary>

Use the same image and the same manifests, with different namespaces or clusters and different configuration (ConfigMaps, Helm values, Kustomize overlays). Do not rebuild the image per environment.
</details>

<details>
<summary>6. How do you keep secrets out of Git when using Kubernetes?</summary>

Use an external secret manager (AWS Secrets Manager) with External Secrets or the CSI driver, or encrypt manifests with Sealed Secrets or SOPS. Never commit plain Secret manifests with real values.
</details>

## 🔴 Scenario

<details>
<summary>7. A release is broken in production. Walk me through your first five minutes.</summary>

Check what changed (`kubectl rollout history`, the last deployment). Look at Pod status, events, and logs. If the new version is clearly bad, roll back (`rollout undo` or revert in Git) first, restore service, and then investigate. Communicate status, and write a postmortem.

**Interviewer looks for:** rollback first, root cause second.
</details>

<details>
<summary>8. Redis restarted and users lost their data. How do you prevent it?</summary>

A Redis container without a volume loses data when the Pod is replaced. Use a PersistentVolumeClaim (or a StatefulSet) with persistence enabled, or a managed service such as Amazon ElastiCache. Decide which data is cache and which must be durable.

**Interviewer looks for:** stateful vs stateless thinking and managed services.
</details>

<details>
<summary>9. Why might you use a separate namespace per environment or team?</summary>

Namespaces scope names, quotas, RBAC, and policies, so teams and environments do not collide. They are not hard isolation by themselves, so add ResourceQuota, RBAC, and NetworkPolicy. Many companies use separate clusters or accounts for production.

**Interviewer looks for:** knowing both benefits and limits.
</details>

<details>
<summary>10. What do you test before you call a Kubernetes app "ready for production"?</summary>

Failure behavior (Pod and node loss), rolling updates and rollbacks, resource requests and limits, probes, config and secret handling, logging and metrics, scaling, security (non-root, RBAC, NetworkPolicy), and backup and recovery of any stateful part.

**Interviewer looks for:** a checklist that goes beyond "it runs".
</details>
