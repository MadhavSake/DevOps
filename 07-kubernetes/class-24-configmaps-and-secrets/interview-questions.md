# Interview questions: Class 24 (ConfigMaps and Secrets)

## 🟢 Basic

<details>
<summary>1. What is the difference between a ConfigMap and a Secret?</summary>

A ConfigMap stores non-sensitive configuration. A Secret stores sensitive data such as passwords and tokens. Both are injected into Pods as environment variables or files. Secrets have extra handling, but are only base64-encoded by default.
</details>

<details>
<summary>2. Is a Kubernetes Secret encrypted?</summary>

Not by default. It is base64-encoded, which is not encryption. Enable encryption at rest (KMS on EKS), restrict access with RBAC, and consider an external secret store.
</details>

<details>
<summary>3. Why keep configuration out of the image?</summary>

So one image works in every environment, config changes need no rebuild, and secrets never end up in an image or repository.
</details>

<details>
<summary>4. How can a Pod consume a ConfigMap?</summary>

As environment variables (`env`, `envFrom`) or as files mounted from a volume.
</details>

## 🟡 Practical

<details>
<summary>5. You updated a ConfigMap but the app still uses the old value. Why?</summary>

Environment variables are read at container start, so the Pod needs a restart (`kubectl rollout restart`). Volume mounts update after a delay, except with `subPath`, and the app may only read the file at startup.
</details>

<details>
<summary>6. What does `CreateContainerConfigError` mean?</summary>

The kubelet could not build the container configuration, usually because a referenced ConfigMap, Secret, or key does not exist. `kubectl describe pod` names the missing object.
</details>

<details>
<summary>7. How do you trigger a rollout when a ConfigMap changes?</summary>

Put a hash of the config in a Pod template annotation (Helm does this with `checksum/config`), or run `kubectl rollout restart`. Tools such as Reloader can watch config changes.
</details>

## 🔴 Scenario

<details>
<summary>8. How would you manage secrets for production on EKS?</summary>

Keep secrets in AWS Secrets Manager (or SSM Parameter Store), sync them into the cluster with External Secrets or the Secrets Store CSI driver, give Pods access via IAM roles (IRSA or Pod Identity) instead of static keys, enable encryption at rest with KMS, restrict Secret access with RBAC, and enable audit logging. Rotate regularly.

**Interviewer looks for:** no secrets in Git, IAM roles instead of keys, and rotation.
</details>

<details>
<summary>9. A developer committed a Kubernetes Secret manifest with a real password. What do you do?</summary>

Rotate the password immediately. Remove the file from the history if needed, add a rule to block such files (pre-commit or secret scanning), and move to a safer approach: Sealed Secrets, SOPS, or an external secret operator.

**Interviewer looks for:** rotate first.
</details>

<details>
<summary>10. Should secrets be passed as environment variables or as mounted files?</summary>

Files are generally safer because environment variables can show up in logs, crash reports, process listings, and `describe` output, and child processes inherit them. Env vars are simpler and widely used, so the key is access control and not logging them.

**Interviewer looks for:** a reasoned trade-off.
</details>
