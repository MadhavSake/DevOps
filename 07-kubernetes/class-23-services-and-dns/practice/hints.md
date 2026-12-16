# Hints: Class 23

- **Task 2:** `<service>.<namespace>.svc.cluster.local`.
- **Task 5:** From another namespace use `web.dev` (or the full name).
- **Task 6:** NodePorts are 30000 to 32767. Use the node's internal IP from `kubectl get nodes -o wide`. On Docker Desktop the node IP may not be reachable from Windows, so test from inside the cluster or from a container on the `kind` Docker network.
- **Task 8:** Multiple ports need names. Use it for HTTP plus metrics, for example.
- **Task 9:** Look at `endpoints[].conditions.ready` and `addresses`.
- **Task 10:** The Service accepts the traffic and forwards it to a port with no listener, so the connection is refused.
- **Task 11:** A Service sends traffic only to Pods that are Ready. Without a readiness probe, Ready equals "container started", so use a listener check manually with `kubectl exec`.
- **Task 12:** Compare Pod logs, use `kubectl logs -l app=web --prefix`, and add readiness and liveness probes plus an error-rate alert.
- **Task 13:** kube-proxy programs iptables (or IPVS) rules on each node that rewrite the virtual IP to a Pod IP. The ClusterIP is virtual, so no interface answers ICMP.
