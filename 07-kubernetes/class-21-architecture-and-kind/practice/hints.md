# Hints: Class 21

- **Task 3:** `kube-system` holds the system pods. `local-path-storage` is kind's storage provisioner.
- **Task 4:** `create` fails if the object exists. `apply` creates or updates, and is the declarative way.
- **Task 5:** `kubectl explain pod.spec.containers.resources.limits`. Values are `cpu` and `memory`.
- **Task 6:** Containers in one Pod share a network namespace, so one reaches the other on `localhost`.
- **Task 7:** Names only need to be unique within a namespace.
- **Task 9:** `kubectl config use-context kind-second`.
- **Task 10:** Events say `Insufficient memory`. Lower the request.
- **Task 11:** `kubectl describe pod` shows `Failed to pull image` and the reason.
- **Task 12:** The node becomes `NotReady` after a short delay. Pods are evicted after about five minutes, depending on tolerations.
- **Task 13:** API server validates and stores in etcd. The scheduler binds the Pod to a node. The kubelet on that node tells containerd to pull and start the containers.
