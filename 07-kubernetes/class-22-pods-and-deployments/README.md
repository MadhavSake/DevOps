# Class 22: Pods, ReplicaSets, and Deployments

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 21](../class-21-architecture-and-kind/README.md), the `devops-sample:1.0` image from Week 4

You almost never create a bare Pod. You create a **Deployment**, which keeps the right number of Pods running and handles updates and rollbacks.

## 1. The chain: Deployment, ReplicaSet, Pod

```
Deployment (desired: 3 replicas, image 1.0, update strategy)
   |
   +-- ReplicaSet (keeps exactly 3 Pods of this template)
          |
          +-- Pod 1   Pod 2   Pod 3
```

- A **ReplicaSet** keeps N identical Pods running. If one dies, it creates another.
- A **Deployment** manages ReplicaSets. A new image creates a new ReplicaSet, and the Deployment moves Pods from the old one to the new one (a **rolling update**).

## 2. A Deployment manifest

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  labels:
    app: web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 1
      maxSurge: 1
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
        - name: web
          image: devops-sample:1.0
          imagePullPolicy: IfNotPresent
          ports:
            - containerPort: 8080
          env:
            - name: APP_VERSION
              value: "1.0"
          resources:
            requests:
              cpu: 50m
              memory: 64Mi
            limits:
              cpu: 200m
              memory: 128Mi
```

Important parts:

| Field | Meaning |
|-------|---------|
| `replicas` | How many Pods |
| `selector.matchLabels` | Which Pods this Deployment owns. Must match `template.metadata.labels` |
| `template` | The Pod blueprint |
| `strategy.rollingUpdate` | `maxUnavailable` (how many may be down) and `maxSurge` (how many extra may start) during an update |
| `resources.requests` | What the scheduler reserves for the Pod |
| `resources.limits` | The maximum the container may use |

CPU is in millicores (`50m` = 0.05 core). Memory uses `Mi` and `Gi`.

## 3. Labels and selectors

Labels are key-value tags (`app: web`). Selectors find objects by label. Deployments, Services, and many tools use them. A wrong label is a very common bug.

## 4. Commands

| Command | Use |
|---------|-----|
| `kubectl apply -f deployment.yaml` | Create or update |
| `kubectl get deploy,rs,pods` | The whole chain |
| `kubectl get pods -l app=web -o wide` | Pods by label, and the node of each |
| `kubectl scale deploy web --replicas=5` | Scale (better: change the YAML) |
| `kubectl set image deploy/web web=devops-sample:1.1` | Update the image (better: change the YAML) |
| `kubectl rollout status deploy/web` | Watch an update |
| `kubectl rollout history deploy/web` | Revisions |
| `kubectl rollout undo deploy/web` | Roll back |
| `kubectl logs deploy/web`, `kubectl logs -f pod` | Logs |
| `kubectl exec -it pod -- sh` | Shell in a Pod |
| `kubectl port-forward deploy/web 8080:8080` | Reach a Pod from your laptop |

## 5. Self-healing and updates

- Delete a Pod: the ReplicaSet creates a replacement within seconds.
- Change the image: new Pods start, and old ones stop only as new ones become **ready**, so there is no downtime (if readiness is configured, Week 6).
- A bad version: `kubectl rollout undo` returns to the previous ReplicaSet.

## 6. Local images in kind

kind nodes cannot see your Docker images. Load the image into the cluster, and use `imagePullPolicy: IfNotPresent`:

```bash
kind load docker-image devops-sample:1.0 --name devops
```

On EKS the image comes from ECR instead.

## Real projects

- Every stateless service is a Deployment
- Rollouts and rollbacks are how releases work (CD tools do `kubectl apply` or Helm for you)
- Requests and limits decide scheduling and cost, and are a favorite interview topic
- Labels connect everything: Deployment, Service, monitoring

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Selector and template labels differ | They must match, or the Deployment is rejected |
| `image: app:latest` | Use pinned tags. `latest` makes rollbacks meaningless |
| No resource requests | The scheduler cannot place Pods well and one app can starve others |
| Limits too low | The container is OOMKilled or throttled |
| Image not loaded into kind | `ErrImagePull` or `ImagePullBackOff`. Run `kind load docker-image` |
| Editing live objects with `kubectl edit` | Change the YAML in Git and apply |
| Scaling with `kubectl scale` only | It is lost at the next apply. Set `replicas` in the file |

## Recap

- Deployment manages ReplicaSets, which manage Pods.
- Declare replicas, image, resources, and update strategy in YAML.
- Rolling updates avoid downtime. `rollout undo` rolls back.
- Requests are for scheduling. Limits are caps.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
