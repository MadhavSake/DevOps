# Class 23: Services and Cluster DNS

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 11, 12, and 22

Pods come and go, and each new Pod gets a new IP. A **Service** gives a group of Pods one stable address and name, and spreads traffic across them.

## 1. The problem

```
Pod web-abc  10.244.1.5   <- can be replaced at any time
Pod web-def  10.244.2.7
Pod web-ghi  10.244.1.9
```

Other apps cannot track Pod IPs. They call the Service instead.

## 2. A Service

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  type: ClusterIP
  selector:
    app: web
  ports:
    - name: http
      port: 80
      targetPort: 8080
```

- `selector` picks Pods by label. It must match the Pod labels.
- `port` is the Service port (what clients call).
- `targetPort` is the container port.
- Kubernetes tracks the ready Pods behind the Service as **EndpointSlices**.

```
client --> Service web (ClusterIP 10.96.12.5:80)
              |-- Pod 10.244.1.5:8080
              |-- Pod 10.244.2.7:8080
              `-- Pod 10.244.1.9:8080
```

## 3. Service types

| Type | Reach it from | Use |
|------|--------------|-----|
| **ClusterIP** (default) | Inside the cluster only | Internal services, databases |
| **NodePort** | `nodeIP:30000-32767` | Simple tests. Rare in production |
| **LoadBalancer** | A cloud load balancer (ALB or NLB on AWS) | Expose a service to the internet |
| **ExternalName** | A DNS alias to an outside name | Point to an external service |

kind has no cloud load balancer, so use `port-forward` or NodePort for tests. On EKS a `LoadBalancer` Service or an Ingress creates an AWS load balancer (Week 10).

## 4. Cluster DNS

Every Service gets a DNS name:

```
<service>.<namespace>.svc.cluster.local
```

- In the same namespace, `web` is enough.
- From another namespace, use `web.dev` or the full name.
- So the app talks to `redis:6379` or `http://web/`, never to an IP.

This is the same idea as Docker Compose service names (Class 18), now at cluster scale.

## 5. Commands

| Command | Use |
|---------|-----|
| `kubectl get svc` | Services and their ClusterIPs |
| `kubectl get endpoints web` or `kubectl get endpointslices` | The Pod IPs behind a Service |
| `kubectl describe svc web` | Selector, ports, endpoints |
| `kubectl port-forward svc/web 8080:80` | Reach a Service from your laptop |
| `kubectl run tmp --rm -it --image=curlimages/curl -- sh` | A throwaway Pod to test from inside |

## 6. Debugging a Service that does not work

1. `kubectl get pods -l app=web`: are the Pods `Running` and `Ready`?
2. `kubectl get endpoints web`: is the list **empty**? Then the selector does not match, or the Pods are not ready.
3. Does `targetPort` match the port the app listens on?
4. Test from inside: `curl http://web` from a temporary Pod.
5. Check DNS: `nslookup web` inside the Pod.
6. NetworkPolicy blocking traffic? (Week 6)

An empty endpoint list is the cause of most "503 from the Service" problems.

## Real projects

- Frontend calls backend, backend calls the database, all by Service name
- A LoadBalancer Service or Ingress puts the app on the internet
- Debugging "503" and "connection refused" starts with `kubectl get endpoints`
- Microservices use Service names as their contracts

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Selector does not match Pod labels | Compare `kubectl get pods --show-labels` with the Service |
| `targetPort` wrong | Use the port the container listens on |
| Pods not ready | A Service sends traffic only to ready Pods. Fix readiness (Week 6) |
| Using Pod IPs in config | Use the Service DNS name |
| Using NodePort in production | Use an Ingress or LoadBalancer |
| Expecting LoadBalancer to work on kind | Use port-forward, or add a local LB tool |

## Recap

- A Service is a stable name and IP in front of changing Pods.
- ClusterIP for internal, LoadBalancer for external traffic.
- DNS gives `service.namespace.svc.cluster.local`.
- Empty endpoints mean the selector or readiness is wrong.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
