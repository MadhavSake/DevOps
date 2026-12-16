# Practice: Class 24

## 🟢 Easy

1. When do you use a ConfigMap and when a Secret?
2. Create a ConfigMap with `kubectl create configmap app --from-literal=MODE=test` and read it with `kubectl get cm app -o yaml`.
3. Decode a value from a Secret. Why is that possible for anyone with access?
4. Name two ways to give a Pod the values of a ConfigMap.

## 🟡 Medium

5. Mount a ConfigMap as a file at `/etc/app/settings.ini`. Read the file in the Pod.
6. Use `envFrom` to load all keys of a ConfigMap, and one key from a Secret with `secretKeyRef`.
7. Update a ConfigMap that is mounted as a volume. Time how long the Pod needs to see the change. Then do the same for an env var and explain the difference.
8. Make a ConfigMap `immutable: true` and try to edit it. What happens and why is it useful?
9. Create the same ConfigMap in two namespaces with different values (`dev` and `prod`). Deploy the same Deployment YAML in both and show different responses.

## 🔴 Hard

10. Break-and-fix: a Pod shows `CreateContainerConfigError`. Reproduce it with a missing ConfigMap and fix it.
11. Break-and-fix: you changed a ConfigMap, but the app still shows the old value. List three reasons (env var, subPath mount, cached in the app) and how to fix each.
12. Add an annotation with a hash of the config to the Pod template, so a config change triggers a rollout automatically. Explain how Helm does this with `checksum/config`.
13. Scenario: security asks "who can read our Secrets?". Write the commands you would run (`kubectl auth can-i`, listing RoleBindings) and the controls you would propose (RBAC, encryption at rest, external secrets, audit logs).

## Self-check

- I know base64 is not encryption.
- I restart Pods after env var changes.
- I never commit real secrets.

Solutions: [solutions/README.md](solutions/README.md)
