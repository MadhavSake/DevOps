# Practice: Class 21

## 🟢 Easy

1. Name the four control-plane components and one job of each.
2. What does the kubelet do?
3. Run `kubectl get pods -A`. Which namespaces have pods and why?
4. What is the difference between `kubectl create` and `kubectl apply`?

## 🟡 Medium

5. Use `kubectl explain` to find what `spec.containers.resources.limits` accepts.
6. Create a Pod from a YAML file with two containers (nginx and a busybox that sleeps). Show that they share `localhost`.
7. Create two namespaces, `dev` and `prod`, and a Pod in each with the same name. Explain why this works.
8. Add the label `env=dev` to a Pod, then list Pods with `kubectl get pods -l env=dev` and `--show-labels`.
9. Switch kubectl to a second kind cluster (`kind create cluster --name second`) and back. Show the active context each time.

## 🔴 Hard

10. Break-and-fix: a Pod stays `Pending`. Create one that requests `memory: 100Gi`, then find the reason in `kubectl describe pod` and fix it.
11. Break-and-fix: a Pod shows `ErrImagePull`. Use a non-existing image tag, read the events, and fix it.
12. Delete the kind worker container with `docker stop devops-worker`. What happens to the node and to the Pods on it? Start it again and observe.
13. Explain with a diagram what happens, step by step, between `kubectl apply -f pod.yaml` and a running container (API server, etcd, scheduler, kubelet, runtime).

## Self-check

- I can name each component and its job.
- I check my context before I run commands.
- I read `describe` events first when a Pod is not running.

Solutions: [solutions/README.md](solutions/README.md)
