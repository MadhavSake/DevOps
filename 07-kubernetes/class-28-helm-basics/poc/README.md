# POC 28: Package the app as a Helm chart

**Goal:** Install, upgrade, and roll back the sample app with Helm, using different values per environment.
**Time:** 30 min
**Track:** Local (kind). Cost: free.

The chart is in [journey-web](journey-web/). Read `Chart.yaml`, `values.yaml`, and the templates first.

## Part A: install Helm

Follow the [Helm install guide](https://helm.sh/docs/intro/install/). Then:

```bash
helm version
```

## Part B: check the chart before installing

```bash
cd 07-kubernetes/class-28-helm-basics/poc
helm lint ./journey-web
helm template web ./journey-web | head -n 60
helm template web ./journey-web -f journey-web/values-prod.yaml | grep -E "kind:|replicas|minReplicas|maxReplicas"
```

Expected: lint reports `0 chart(s) failed`. With the prod values you see a `HorizontalPodAutoscaler`, and the Deployment has no `replicas` field (the HPA owns it).

## Part C: install

```bash
kubectl config current-context
docker build -t devops-sample:1.0 ../../../06-docker/sample-app
kind load docker-image devops-sample:1.0 --name devops

helm install web ./journey-web -n helm-lab --create-namespace
helm list -n helm-lab
kubectl get all,cm -n helm-lab
```

Follow the commands printed in the `NOTES.txt` output to reach the app.

## Part D: environment values

The dev values enable an Ingress, so ingress-nginx from [Class 26](../../class-26-ingress-and-probes/poc/README.md) must be installed.

```bash
helm upgrade --install web ./journey-web -n helm-lab -f journey-web/values-dev.yaml
kubectl get ingress -n helm-lab
curl -s -H "Host: web.local" http://localhost:8081/
helm history web -n helm-lab
helm get values web -n helm-lab
```

Expected: one replica, an Ingress, and `"version":"dev"` in the response. `helm history` shows revision 2.

## Part E: config change triggers a rollout

```bash
helm upgrade web ./journey-web -n helm-lab -f journey-web/values-dev.yaml --set appVersion=dev-2
kubectl rollout status deploy/web-journey-web -n helm-lab
curl -s -H "Host: web.local" http://localhost:8081/
```

Expected: `"version":"dev-2"`. The Pod restarted by itself, because the `checksum/config` annotation changed.

## Part F: a bad upgrade and a rollback

```bash
helm upgrade web ./journey-web -n helm-lab -f journey-web/values-dev.yaml --set image.tag=does-not-exist --wait --timeout 45s || echo "upgrade failed"
kubectl get pods -n helm-lab
helm history web -n helm-lab
helm rollback web 3 -n helm-lab --wait
kubectl get pods -n helm-lab
```

Use the revision number from `helm history` that was healthy. Then try the safer way, which rolls back by itself:

```bash
helm upgrade web ./journey-web -n helm-lab -f journey-web/values-dev.yaml --set image.tag=does-not-exist --atomic --timeout 45s || echo "failed and rolled back"
helm history web -n helm-lab | tail -n 3
```

## Part G: create your own chart scaffold (optional)

```bash
helm create mychart
tree mychart | head -n 20
helm template x ./mychart | head -n 30
rm -r mychart
```

Compare the generated templates with `journey-web`.

## Verify

- `helm lint` passes, and `helm template` output looks right for dev and prod values.
- You saw revision numbers grow with each upgrade.
- A config change rolled the Pods, and a bad upgrade was rolled back.
- You can say what `--atomic` does.

## Cleanup

```bash
helm uninstall web -n helm-lab
kubectl delete namespace helm-lab
```
