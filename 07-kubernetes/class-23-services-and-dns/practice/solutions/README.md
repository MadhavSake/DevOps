# Solutions: Class 23

**1.** `port` is the port clients use on the Service. `targetPort` is the port the container listens on. They can differ, for example Service port 80 and container port 8080.

**2.** `db.prod.svc.cluster.local`.

**3.** ClusterIP: internal traffic. NodePort: a test port on every node. LoadBalancer: a cloud load balancer for internet traffic. ExternalName: a DNS alias to an outside service.

**4.** It lists the Pod IPs and ports behind the Service. An empty list (`<none>`) means no ready Pod matches the selector.

**5.**
```bash
kubectl create namespace dev
kubectl apply -n dev -f ../../class-22-pods-and-deployments/poc/deployment.yaml
kubectl apply -n dev -f service.yaml
kubectl run tmp --rm -it --restart=Never --image=curlimages/curl -- curl -s http://web.dev/
```

**6.** `kubectl patch svc web -p '{"spec":{"type":"NodePort"}}'`, then `kubectl get svc web` shows something like `80:31234/TCP`. Call `http://<node-ip>:31234` from a place that can reach the node network.

**7.** Create `kubectl create deployment api --image=nginx:1.27` and `kubectl expose deployment api --port=80`. Then `curl http://api` from a temporary Pod returns the nginx page.

**8.**
```yaml
  ports:
    - name: http
      port: 80
      targetPort: 8080
    - name: metrics
      port: 9090
      targetPort: 8080
```
A Service needs several ports when one app exposes several (HTTP, metrics, gRPC). Each port needs a name.

**9.** `kubectl get endpointslices -l kubernetes.io/service-name=web -o yaml` shows `addresses` (Pod IPs) and `conditions.ready`.

**10.** With `targetPort: 9090`, the Service has endpoints (the Pods are ready) but nothing listens on 9090, so the connection is refused. Fix `targetPort` to 8080 and apply.

**11.** Pods that are not Ready (or not matching) are removed from the endpoints, so the Service has no backends. With no probes, Ready only means the container started, which is why readiness probes matter (Week 6).

**12.** Find the bad Pod with `kubectl logs -l app=web --prefix --tail 20` or by comparing metrics per Pod. Remove it from rotation (delete it), then fix the root cause. Prevent it with readiness probes that check real health, liveness probes, and alerts on error rate per Pod.

**13.** kube-proxy writes iptables (or IPVS) rules on every node so that traffic to the ClusterIP and port is rewritten to one of the Pod IPs. The ClusterIP is virtual, not assigned to any interface, so it does not answer ping, but TCP connections to the Service port work.
