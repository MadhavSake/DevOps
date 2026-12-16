# Solutions: Class 24

**1.** A ConfigMap holds non-sensitive settings (log level, feature flags). A Secret holds sensitive data (passwords, tokens, keys). Secrets get extra handling such as RBAC focus and encryption at rest, but they are not safe by default.

**2.**
```bash
kubectl create configmap app --from-literal=MODE=test
kubectl get cm app -o yaml
```

**3.** `kubectl get secret web-secret -o jsonpath='{.data.DB_PASSWORD}' | base64 -d`. Base64 is a reversible encoding, not encryption, so anyone allowed to read the Secret can read the value.

**4.** As environment variables (`env.valueFrom.configMapKeyRef` or `envFrom.configMapRef`) and as files in a volume (`volumes.configMap`).

**5.**
```yaml
volumes:
  - name: cfg
    configMap:
      name: app
      items:
        - key: settings.ini
          path: settings.ini
containers:
  - name: web
    volumeMounts:
      - name: cfg
        mountPath: /etc/app
```
`kubectl exec pod -- cat /etc/app/settings.ini`.

**6.**
```yaml
envFrom:
  - configMapRef:
      name: web-config
env:
  - name: DB_PASSWORD
    valueFrom:
      secretKeyRef:
        name: web-secret
        key: DB_PASSWORD
```

**7.** The mounted file updates within about a minute. The environment variable never changes until the Pod restarts, because environment variables are set when the container starts.

**8.** With `immutable: true`, an update fails (`field is immutable`). You must create a new object (for example `web-config-v2`) and point the Deployment to it. This prevents accidental edits and makes rollouts and rollbacks explicit.

**9.** `kubectl create ns dev; kubectl create ns prod`, create `web-config` with different `APP_VERSION` in each, and `kubectl apply -n dev -f deploy.yaml`, `-n prod`. The same YAML shows different responses.

**10.** Reference a ConfigMap that does not exist. The Pod stays in `CreateContainerConfigError` and `describe` says `configmap "x" not found`. Create the ConfigMap or fix the name, and the Pod starts.

**11.** (1) The value is an env var: restart the Pods. (2) The mount uses `subPath`, which never updates: remove `subPath` or restart. (3) The app reads the file once at startup: restart or add a reload mechanism.

**12.**
```yaml
spec:
  template:
    metadata:
      annotations:
        checksum/config: "<sha256 of the config>"
```
When the config changes, the hash changes, so the Pod template changes and a rollout starts. Helm computes the hash in the template with `sha256sum`.

**13.** `kubectl auth can-i get secrets -n prod --as=<user>` and `kubectl get rolebindings,clusterrolebindings -A -o wide`. Controls: least-privilege RBAC for Secrets, encryption at rest with KMS, an external secret store (AWS Secrets Manager) with rotation, audit logging, and no secrets in Git.
