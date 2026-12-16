# Hints: Class 30

- **Task 2:** After a crash, the current container is new and its logs may be empty. `--previous` shows the run that died.
- **Task 5:** `kubectl get pods -A --field-selector=status.phase!=Running`.
- **Task 6:** `kubectl get events -n NS --field-selector type=Warning --sort-by=.lastTimestamp`.
- **Task 7:** `kubectl debug -it POD --image=busybox:1.36 --target=CONTAINER`.
- **Task 8:** `kubectl get pod POD -o jsonpath='{.status.containerStatuses[0].lastState.terminated}'`.
- **Task 9:** `kubectl get deploy -n NS --no-headers | awk '{split($2,a,"/"); if (a[1]!=a[2]) print}'`.
- **Task 10:** Start with what changed, then work from the user inward: Ingress, controller logs, Service, endpoints, Pods, readiness, app logs.
- **Task 11:** Different ConfigMaps or Secrets, namespace, key names, and permissions.
- **Task 12:** `kubectl describe node`, kubelet and container runtime logs, disk or memory pressure.
