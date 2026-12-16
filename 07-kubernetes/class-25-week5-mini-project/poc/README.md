# POC 25: Run the app and Redis on kind

**Goal:** Write the manifests, deploy the stack, test failures, and deliver it through pull requests.
**Time:** 40 min
**Track:** Local (kind). Cost: free.

The reference manifests are in [practice/solutions/k8s](../practice/solutions/k8s/). Write yours first in a folder `k8s/`, then compare.

## Part A: prepare

```bash
kubectl config current-context                   # kind-devops
docker build -t devops-sample:1.0 ../../../06-docker/sample-app
kind load docker-image devops-sample:1.0 --name devops
mkdir -p k8s && cd k8s
```

## Part B: write the manifests (one file each)

1. `00-namespace.yaml`: a Namespace `journey`.
2. `10-redis.yaml`: a Deployment `redis` (image `redis:7-alpine`, port 6379, requests and limits) and a Service `redis` (ClusterIP, 6379). Add labels `app: redis` and `part-of: journey`.
3. `20-web-config.yaml`: a ConfigMap `web-config` with `APP_VERSION: "1.0"` and `REDIS_HOST: "redis"`, and a Secret `web-secret` with `API_TOKEN: "demo-token"`.
4. `30-web.yaml`: a Deployment `web` (3 replicas, `devops-sample:1.0`, `envFrom` the ConfigMap, the token from the Secret, requests and limits, rolling update with `maxUnavailable: 1` and `maxSurge: 1`) and a Service `web` (port 80 to 8080).

Use `namespace: journey` in `metadata` of every namespaced object.

Check each file before you apply it:

```bash
kubectl apply --dry-run=client -f 10-redis.yaml
kubectl apply --dry-run=server -f 10-redis.yaml
```

## Part C: deploy and test

```bash
kubectl apply -f 00-namespace.yaml
kubectl apply -f .
kubectl get all -n journey
kubectl rollout status deploy/web -n journey
kubectl get endpoints -n journey
```

Expected: one Redis Pod, three web Pods, and two Services with endpoints.

```bash
kubectl port-forward svc/web 8080:80 -n journey &
sleep 2
for i in 1 2 3 4 5 6; do curl -s localhost:8080/; echo; done
kill %1
```

Expected: `hits` goes 1 to 6.

Note: `port-forward` to a Service picks one Pod and keeps the connection. To see load balancing across Pods, call the Service from inside the cluster:

```bash
kubectl run tmp -n journey --rm -it --restart=Never --image=curlimages/curl -- sh -c 'for i in 1 2 3 4 5 6; do curl -s http://web/; echo; done'
```

Different `host` values show that several Pods answer.

## Part D: failure tests (fill the table in your README)

| Test | Command | Expected | Your result |
|------|---------|----------|-------------|
| Delete a web Pod | `kubectl delete pod -n journey $(kubectl get pods -n journey -l app=web -o name \| head -n 1)` | A new Pod appears. Service keeps working | |
| Delete the Redis Pod | `kubectl delete pod -n journey -l app=redis` | A new Pod appears. Hits restart from 1 because Redis has no volume | |
| Bad image | `kubectl set image deploy/web web=devops-sample:nope -n journey` | New Pods `ErrImagePull`. Old Pods keep serving | |
| Roll back | `kubectl rollout undo deploy/web -n journey` | Back to a working state | |
| Wrong Service selector | patch the selector, then check `kubectl get endpoints -n journey` | Endpoints empty | |
| Missing Secret key | change `secretKeyRef.key` to a wrong name | `CreateContainerConfigError` | |

Fix each break, and restore from your YAML with `kubectl apply -f .`.

## Part E: deliver

In `devops-journey`:

1. Branch `feat/k8s-redis`: add `k8s/journey/00-namespace.yaml` and `10-redis.yaml`.
2. Branch `feat/k8s-web`: add `20-web-config.yaml` and `30-web.yaml`.
3. Branch `docs/k8s-readme`: add a README with a diagram (boxes and arrows: Client, Service web, 3 Pods, Service redis, Pod), the commands to run it, and your failure table.

Squash merge each PR. Do not commit real secrets. The demo token is fine.

## Verify

- `kubectl get all -n journey` shows Redis, three web Pods, and two Services.
- Hits rise across requests, and `host` varies from inside the cluster.
- Every failure test is recorded with what you saw.
- `kubectl delete -f .` removes everything (the Namespace last).

## Cleanup

```bash
kubectl delete -f . 
kubectl get ns
```

Keep the kind cluster for Week 6.
