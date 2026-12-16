# Interview questions: Class 26 (Ingress and probes)

## 🟢 Basic

<details>
<summary>1. What is an Ingress?</summary>

A Kubernetes resource that defines HTTP and HTTPS routing rules from outside the cluster to Services, by host and path. An Ingress controller implements the rules.
</details>

<details>
<summary>2. Ingress vs LoadBalancer Service?</summary>

A LoadBalancer Service creates one cloud load balancer per Service at layer 4. An Ingress shares one entry point for many Services with host and path routing at layer 7, and it can handle TLS.
</details>

<details>
<summary>3. What is the difference between liveness and readiness probes?</summary>

Readiness decides whether a Pod receives traffic. Liveness decides whether the container must be restarted. A failing readiness probe removes the Pod from endpoints. A failing liveness probe restarts the container.
</details>

<details>
<summary>4. What is a startup probe for?</summary>

Slow-starting applications. It delays liveness and readiness checks until the app has started, so the container is not killed during a long startup.
</details>

## 🟡 Practical

<details>
<summary>5. How does a readiness probe help a rolling update?</summary>

A new Pod counts as available only when its readiness probe passes. The Deployment then scales down an old Pod. Without readiness, traffic could reach Pods that are not ready.
</details>

<details>
<summary>6. What would you check for a 503 from the Ingress?</summary>

`kubectl describe ingress` for the backend and events, the Service name and port, `kubectl get endpoints` (is it empty?), the Pods' readiness, and the controller logs.
</details>

<details>
<summary>7. How does an Ingress get TLS?</summary>

A `tls` section references a Secret with the certificate and key. Tools such as cert-manager (Let's Encrypt) create and renew the Secret. On AWS, ACM certificates attach to the ALB through annotations.
</details>

## 🔴 Scenario

<details>
<summary>8. Pods restart every few minutes and users see errors. The liveness probe calls a downstream database. What is wrong?</summary>

Liveness should detect a stuck process, not a failing dependency. When the database has a problem, every Pod fails liveness and restarts, making the outage bigger. Use a simple liveness endpoint, and use readiness (or app-level handling) for dependency issues.

**Interviewer looks for:** knowing what liveness is for.
</details>

<details>
<summary>9. A deploy causes a few seconds of 502s each time. How do you fix it?</summary>

Add a readiness probe so traffic goes only to ready Pods, set `maxUnavailable: 0` and a `maxSurge`, handle SIGTERM for graceful shutdown, and add a short `preStop` delay so the load balancer deregisters the Pod before it stops.

**Interviewer looks for:** both startup (readiness) and shutdown (graceful termination).
</details>

<details>
<summary>10. How does an Ingress become an ALB on EKS?</summary>

The AWS Load Balancer Controller watches Ingress objects with `ingressClassName: alb`, then creates an ALB, listeners, and target groups, and registers Pod IPs (target type ip). It needs an IAM role, correctly tagged subnets, and annotations for scheme and certificates.

**Interviewer looks for:** controller, IAM, and subnet tags.
</details>
