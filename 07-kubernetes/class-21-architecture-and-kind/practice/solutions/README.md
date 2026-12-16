# Solutions: Class 21

**1.** API server (front door for all requests), etcd (stores cluster state), scheduler (picks a node for a Pod), controller manager (runs reconciliation loops such as replacing failed Pods).

**2.** The kubelet runs on each node. It receives Pod specs for that node, tells the container runtime to start the containers, checks their health, and reports status to the API server.

**3.** `kube-system` (system components), `local-path-storage` (kind's storage provisioner), and possibly `kube-public` and `kube-node-lease` (usually empty of pods). Your own pods go in `default` or your namespaces.

**4.** `create` makes a new object and fails if it exists. `apply` creates or updates it to match the file, so it is repeatable and fits Git-based workflows.

**5.** `kubectl explain pod.spec.containers.resources.limits` shows it is a map of resource names to quantities, such as `cpu: "500m"` and `memory: 256Mi`.

**6.**
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: two
spec:
  containers:
    - name: web
      image: nginx:1.27
    - name: helper
      image: busybox:1.36
      command: ["sleep", "3600"]
```
`kubectl exec two -c helper -- wget -qO- localhost:80` returns the nginx page, because both containers share localhost.

**7.** Names must be unique only inside one namespace, so `dev/hello` and `prod/hello` can both exist.

**8.** `kubectl label pod hello env=dev`, then `kubectl get pods -l env=dev` and `kubectl get pods --show-labels`.

**9.** `kubectl config get-contexts`, `kubectl config use-context kind-second`, and `kubectl config use-context kind-devops` to go back.

**10.** The Pod stays `Pending`. `kubectl describe pod` shows `0/3 nodes are available: Insufficient memory`. Lower `resources.requests.memory` to something that fits (for example 64Mi) and apply again.

**11.** The status is `ErrImagePull`, then `ImagePullBackOff`. The event says `manifest unknown` or `not found`. Fix the tag and apply again.

**12.** The node goes `NotReady` after about 40 seconds. After the eviction timeout (about 5 minutes) Pods managed by a Deployment are recreated on other nodes. A bare Pod is not recreated. Starting the container again brings the node back.

**13.** (1) kubectl sends the YAML to the API server. (2) The API server authenticates, validates, and stores the Pod in etcd as `Pending`. (3) The scheduler sees an unscheduled Pod and sets its node. (4) The kubelet on that node sees the Pod, asks containerd to pull the image and start the containers. (5) The kubelet reports status back to the API server. (6) `kubectl get pods` shows `Running`.
