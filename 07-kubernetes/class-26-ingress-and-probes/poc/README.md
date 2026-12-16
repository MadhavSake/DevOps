# POC 26: Ingress with ingress-nginx, and probes that protect traffic

**Goal:** Install an Ingress controller on kind, route a hostname to the app, then break readiness and liveness on purpose and watch what Kubernetes does.
**Time:** 30 min
**Track:** Local (kind with the port mapping from Class 21). Cost: free.

Files: [web-probes.yaml](web-probes.yaml) and [ingress.yaml](ingress.yaml).

Your kind cluster must have been created with `kind-config.yaml` from Class 21 (host port 8081 maps to port 80 on the control-plane node, which has the label `ingress-ready=true`). If not, delete and recreate the cluster with that file.

## Part A: install the controller

Check the current manifest in the [kind ingress guide](https://kind.sigs.k8s.io/docs/user/ingress/). At the time of writing:

```bash
kubectl apply -f https://kind.sigs.k8s.io/examples/ingress/deploy-ingress-nginx.yaml
kubectl wait --namespace ingress-nginx --for=condition=ready pod \
  --selector=app.kubernetes.io/component=controller --timeout=120s
kubectl get pods -n ingress-nginx
kubectl get ingressclass
```

Expected: the controller Pod is `Running` and an IngressClass `nginx` exists.

## Part B: deploy and route

```bash
docker build -t devops-sample:1.0 ../../../06-docker/sample-app
kind load docker-image devops-sample:1.0 --name devops
kubectl apply -f web-probes.yaml -f ingress.yaml
kubectl get deploy,pods,svc,ingress
curl -s -H "Host: web.local" http://localhost:8081/
curl -s -H "Host: web.local" http://localhost:8081/health
curl -s -o /dev/null -w "%{http_code}\n" -H "Host: other.local" http://localhost:8081/
```

Expected: JSON from the app, and `404` for an unknown host (the controller's default backend). The `Host` header is what selects the rule. To use a real name, add `127.0.0.1 web.local` to your hosts file and call `http://web.local:8081/`.

## Part C: readiness protects traffic

1. Make readiness fail for new Pods only, with a wrong path:

   ```bash
   kubectl patch deploy web --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/readinessProbe/httpGet/path","value":"/nope"}]'
   kubectl get pods -l app=web -w       # Ctrl+C after about 20 seconds
   ```

   Expected: one new Pod with `READY 0/1` (it is `Running` but not ready) and the old Pods still `1/1`, because `maxUnavailable: 0`.

2. Traffic still works, because the Service sends requests only to Ready Pods:

   ```bash
   for i in 1 2 3 4 5; do curl -s -o /dev/null -w "%{http_code} " -H "Host: web.local" http://localhost:8081/; done; echo
   kubectl get endpoints web
   kubectl describe pod -l app=web | grep -i "readiness probe failed" | head -n 3
   ```

3. Fix it by rolling back:

   ```bash
   kubectl rollout undo deploy/web
   kubectl rollout status deploy/web
   ```

## Part D: liveness restarts a stuck container

1. Point liveness at a wrong path:

   ```bash
   kubectl patch deploy web --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/livenessProbe/httpGet/path","value":"/nope"}]'
   sleep 60
   kubectl get pods -l app=web
   kubectl describe pod -l app=web | grep -iE "liveness probe failed|Restarting|Killing" | head -n 5
   ```

   Expected: `RESTARTS` increases, and events say the liveness probe failed and the container was killed. Compare with Part C: readiness did not restart anything, liveness does.

2. Roll back: `kubectl rollout undo deploy/web`.

## Part E: path routing (optional)

Add a second rule to `ingress.yaml`: path `/health` to the same Service, and `pathType: Exact`. Apply and test with curl. Then try a path that does not match.

## Verify

- `curl -H "Host: web.local" localhost:8081` returns the app response.
- A bad readiness probe left old Pods serving and showed `0/1` on the new one.
- A bad liveness probe increased `RESTARTS`.
- You can explain the difference in one sentence each.

## Cleanup

```bash
kubectl delete -f ingress.yaml -f web-probes.yaml
```

Keep ingress-nginx for the next classes.
