# POC 22: Deploy, heal, scale, update, and roll back

**Goal:** Run the sample app as a Deployment, watch Kubernetes heal it, scale it, update it, and roll it back.
**Time:** 30 min
**Track:** Local (kind cluster from Class 21). Cost: free.

File: [deployment.yaml](deployment.yaml).

## Part A: build, load, deploy

```bash
kubectl config current-context                 # must be kind-devops
docker build -t devops-sample:1.0 ../../../06-docker/sample-app
kind load docker-image devops-sample:1.0 --name devops
kubectl apply -f deployment.yaml
kubectl get deploy,rs,pods -o wide
```

Expected: one Deployment, one ReplicaSet, and three Pods `Running`, spread across the worker nodes.

```bash
kubectl port-forward deploy/web 8080:8080 &
sleep 2
curl -s localhost:8080/ ; curl -s localhost:8080/health
kill %1
```

## Part B: self-healing

In a second terminal, watch the Pods:

```bash
kubectl get pods -l app=web -w
```

In the first terminal, delete one Pod:

```bash
kubectl delete pod $(kubectl get pods -l app=web -o name | head -n 1)
```

Expected: a new Pod appears within seconds. The ReplicaSet restored the desired count.

## Part C: scale

```bash
kubectl scale deploy web --replicas=5
kubectl get pods -l app=web
kubectl scale deploy web --replicas=3
```

Now change `replicas: 4` in `deployment.yaml` and `kubectl apply -f deployment.yaml`. This is the right way: the file is the truth.

## Part D: rolling update

1. Build a second version and load it:

   ```bash
   docker build -t devops-sample:1.1 ../../../06-docker/sample-app
   kind load docker-image devops-sample:1.1 --name devops
   ```

2. Edit `deployment.yaml`: image `devops-sample:1.1`, `APP_VERSION` value `"1.1"`. Apply and watch:

   ```bash
   kubectl apply -f deployment.yaml
   kubectl rollout status deploy/web
   kubectl get rs
   kubectl rollout history deploy/web
   ```

   Expected: a second ReplicaSet with 3 or 4 Pods, and the old one scaled to 0. Pods were replaced a few at a time.

## Part E: a bad release and a rollback

1. Deploy a tag that does not exist:

   ```bash
   kubectl set image deploy/web web=devops-sample:does-not-exist
   kubectl rollout status deploy/web --timeout=30s || echo "rollout stuck"
   kubectl get pods -l app=web
   ```

   Expected: new Pods in `ErrImagePull` or `ImagePullBackOff`, while old Pods keep serving (because `maxUnavailable` is small).

2. Find the reason, then roll back:

   ```bash
   kubectl describe pod -l app=web | grep -A3 -i "failed" | head -n 10
   kubectl rollout undo deploy/web
   kubectl rollout status deploy/web
   kubectl get pods -l app=web
   ```

3. Restore the file as the source of truth: `git checkout deployment.yaml` or put back image `1.1`, then `kubectl apply -f deployment.yaml`.

## Part F: look inside

```bash
kubectl logs deploy/web --tail 5
kubectl exec deploy/web -- id
kubectl get pod -l app=web -o jsonpath='{range .items[*]}{.metadata.name}{" on "}{.spec.nodeName}{"\n"}{end}'
kubectl top pods 2>&1 | head -n 3          # needs metrics-server, an error here is expected for now
```

## Verify

- You saw a deleted Pod replaced automatically.
- You updated through the YAML file and saw two ReplicaSets.
- A bad image never took the app down, and `rollout undo` restored the last good version.
- You can say which node each Pod runs on.

## Cleanup

```bash
kubectl delete -f deployment.yaml
```
