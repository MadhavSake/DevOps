# Hints: Class 28

- **Task 2:** `upgrade --install` installs if the release does not exist and upgrades if it does, so a pipeline can run it every time.
- **Task 3:** `helm template` renders YAML locally. CI can lint it, validate it with kubeconform, and diff it.
- **Task 5:** `{{- if eq .Values.service.type "NodePort" }} nodePort: {{ .Values.service.nodePort }} {{- end }}` under the port.
- **Task 6:** `{{- with .Values.env }} env: {{- toYaml . | nindent 12 }} {{- end }}`.
- **Task 8:** `{{ required "image.tag is required" .Values.image.tag }}`.
- **Task 9:** `helm package` creates `journey-web-0.1.0.tgz`. Install with `helm install web ./journey-web-0.1.0.tgz`.
- **Task 10:** Names include the release name through the `fullname` helper.
- **Task 11:** `helm template --debug` prints the rendered text up to the failure.
- **Task 12:** A Deployment's selector is immutable.
- **Task 13:** Hook Jobs need `helm.sh/hook-delete-policy` to clean up.
- **Task 14:** `helm history rel`, `helm status rel`, then `helm rollback rel <last good>`. A release stuck in `pending-*` after an interrupted run may need a rollback to the last deployed revision.
