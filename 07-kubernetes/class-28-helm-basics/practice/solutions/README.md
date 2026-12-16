# Solutions: Class 28

**1.** A chart is a package of templates and default values. A release is one installed instance of a chart in a cluster, with a name and a revision history. Values are the settings that fill the templates.

**2.** `install` fails if the release name already exists. `upgrade --install` installs when missing and upgrades otherwise, so it works for the first run and every later run. Use it in pipelines.

**3.** `helm template` renders the final Kubernetes YAML locally without a cluster. In CI you lint it, validate the schema (kubeconform), scan it (Trivy config), and diff it before deploying.

**4.** `Chart.yaml` (metadata), `values.yaml` (defaults), `values-dev.yaml` and `values-prod.yaml` (environment overrides), `templates/_helpers.tpl` (name and label helpers), `deployment.yaml`, `service.yaml`, `configmap.yaml`, `ingress.yaml` (optional), `hpa.yaml` (optional), `NOTES.txt` (post-install message), and `.helmignore`.

**5.**
```yaml
  ports:
    - name: http
      port: {{ .Values.service.port }}
      targetPort: http
      {{- if and (eq .Values.service.type "NodePort") .Values.service.nodePort }}
      nodePort: {{ .Values.service.nodePort }}
      {{- end }}
```

**6.**
```yaml
          {{- with .Values.env }}
          env:
            {{- toYaml . | nindent 12 }}
          {{- end }}
```
with `env: [{name: LOG_LEVEL, value: debug}]` in values. This goes in the container section.

**7.** In the Pod template metadata:
```yaml
      annotations:
        checksum/config: ...
        {{- with .Values.podAnnotations }}
        {{- toYaml . | nindent 8 }}
        {{- end }}
```
and the same pattern for labels. Check the indentation with `helm template`.

**8.** `image: "{{ .Values.image.repository }}:{{ required "image.tag is required" .Values.image.tag }}"`. With an empty tag, `helm template` stops with that message.

**9.** `helm package ./journey-web`, `tar tzf journey-web-0.1.0.tgz`, `helm install web2 ./journey-web-0.1.0.tgz -n helm-lab`.

**10.** All names are built from `.Release.Name` in the `fullname` helper, so `a-journey-web` and `b-journey-web` differ. Selector labels also include the release name (`app.kubernetes.io/instance`).

**11.** Use `nindent 2` where `4` is needed. `helm template --debug` prints the rendered YAML and the parse error with a line number, so you can see which indentation is wrong.

**12.** `spec.selector` of a Deployment is immutable. If you change `selectorLabels` in the chart, the upgrade tries to change it and fails. Selector labels must never change after the first install, and they should not include values such as the chart version.

**13.**
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: {{ include "journey-web.fullname" . }}-migrate
  annotations:
    "helm.sh/hook": pre-upgrade
    "helm.sh/hook-delete-policy": hook-succeeded
spec:
  template:
    spec:
      restartPolicy: Never
      containers:
        - name: migrate
          image: busybox:1.36
          command: ["sh", "-c", "echo migrating"]
```

**14.** `helm history rel -n ns` shows the status of each revision. `helm status rel` shows the current one. If a run was interrupted and the release is `pending-upgrade`, roll back to the last `deployed` revision (`helm rollback rel N`), then fix the cause and run the pipeline again. Use `--atomic` and a CI concurrency lock so overlapping runs cannot happen.
