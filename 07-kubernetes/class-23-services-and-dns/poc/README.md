# POC 23: A Service, DNS, and a broken selector

**Goal:** Expose the Deployment with a Service, reach it by name from another Pod, see the endpoints change, and fix a Service that has no endpoints.
**Time:** 30 min
**Track:** Local (kind). Cost: free.

Files: [service.yaml](service.yaml). The Deployment is from [Class 22](../../class-22-pods-and-deployments/poc/deployment.yaml).

## Part A: deploy and expose

```bash
kubectl config current-context
kubectl apply -f ../../class-22-pods-and-deployments/poc/deployment.yaml
kubectl apply -f service.yaml
kubectl get deploy,svc,pods
kubectl get endpoints web
```

Expected: a Service `web` with a ClusterIP, and an endpoints list with three Pod IPs on port 8080.

## Part B: reach it from inside the cluster

Start a throwaway Pod and call the Service by name:

```bash
kubectl run tmp --rm -it --restart=Never --image=curlimages/curl -- sh
```

Inside the Pod:

```sh
curl -s http://web/
curl -s http://web.default.svc.cluster.local/health
nslookup web
exit
```

Expected: the JSON response from the app, and DNS answering with the Service's ClusterIP.

## Part C: reach it from your laptop

```bash
kubectl port-forward svc/web 8080:80 &
sleep 2
curl -s localhost:8080/
kill %1
```

## Part D: load balancing and endpoints

```bash
kubectl scale deploy web --replicas=1
kubectl get endpoints web
kubectl scale deploy web --replicas=4
kubectl get endpoints web
kubectl delete pod $(kubectl get pods -l app=web -o name | head -n 1)
kubectl get endpoints web -w     # press Ctrl+C after a few seconds
```

Notice that the Service's address never changes, while the endpoints do.

To see traffic spread across Pods, read the `host` field in the response (it is the Pod name). Rebuild and load the image first if it is older than this change (`docker build`, `kind load docker-image`, `kubectl rollout restart deploy/web`). From a temporary Pod:

```bash
kubectl run tmp --rm -it --restart=Never --image=curlimages/curl -- sh -c 'for i in 1 2 3 4 5 6; do curl -s http://web/ ; echo; done'
```

## Part E: break and fix a Service

1. Break the selector:

   ```bash
   kubectl patch svc web -p '{"spec":{"selector":{"app":"webb"}}}'
   kubectl get endpoints web
   kubectl run tmp --rm -it --restart=Never --image=curlimages/curl -- curl -sv --max-time 3 http://web/
   ```

   Expected: `ENDPOINTS` shows `<none>`, and the call times out or fails.

2. Find the cause:

   ```bash
   kubectl describe svc web | grep -E "Selector|Endpoints"
   kubectl get pods --show-labels
   ```

3. Fix it by applying the file again:

   ```bash
   kubectl apply -f service.yaml
   kubectl get endpoints web
   ```

4. Break the target port in `service.yaml` (`targetPort: 9090`), apply, and call the Service. Endpoints exist but the connection fails, because nothing listens on 9090. Fix it again.

## Part F: NodePort (for tests)

```bash
kubectl patch svc web -p '{"spec":{"type":"NodePort"}}'
kubectl get svc web
kubectl apply -f service.yaml      # back to ClusterIP
```

## Verify

- You called the app by `http://web` from another Pod.
- You saw the endpoints follow the Pods when scaling and deleting.
- You found and fixed an empty endpoints list caused by a wrong selector.

## Cleanup

```bash
kubectl delete -f service.yaml
kubectl delete -f ../../class-22-pods-and-deployments/poc/deployment.yaml
```
