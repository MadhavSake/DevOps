# Interview questions: Class 28 (Helm basics)

## 🟢 Basic

<details>
<summary>1. What is Helm?</summary>

The package manager for Kubernetes. It packages manifests as charts with templates and values, installs them as releases, and supports upgrades and rollbacks.
</details>

<details>
<summary>2. What are a chart, a release, and values?</summary>

A chart is a package of templates and defaults. A release is one installed instance in a cluster with a revision history. Values are the settings you override per environment.
</details>

<details>
<summary>3. How do you use different settings for dev and prod?</summary>

Keep one chart and separate values files (`-f values-dev.yaml`, `-f values-prod.yaml`), plus `--set` for single values such as the image tag. Later values override earlier ones.
</details>

<details>
<summary>4. How do you roll back a Helm release?</summary>

`helm history <release>` to find a good revision, then `helm rollback <release> <revision>`. In pipelines, `--atomic` rolls back automatically when an upgrade fails.
</details>

## 🟡 Practical

<details>
<summary>5. What do `helm lint` and `helm template` do?</summary>

`lint` checks a chart for errors and bad practice. `template` renders the YAML locally, so you can review, validate, and scan it before a cluster sees it.
</details>

<details>
<summary>6. How can a ConfigMap change restart the Pods automatically?</summary>

Add a Pod annotation with the hash of the ConfigMap template (`checksum/config: {{ include ... | sha256sum }}`). When the config changes, the hash changes, the Pod template changes, and a rollout starts.
</details>

<details>
<summary>7. Helm or Kustomize?</summary>

Helm templates and packages software with versions and a large public catalog, and is the norm for third-party tools. Kustomize patches plain YAML with overlays and has no templating, which keeps files simple. Many teams use Helm for packages and either for their own apps. Both work with Argo CD.
</details>

## 🔴 Scenario

<details>
<summary>8. `helm upgrade` fails with "field is immutable". What happened?</summary>

The change touched a field Kubernetes cannot update in place, such as a Deployment selector. Keep selector labels stable, avoid renaming, and if you must change them, uninstall and reinstall (or create a new release and switch traffic).

**Interviewer looks for:** knowing which fields are immutable.
</details>

<details>
<summary>9. How would you use Helm in a CI/CD pipeline?</summary>

Lint and render the chart, validate and scan the output, build and push the image with a unique tag, then run `helm upgrade --install --atomic --wait --timeout` with the new image tag and the environment's values. Or commit the new tag to a GitOps repo and let Argo CD apply it.

**Interviewer looks for:** validation steps and atomic upgrades.
</details>

<details>
<summary>10. A teammate changed a Deployment with `kubectl edit` in a Helm-managed release. What is the risk?</summary>

The next `helm upgrade` overwrites the manual change (or conflicts), and the cluster no longer matches Git. Change values or templates in Git and upgrade. Use policy or RBAC to limit manual edits.

**Interviewer looks for:** a single source of truth.
</details>
