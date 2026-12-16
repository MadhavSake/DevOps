# Class 24: ConfigMaps and Secrets

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 22 and 23

The same image must run in dev, staging, and production. Only the **configuration** changes. Kubernetes keeps configuration outside the image in ConfigMaps (normal settings) and Secrets (sensitive values).

## 1. Why separate config from the image

- One image, many environments: no rebuild for a changed setting.
- Config changes are reviewed in Git, separate from code.
- Sensitive values never enter an image or a repository.

## 2. ConfigMap

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: web-config
data:
  APP_VERSION: "1.0"
  LOG_LEVEL: "info"
  app.properties: |
    feature.new_ui=true
    timeout=30
```

Use it as **environment variables**:

```yaml
env:
  - name: APP_VERSION
    valueFrom:
      configMapKeyRef:
        name: web-config
        key: APP_VERSION
# or all keys at once
envFrom:
  - configMapRef:
      name: web-config
```

Or as **files** in a volume:

```yaml
volumes:
  - name: config
    configMap:
      name: web-config
containers:
  - name: web
    volumeMounts:
      - name: config
        mountPath: /etc/app
        readOnly: true
```

Each key becomes a file in `/etc/app`.

## 3. Secret

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: web-secret
type: Opaque
stringData:
  DB_PASSWORD: "change-me-in-real-life"
```

- `stringData` lets you write plain text. Kubernetes stores it **base64-encoded** in `data`.
- Base64 is **encoding, not encryption**. Anyone who can read the Secret can decode it.
- Use a Secret the same way as a ConfigMap: `secretKeyRef`, `envFrom: secretRef`, or a volume.

```bash
kubectl create secret generic web-secret --from-literal=DB_PASSWORD='s3cret'
kubectl get secret web-secret -o jsonpath='{.data.DB_PASSWORD}' | base64 -d
```

## 4. Making Secrets safer

| Practice | Why |
|----------|-----|
| Do not commit Secret YAML with real values | Git history is forever |
| Restrict who can read Secrets with RBAC (Week 6) | Reading a Secret equals reading its value |
| Enable encryption at rest (EKS: KMS envelope encryption) | Secrets in etcd are encrypted |
| Use an external store: AWS Secrets Manager with External Secrets or the Secrets Store CSI driver (Week 12) | Central rotation and audit |
| Prefer mounted files to env vars for sensitive data | Env vars leak into logs, crash dumps, and `describe` outputs of some tools |
| Use IAM roles for pods (IRSA / Pod Identity on EKS) for AWS access | No static keys at all |

## 5. How config changes reach the Pod

| Method | After the ConfigMap or Secret changes |
|--------|--------------------------------------|
| Environment variables | **No change** until the Pod restarts |
| Mounted files | Updated in the Pod after a short delay (not for `subPath` mounts) |

To apply env changes: `kubectl rollout restart deploy/web`. A common pattern is to put a hash of the config in a Pod annotation so a change triggers a rollout (Helm does this).

## 6. Other options

- `immutable: true` on a ConfigMap or Secret prevents accidental edits and reduces API server load.
- Namespaced: a Pod can only use ConfigMaps and Secrets in its own namespace.
- Size limit: about 1 MiB per object.

## Real projects

- Environment-specific values live in ConfigMaps (or Helm values) per environment
- Database passwords come from AWS Secrets Manager into Secrets
- A rollout restart after a config change is routine
- Audits ask: who can read Secrets?

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Thinking base64 is secure | It is not. Control access and encrypt at rest |
| Committing Secret manifests | Use sealed or external secrets |
| Expecting env vars to update live | Restart the Pods |
| Putting secrets in the image or ConfigMap | Use a Secret or an external store |
| Typo in a key name | Pod fails with `CreateContainerConfigError`. Read `describe` |
| ConfigMap in the wrong namespace | It must be in the Pod's namespace |

## Recap

- ConfigMap for settings, Secret for sensitive values. Neither goes into the image.
- Inject as env vars or as files.
- Base64 is not encryption. Use RBAC, encryption at rest, and external secret stores.
- Env vars need a restart to update.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
