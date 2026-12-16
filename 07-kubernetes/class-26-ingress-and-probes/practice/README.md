# Practice: Class 26

## 🟢 Easy

1. Explain the difference between an Ingress and an Ingress controller.
2. Write what each probe does when it fails: readiness, liveness, startup.
3. Why does the Ingress YAML need `ingressClassName`?
4. Use `kubectl get ingress` and `kubectl describe ingress web`. What do the backends show?

## 🟡 Medium

5. Add a second Deployment and Service (`api`, nginx) and route `web.local/api` to it and `/` to the app. Test both paths.
6. Add a startup probe with `failureThreshold: 30` and `periodSeconds: 2` and explain when you need it.
7. Use a `tcpSocket` readiness probe instead of `httpGet`. When is that useful?
8. Use an `exec` liveness probe that runs `test -f /tmp/healthy`. Create and delete the file with `kubectl exec` and watch restarts.
9. Add TLS to the Ingress with a self-signed certificate Secret (`openssl req -x509 ...`, `kubectl create secret tls`) and test with `curl -k` on port 8443.

## 🔴 Hard

10. Break-and-fix: the Ingress returns `503 Service Temporarily Unavailable`. Reproduce it with a wrong Service name, then with a Service that has no ready Pods. Show how `describe ingress`, `get endpoints`, and the controller logs tell the two apart.
11. Break-and-fix: after every deploy a few requests fail for about 10 seconds. Show that removing the readiness probe causes it, and fix it with a probe and `maxUnavailable: 0`.
12. Break-and-fix: a Pod restarts every 30 seconds because the liveness probe checks the database, and the database is down. Fix the design.
13. Scenario: on EKS your Ingress should create an ALB. List the pieces you need (controller, IAM role for the controller, subnet tags, annotations) and what to check when the ALB does not appear.

## Self-check

- I can say which probe controls traffic and which controls restarts.
- I add readiness probes to every web Deployment.
- I read controller logs when an Ingress misbehaves.

Solutions: [solutions/README.md](solutions/README.md)
