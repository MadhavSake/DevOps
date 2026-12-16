# Practice: Class 28

## 🟢 Easy

1. Explain chart, release, and values.
2. What is the difference between `helm install` and `helm upgrade --install`? Which one belongs in a pipeline?
3. What does `helm template` do and why is it useful in CI?
4. List the files of the `journey-web` chart and what each one is for.

## 🟡 Medium

5. Add a value `service.nodePort` that is used only when `service.type` is `NodePort`. Test it with `helm template`.
6. Add an `env` list to `values.yaml` for extra environment variables, and render it in the Deployment with `toYaml`.
7. Add `podAnnotations` and `podLabels` values and render them correctly (check indentation with `helm template`).
8. Use `required` so that `helm template` fails with a clear message when `image.tag` is empty.
9. Package the chart (`helm package ./journey-web`), look inside the `.tgz`, and install from the archive.
10. Install the chart twice with different release names in the same namespace. Explain why the object names do not collide.

## 🔴 Hard

11. Break-and-fix: `helm install` fails with `YAML parse error`. Create a wrong `nindent` value on purpose, then find the line with `helm template --debug`.
12. Break-and-fix: `helm upgrade` fails with `cannot patch ... field is immutable`. Reproduce it by changing the selector labels and explain why selector labels must stay stable.
13. Add a pre-upgrade `Job` hook (annotation `helm.sh/hook: pre-upgrade`) that runs `echo migrating`. Observe it with `kubectl get jobs`.
14. Scenario: your pipeline runs `helm upgrade --install` and a release is stuck in `pending-upgrade`. Describe how you look at the state (`helm history`, `helm status`) and how you recover.

## Self-check

- I render and lint charts before installing.
- I keep environment differences in values files.
- I use `--atomic --wait` in pipelines.

Solutions: [solutions/README.md](solutions/README.md)
