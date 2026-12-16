# Class 26: Ingress and Probes

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Weeks 5 and class 12 (HTTP), the kind cluster from Class 21 (with the port mapping in `kind-config.yaml`)

Two things make an app production-ready: a proper way for outside traffic to reach it (**Ingress**), and a way for Kubernetes to know whether each Pod is alive and ready (**probes**).

## 1. Why Ingress

A `LoadBalancer` Service creates one cloud load balancer per Service. That gets expensive. An **Ingress** routes many hostnames and paths through one entry point:

```
Internet -> Load balancer -> Ingress controller -> Service -> Pods
                          web.example.com   -> Service web
                          api.example.com   -> Service api
                          example.com/shop  -> Service shop
```

Two parts:

| Part | What it is |
|------|------------|
| **Ingress** (resource) | Your routing rules, in YAML |
| **Ingress controller** | A program that reads those rules and does the routing (NGINX, AWS Load Balancer Controller, Traefik) |

Without a controller, an Ingress does nothing.

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: web
spec:
  ingressClassName: nginx
  rules:
    - host: web.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: web
                port:
                  number: 80
```

- `ingressClassName` picks the controller.
- `pathType: Prefix` matches `/` and everything below it.
- TLS: add a `tls:` section with a Secret that holds the certificate (cert-manager or ACM automate this).

**On AWS (EKS)** the AWS Load Balancer Controller turns an Ingress into an **Application Load Balancer** (Week 10). On kind we use ingress-nginx.

## 2. Probes

Kubernetes checks containers with three kinds of probes:

| Probe | Question | If it fails |
|-------|----------|-------------|
| **readinessProbe** | Is the app ready to receive traffic? | The Pod is removed from Service endpoints. Not restarted |
| **livenessProbe** | Is the app stuck? | The container is restarted |
| **startupProbe** | Has a slow app finished starting? | Holds off liveness and readiness until it passes |

```yaml
readinessProbe:
  httpGet:
    path: /health
    port: 8080
  initialDelaySeconds: 3
  periodSeconds: 5
  failureThreshold: 3
livenessProbe:
  httpGet:
    path: /health
    port: 8080
  initialDelaySeconds: 10
  periodSeconds: 10
  failureThreshold: 3
```

Probe types: `httpGet`, `tcpSocket`, `exec` (run a command), and `grpc`.

### Why readiness matters for rollouts

During a rolling update the new Pod only counts as available when its readiness probe passes. Without it, traffic can hit a Pod that is still starting, which causes 502 and 503 errors.

### Rules of thumb

- **Readiness** checks that the app can serve now (and can reach what it needs).
- **Liveness** should be simple and only detect a truly stuck process. Do not make it depend on a database, or a database outage restarts every Pod.
- Use a startup probe for slow starters instead of a very long liveness delay.
- Keep probe endpoints cheap and unauthenticated.

## 3. Commands

| Command | Use |
|---------|-----|
| `kubectl get ingress` | Rules and address |
| `kubectl describe ingress web` | Backends and events |
| `kubectl get pods` | `READY 0/1` means the readiness probe fails |
| `kubectl describe pod x` | Probe failures appear in events |
| `kubectl get endpoints web` | Only Ready Pods are listed |
| `kubectl logs -n ingress-nginx deploy/ingress-nginx-controller` | Controller logs |

## Real projects

- One ALB (or NGINX) in front of many services, with host and path rules
- Certificates by ACM or cert-manager
- Probes are required by most platform teams and checked in reviews
- Readiness plus rolling updates is what gives zero-downtime deploys

## Common mistakes

| Mistake | Fix |
|---------|-----|
| An Ingress without a controller | Install one and set `ingressClassName` |
| Wrong Service name or port in the Ingress | Match the Service. Check `describe ingress` |
| Liveness probe too strict or too early | Add `initialDelaySeconds` or a startup probe, relax thresholds |
| Liveness checks the database | Keep liveness local. Put dependency checks in readiness if needed |
| No readiness probe | Traffic reaches Pods that are not ready |
| Probe path needs a login | Use an open health endpoint |

## Recap

- Ingress is routing rules, and a controller carries them out.
- Readiness controls traffic, liveness controls restarts, startup protects slow starters.
- Probes plus rolling updates give safe releases.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
