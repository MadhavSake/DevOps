# POC 24: Config and secrets without rebuilding the image

**Goal:** Inject settings from a ConfigMap and a Secret as environment variables and files, see how updates behave, and prove that base64 is not protection.
**Time:** 30 min
**Track:** Local (kind). Cost: free. The password in the file is a demo value, not a real one.

File: [config-deploy.yaml](config-deploy.yaml). It has a ConfigMap, a Secret, and a Deployment that uses both. The sample app shows `APP_VERSION` in its response, so you can see the ConfigMap value.

## Part A: deploy

```bash
kubectl config current-context
kubectl apply -f config-deploy.yaml
kubectl get configmap,secret,deploy,pods
kubectl port-forward deploy/web 8080:8080 &
sleep 2 && curl -s localhost:8080/ ; kill %1
```

Expected: `"version":"config-1"`, which came from the ConfigMap, not from the image.

## Part B: see the injected values

```bash
POD=$(kubectl get pods -l app=web -o name | head -n 1)
kubectl exec $POD -- env | grep -E "APP_VERSION|LOG_LEVEL|DB_PASSWORD"
kubectl exec $POD -- ls -l /etc/app
kubectl exec $POD -- cat /etc/app/app.properties
```

## Part C: base64 is not encryption

```bash
kubectl get secret web-secret -o yaml
kubectl get secret web-secret -o jsonpath='{.data.DB_PASSWORD}' ; echo
kubectl get secret web-secret -o jsonpath='{.data.DB_PASSWORD}' | base64 -d ; echo
```

Anyone who can `get` the Secret can read the value. This is why RBAC and encryption at rest matter.

## Part D: updating config

1. Change the ConfigMap in the file: `APP_VERSION: "config-2"`. Apply it.

   ```bash
   kubectl apply -f config-deploy.yaml
   kubectl exec $POD -- env | grep APP_VERSION          # still config-1
   kubectl exec $POD -- cat /etc/app/app.properties     # the file may update after a minute
   ```

   Environment variables do **not** change in a running Pod.

2. Restart so the Pods read the new value:

   ```bash
   kubectl rollout restart deploy/web
   kubectl rollout status deploy/web
   kubectl port-forward deploy/web 8080:8080 &
   sleep 2 && curl -s localhost:8080/ ; kill %1          # config-2
   ```

## Part E: break and fix

1. Reference a key that does not exist (`key: DB_PASS` in `secretKeyRef`). Apply and read the Pod status:

   ```bash
   kubectl get pods
   kubectl describe pod -l app=web | grep -iE "error|couldn't find key" | head -n 5
   ```

   Expected: `CreateContainerConfigError` with `couldn't find key DB_PASS in Secret`.

2. Fix the key and apply again.

3. Create a Secret from the command line instead of YAML (no value in a file):

   ```bash
   kubectl create secret generic api-key --from-literal=TOKEN='not-a-real-token'
   kubectl get secret api-key -o jsonpath='{.data.TOKEN}' | base64 -d ; echo
   kubectl delete secret api-key
   ```

## Part F: what a team would do instead

Read about these (no setup now), and write one sentence on when you would pick each:

- External Secrets Operator or the Secrets Store CSI driver with AWS Secrets Manager (Week 12)
- Sealed Secrets (encrypted Secret manifests that are safe to store in Git)
- IAM roles for service accounts (IRSA) or EKS Pod Identity, so Pods get AWS access with no stored keys

## Verify

- The same image showed a different version after you changed only the ConfigMap and restarted.
- You decoded a Secret with `base64 -d`.
- You saw `CreateContainerConfigError` and fixed it.

## Cleanup

```bash
kubectl delete -f config-deploy.yaml
```
