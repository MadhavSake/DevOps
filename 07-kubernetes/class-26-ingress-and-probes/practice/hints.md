# Hints: Class 26

- **Task 1:** The Ingress is a set of rules (data). The controller is the program that applies them.
- **Task 5:** Two `paths` entries under the same host. The longest matching prefix wins.
- **Task 6:** Use a startup probe for apps that take a long time to boot, so liveness does not kill them early.
- **Task 7:** `tcpSocket` only checks that the port accepts connections. Useful for non-HTTP services.
- **Task 8:** `kubectl exec pod -- touch /tmp/healthy` and `rm`.
- **Task 9:** `openssl req -x509 -nodes -newkey rsa:2048 -keyout tls.key -out tls.crt -subj "/CN=web.local"`, then `kubectl create secret tls web-tls --cert=tls.crt --key=tls.key`.
- **Task 10:** A wrong Service name gives 503 with a controller log line about the service not found. No ready Pods gives 503 and an empty endpoints list.
- **Task 11:** Without readiness, a Pod receives traffic as soon as the container starts.
- **Task 12:** Liveness should only check the process itself.
- **Task 13:** The AWS Load Balancer Controller needs an IAM role (IRSA or Pod Identity), tagged subnets (`kubernetes.io/role/elb`), and an Ingress with `ingressClassName: alb` and annotations for scheme and target type.
