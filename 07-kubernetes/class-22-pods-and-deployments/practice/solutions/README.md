# Solutions: Class 22

**1.** The Deployment declares the desired state and manages updates. It creates a ReplicaSet for each Pod template version. The ReplicaSet keeps N Pods running. The Pods run the containers.

**2.** Example: `web-7d9c8b6f5` is the ReplicaSet (Deployment name plus a hash of the Pod template) and `web-7d9c8b6f5-abcde` is a Pod (ReplicaSet name plus a random suffix). A new template produces a new hash and a new ReplicaSet.

**3.** `requests` is what the scheduler reserves when placing the Pod. `limits` is the maximum the container may use: CPU is throttled above the limit, and a container that exceeds its memory limit is killed (OOMKilled).

**4.** `kubectl get pods -l app=web -o wide` (the `NODE` column).

**5.** With `maxUnavailable: 0` and `maxSurge: 1`, Kubernetes starts one extra new Pod, waits until it is ready, and only then stops one old Pod. It is safer but slower and needs spare capacity.

**6.** `kubectl rollout history deploy/web --revision=2` prints the Pod template of that revision. With the `change-cause` annotation, the history lists your message.

**7.** Scaling to 0 keeps the Deployment and the ReplicaSet but terminates all Pods. Scaling to 3 creates new Pods.

**8.** While paused, `kubectl set image` records the change but starts no rollout. After `kubectl rollout resume deploy/web`, all pending changes roll out in one update.

**9.** A bare Pod (`kubectl run`) is gone for good after deletion. A Pod owned by a ReplicaSet is replaced right away.

**10.** The error says the selector is immutable (`field is immutable`). Changing it would orphan the existing Pods. Delete and recreate the Deployment if you really need a new selector.

**11.** The Pod restarts with `OOMKilled` and eventually `CrashLoopBackOff`. `kubectl describe pod` shows `Reason: OOMKilled`. Raise the memory limit to a realistic value, such as 128Mi.

**12.** `kubectl describe pod` events: `0/3 nodes are available: 3 Insufficient cpu`. Lower the request.

**13.** (1) `kubectl rollout undo deploy/web` is fast and fine in an emergency, but the cluster then differs from Git. (2) Apply the old YAML from Git, which is auditable. (3) `helm rollback` when Helm manages the release. In GitOps, revert the commit in Git and let the tool sync, so Git stays the single source of truth.
