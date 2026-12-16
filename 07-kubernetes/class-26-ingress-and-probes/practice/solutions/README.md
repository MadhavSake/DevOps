# Solutions: Class 26

**1.** An Ingress is a Kubernetes object that holds routing rules (host, path, backend Service). An Ingress controller is a running program (NGINX, the AWS Load Balancer Controller) that watches Ingress objects and configures a proxy or a cloud load balancer to follow them. Rules without a controller do nothing.

**2.** Readiness failure: the Pod is removed from Service endpoints and gets no traffic (not restarted). Liveness failure: the container is restarted. Startup failure: after `failureThreshold` tries, the container is restarted, and until it passes the other probes do not run.

**3.** A cluster can have several controllers. `ingressClassName` says which one should handle this Ingress.

**4.** `describe ingress` lists the host, paths, and backend as `web:80 (10.244.1.5:8080,...)`, which are the Pod IPs. Events show whether the controller synced the rule.

**5.**
```yaml
paths:
  - path: /api
    pathType: Prefix
    backend: { service: { name: api, port: { number: 80 } } }
  - path: /
    pathType: Prefix
    backend: { service: { name: web, port: { number: 80 } } }
```

**6.**
```yaml
startupProbe:
  httpGet: { path: /health, port: http }
  periodSeconds: 2
  failureThreshold: 30     # allows up to 60 seconds to start
```
Use it for slow-starting apps (JVM, large caches) so liveness does not kill them.

**7.** `tcpSocket` checks that the port accepts connections. Use it for databases, caches, and non-HTTP services.

**8.**
```yaml
livenessProbe:
  exec: { command: ["test", "-f", "/tmp/healthy"] }
  periodSeconds: 5
```
Create the file with `kubectl exec pod -- touch /tmp/healthy`, then remove it. After the failure threshold the container restarts.

**9.** Create a TLS Secret and add:
```yaml
spec:
  tls:
    - hosts: [web.local]
      secretName: web-tls
```
`curl -k -H "Host: web.local" https://localhost:8443/`. `-k` is only acceptable here because the certificate is self-signed.

**10.** Wrong Service name: `describe ingress` shows `<error: services "x" not found>` and the controller logs report the missing service. No ready Pods: the backend lists no endpoints (`<none>`), and `kubectl get endpoints web` is empty. Fix the name, or fix readiness.

**11.** Without a readiness probe, a new Pod is added to the Service as soon as the container starts, before the app listens, so requests fail. Add a readiness probe and set `maxUnavailable: 0` so old Pods keep serving until new ones are ready.

**12.** A liveness probe that depends on the database restarts every Pod when the database is down, which makes things worse. Make liveness check only the process (for example a simple `/livez`), and use readiness (or none) for dependency checks.

**13.** You need: the AWS Load Balancer Controller installed (Helm), an IAM role for it (IRSA or Pod Identity) with the controller policy, public subnets tagged `kubernetes.io/role/elb=1` (private ones `kubernetes.io/role/internal-elb=1`), and an Ingress with `ingressClassName: alb` and annotations such as `alb.ingress.kubernetes.io/scheme: internet-facing` and `target-type: ip`. If no ALB appears, read the controller logs, check IAM permissions, subnet tags, and the Ingress events.
