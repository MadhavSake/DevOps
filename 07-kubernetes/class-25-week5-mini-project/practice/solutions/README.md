# Solutions: Class 25

The reference manifests are in the [k8s](k8s/) folder: `00-namespace.yaml`, `10-redis.yaml`, `20-web-config.yaml`, and `30-web.yaml`.

**1.** Client, then Service `web` (port 80), then three web Pods (container port 8080). The Pods read `web-config` and `web-secret`, and call Service `redis` (6379), which points to one Redis Pod. Everything is in the `journey` namespace.

**2.** `kubectl get all,cm,secret -n journey`. `get all` does not include ConfigMaps or Secrets (and not PVCs or Ingress).

**3.** `kubectl get all,cm,secret -n journey --show-labels`. The shared label `part-of: journey` lets you select everything that belongs to the app with `-l part-of=journey`, for example to delete or monitor it.

**4.** Set `replicas: 5` in `30-web.yaml` and run `kubectl apply -f k8s/30-web.yaml`. The file stays the source of truth.

**5.** Copy `k8s/` to `k8s-dev/`, set `namespace: journey-dev` everywhere, set `replicas: 1` and `APP_VERSION: "dev"`, create the namespace first, and apply. Both stacks run side by side.

**6.** `kubectl diff -f k8s/` prints the differences between the files and the live objects, so you can review a change before it is applied. CI pipelines use it as a preview.

**8.** A new teammate asks for the value through a secret manager or a secure channel, and creates the Secret with `kubectl create secret generic web-secret --from-literal=API_TOKEN=...`. In a real setup an External Secrets controller does this from AWS Secrets Manager.

**9.** Pods start at the same time, so the web app may try Redis before it is ready. Fix: make the app retry connections, and in Week 6 add readiness probes (and optional init containers) so traffic goes only to ready Pods.

**10.** The error is `namespaces "journey" not found`. Apply the Namespace before namespaced objects. Number files (`00-`, `10-`, ...) or apply the namespace file first.

**11.** Add a PersistentVolumeClaim:
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: redis-data
  namespace: journey
spec:
  accessModes: ["ReadWriteOnce"]
  resources:
    requests:
      storage: 1Gi
```
Mount it at `/data` in the Redis Deployment, and start Redis with `args: ["redis-server", "--appendonly", "yes"]`. Delete the Pod and check that `hits` continues. For real databases use a StatefulSet.

**12.** Check that `kubectl port-forward svc/web 8080:80 -n journey` works, that the Service type is ClusterIP (not reachable from outside by design), and that kind has no cloud LB. Expose it properly with an Ingress plus the kind port mapping (Week 6), or a LoadBalancer Service or Ingress with the AWS Load Balancer Controller on EKS.
