# Hints: Class 24

- **Task 1:** ConfigMap for non-sensitive settings, Secret for passwords, tokens, and keys.
- **Task 3:** `kubectl get secret name -o jsonpath='{.data.KEY}' | base64 -d`.
- **Task 5:** Use a volume of type `configMap` with `items` to pick the key and the file name.
- **Task 7:** Mounted files update after the kubelet sync period, often under a minute. Env vars are fixed at container start.
- **Task 8:** An immutable object cannot be changed. You delete and recreate it. This avoids accidental edits.
- **Task 10:** `kubectl describe pod` shows `configmap "name" not found`.
- **Task 11:** Mounts with `subPath` do not update. Apps may also read the file once at startup.
- **Task 12:** `kubectl rollout restart` changes an annotation under the hood. Helm uses `checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}`.
- **Task 13:** `kubectl auth can-i get secrets --as=system:serviceaccount:default:default` and `kubectl get rolebindings,clusterrolebindings -A`.
