# Class 28: Helm Basics

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 22 to 27

A real app needs a Deployment, Service, ConfigMap, Ingress, HPA, and more, with different values per environment. Copying and editing YAML does not scale. **Helm** is the package manager for Kubernetes: it templates the YAML, installs it as a **release**, and can upgrade or roll it back. In Week 10 you use Helm on EKS, and in Week 11 Argo CD deploys Helm charts from Git.

## 1. Concepts

| Term | Meaning |
|------|---------|
| **Chart** | A package: templates plus default values |
| **Values** | The settings you change per environment (`values.yaml`, `-f file`, `--set`) |
| **Release** | One installed instance of a chart in a cluster, with a name and a history |
| **Repository** | A place that serves charts (including OCI registries such as ECR) |

```
chart (templates + defaults)  +  values  --helm-->  Kubernetes YAML  -->  release
```

Helm 3 has no server component. It talks to the cluster with your kubeconfig and stores release data as Secrets in the namespace.

## 2. Chart layout

```
journey-web/
  Chart.yaml          # name, chart version, app version
  values.yaml         # default values
  templates/
    _helpers.tpl      # reusable template snippets (names, labels)
    deployment.yaml
    service.yaml
    configmap.yaml
    ingress.yaml
    NOTES.txt         # text shown after install
  .helmignore
```

## 3. Templates

Templates are YAML with Go template placeholders:

```yaml
replicas: {{ .Values.replicaCount }}
image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
name: {{ include "journey-web.fullname" . }}
{{- if .Values.ingress.enabled }}
...
{{- end }}
resources:
  {{- toYaml .Values.resources | nindent 12 }}
```

| Object | What it holds |
|--------|---------------|
| `.Values` | Your values |
| `.Release.Name`, `.Release.Namespace` | Release info |
| `.Chart.Name`, `.Chart.AppVersion` | Chart metadata |

Useful functions: `include`, `toYaml`, `nindent`, `quote`, `default`, `required`, `sha256sum`.

## 4. Commands

| Command | Use |
|---------|-----|
| `helm create name` | Scaffold a chart |
| `helm lint ./chart` | Check a chart for problems |
| `helm template rel ./chart -f values.yaml` | Render the YAML locally. Nothing is installed |
| `helm install rel ./chart -n ns --create-namespace` | Install |
| `helm upgrade --install rel ./chart -f values-prod.yaml` | Install or upgrade (what CI runs) |
| `helm list -A` | Releases |
| `helm history rel` | Revisions |
| `helm rollback rel 1` | Go back to a revision |
| `helm uninstall rel` | Remove the release |
| `helm get values rel`, `helm get manifest rel` | See what was applied |
| `helm repo add`, `helm repo update`, `helm search repo` | Use repositories |

Add `--dry-run --debug` to see the result of an install without applying it. Use `--atomic --wait` in pipelines, so a failed upgrade rolls back by itself.

## 5. Values per environment

```bash
helm upgrade --install web ./journey-web -n dev  -f values-dev.yaml
helm upgrade --install web ./journey-web -n prod -f values-prod.yaml --set image.tag=1.4.2
```

Later files and `--set` override earlier ones. Keep environment files in Git, and keep secrets out of values files.

## 6. Why teams use Helm

- One chart, many environments and clusters
- Versioned releases with history and rollback
- A large catalog of ready charts (ingress controllers, metrics-server, the AWS Load Balancer Controller, Prometheus)
- Argo CD and Flux can deploy charts directly from Git (Week 11)

Alternatives: **Kustomize** (patch plain YAML with overlays, built into kubectl) and plain manifests. Many teams use Helm for third-party software and either Helm or Kustomize for their own apps.

## Real projects

- The AWS Load Balancer Controller and metrics-server on EKS are installed with Helm
- CI runs `helm lint`, `helm template`, and `helm upgrade --install --atomic`
- A config checksum annotation restarts Pods when a ConfigMap changes
- The Week 11 pipeline updates `image.tag` in a values file, and Argo CD syncs it

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Indentation errors in templates | Use `nindent` and run `helm template` |
| Putting secrets in `values.yaml` | Use external secrets or encrypted values |
| `image.tag: latest` | Pin a tag. Set it from CI |
| Forgetting `--namespace` | Releases are namespaced |
| Not linting or rendering before install | Run `helm lint` and `helm template` in CI |
| Editing live objects instead of values | The next upgrade overwrites the change |
| Huge `values.yaml` with no comments | Document each value |

## Recap

- A chart is templates plus defaults. A release is one installed instance.
- Values change per environment. `helm upgrade --install` is the standard command.
- `helm template` and `helm lint` check your work before it reaches a cluster.
- `helm rollback` returns to an earlier revision.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
