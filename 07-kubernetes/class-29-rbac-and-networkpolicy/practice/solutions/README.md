# Solutions: Class 29

**1.** A Role is a set of permissions in one namespace. A RoleBinding gives a Role (or ClusterRole) to subjects in that namespace. A ClusterRole is a set of permissions cluster-wide or for cluster-scoped resources. A ClusterRoleBinding gives a ClusterRole across the cluster. A ServiceAccount is an identity for Pods and tools.

**2.** `can-i` answers yes or no for one action as a given identity. `--list` prints every permission that identity has in the namespace.

**3.** It selects all Pods in the namespace. With no allow rules for a direction in `policyTypes`, all traffic in that direction to those Pods is denied.

**4.** The Kubernetes API only stores the policy. The CNI plugin applies it in the data plane. If the plugin does not implement NetworkPolicy, the policy has no effect.

**5.**
```yaml
kind: Role
metadata: { name: deployment-updater, namespace: journey }
rules:
  - apiGroups: ["apps"]
    resources: ["deployments"]
    verbs: ["get", "list", "patch", "update"]
```
Create the ServiceAccount `deployer` and a RoleBinding, and check `kubectl auth can-i patch deployments -n journey --as=system:serviceaccount:journey:deployer` (yes) and `delete pods` (no).

**6.** Nodes are not namespaced, so you need a ClusterRole (`resources: ["nodes"]`, `verbs: ["get","list","watch"]`) and a ClusterRoleBinding. A namespaced Role cannot grant access to cluster-scoped resources.

**7.**
```bash
kubectl run api -n secure-lab --rm -it --restart=Never --image=curlimages/curl \
  --overrides='{"spec":{"serviceAccountName":"reader","automountServiceAccountToken":true}}' -- sh
TOKEN=$(cat /var/run/secrets/kubernetes.io/serviceaccount/token)
curl -sk -H "Authorization: Bearer $TOKEN" https://kubernetes.default.svc/api/v1/namespaces/secure-lab/pods | head -n 20
curl -sk -X DELETE -H "Authorization: Bearer $TOKEN" https://kubernetes.default.svc/api/v1/namespaces/secure-lab/pods/x
```
The list works. The delete returns `403 Forbidden`.

**8.**
```yaml
kind: NetworkPolicy
metadata: { name: web-egress, namespace: secure-lab }
spec:
  podSelector: { matchLabels: { app: web } }
  policyTypes: ["Egress"]
  egress:
    - to:
        - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: kube-system } }
      ports:
        - { protocol: UDP, port: 53 }
        - { protocol: TCP, port: 53 }
    - to:
        - podSelector: { matchLabels: { app: redis } }
      ports:
        - { protocol: TCP, port: 6379 }
```
`kubectl exec deploy/web -n secure-lab -- python -c "import urllib.request;urllib.request.urlopen('https://example.com',timeout=5)"` now fails.

**9.**
```yaml
ingress:
  - from:
      - namespaceSelector:
          matchLabels: { team: frontend }
```
Label the namespace with `kubectl label ns frontend team=frontend`.

**10.** The default-deny egress policy also blocks Pod-to-DNS traffic, so names stop resolving. Add an egress rule that allows UDP and TCP port 53 to the `kube-dns` Pods in `kube-system`.

**11.** Find what they need: usually reading logs or Pod status in one namespace. Give a Role with `get`, `list` on `pods` and `pods/log` (and not `secrets`). If they truly need Secret values, grant a narrow Role for named Secrets (`resourceNames`), time-limited, and approved. Audit with `kubectl auth can-i --list`, review RoleBindings regularly, and enable API audit logs.

**12.**
```yaml
securityContext:
  runAsNonRoot: true
  runAsUser: 10001
  readOnlyRootFilesystem: true
  allowPrivilegeEscalation: false
  capabilities: { drop: ["ALL"] }
volumeMounts:
  - { name: tmp, mountPath: /tmp }
volumes:
  - { name: tmp, emptyDir: {} }
```
The image already runs as uid 10001. A read-only root filesystem breaks gunicorn's temp files, so add an `emptyDir` at `/tmp` (and set `--worker-tmp-dir /dev/shm` if needed).

**13.** Start a test Pod with the frontend's labels in the frontend namespace and try `nc -zv db 5432` (or `psql`). Before the policy it connects. After a default-deny plus an allow from the backend only, it times out. Keep the policy YAML, the commands, and the output as evidence, and add the test to CI (for example with `kubectl` jobs in a test cluster).
