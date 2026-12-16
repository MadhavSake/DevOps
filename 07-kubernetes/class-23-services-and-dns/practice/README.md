# Practice: Class 23

## 🟢 Easy

1. Explain `port` and `targetPort` in a Service.
2. What is the full DNS name of a Service called `db` in the namespace `prod`?
3. List the four Service types and one use of each.
4. Run `kubectl get endpoints` for a Service. What do you see?

## 🟡 Medium

5. Create a `dev` namespace, deploy the app and Service there, and call it from the `default` namespace. Which name do you use?
6. Expose the Deployment as a NodePort Service. Find the port with `kubectl get svc` and reach it through the kind node IP (`docker inspect` or `kubectl get nodes -o wide`).
7. Create a second Deployment (`api`, nginx) and a Service for it. Make the app call it with `curl http://api` from a temporary Pod.
8. Add a second port to a Service (`port: 9090` to the same `targetPort`). Explain when a Service needs more than one port.
9. Use `kubectl get endpointslices -o yaml` and find the Pod IPs and the `ready` flag.

## 🔴 Hard

10. Break-and-fix: the Service exists, `kubectl get endpoints` shows IPs, but `curl http://web` is refused. Use a wrong `targetPort` to reproduce it, then fix it.
11. Break-and-fix: set a readiness problem (change the container to `command: ["sleep","3600"]` temporarily). Why do endpoints become empty even though Pods are `Running`? (Readiness probes come in Week 6, so use the fact that nothing listens.)
12. Scenario: 20 percent of requests fail after a rollout. One Pod answers with errors and is still `Ready`. How would you find the Pod and what would you add to prevent it?
13. Explain what `kube-proxy` does for a ClusterIP and why the ClusterIP is not pingable.

## Self-check

- I can follow traffic from a client to a Pod through a Service.
- I check `kubectl get endpoints` first when a Service fails.
- I use Service names, never Pod IPs.

Solutions: [solutions/README.md](solutions/README.md)
