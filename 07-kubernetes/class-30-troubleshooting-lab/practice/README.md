# Practice: Class 30

## 🟢 Easy

1. Write the first three commands you run when a Pod is not working, and what each one shows.
2. What does `kubectl logs --previous` show and when do you need it?
3. What exit code means "killed because of memory", and what does 143 mean?
4. Which status do you see for a missing image tag, and which command shows the reason?

## 🟡 Medium

5. Write a one-line command that lists Pods that are not `Running`, across all namespaces.
6. Use `kubectl get events` with a `--field-selector` to show only warnings in one namespace, sorted by time.
7. Use `kubectl debug` to attach an ephemeral container with `busybox` to a running Pod, and run `nslookup` from it.
8. Use `kubectl get pod -o jsonpath` to print the last termination reason and exit code of a restarting container.
9. Extend `triage.sh` to also list Deployments whose `READY` count is lower than desired.

## 🔴 Hard

10. Scenario drill: "Users get `503` from the ingress after a release." Write the exact investigation order (at least eight steps), with the command and the expected finding for each.
11. Scenario drill: "The same Deployment works in dev and fails in prod with `CreateContainerConfigError`." List four differences between the environments that could cause it.
12. Scenario drill: "A node is `NotReady`." Describe what you check on the node, what happens to its Pods, and how you drain and replace it safely (`kubectl cordon`, `drain`).
13. Write a runbook (one page) for `CrashLoopBackOff`: symptoms, commands, common causes, fixes, and when to escalate.

## Self-check

- I follow get, describe, logs, events in that order.
- I can name the cause of each common status.
- I fix in YAML and verify every change.

Solutions: [solutions/README.md](solutions/README.md)
