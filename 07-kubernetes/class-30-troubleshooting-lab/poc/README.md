# POC 30: Fix seven broken workloads

**Goal:** Diagnose and fix seven typical Kubernetes failures with `get`, `describe`, `logs`, and `events`.
**Time:** 40 min
**Track:** Local (kind with ingress-nginx from Class 26). Cost: free.

Files: the broken manifests in [broken/](broken/) and the helper [triage.sh](triage.sh).

## Setup

```bash
kubectl config current-context              # kind-devops
kubectl apply -f broken/00-namespace.yaml
kubectl apply -f broken/
sleep 45
chmod +x triage.sh
./triage.sh lab
```

Seven Deployments start in the namespace `lab`. Most are broken. For each one:

1. Write what you **see** (status, ready, restarts).
2. Write the **evidence** (the event or log line, copied exactly).
3. Write the **cause** in one sentence.
4. Fix it **in the YAML file** and apply again.
5. **Verify** and write how you could have prevented it.

Do not look at the solutions before you try.

## The record (copy it into `lab-notes.md`)

| # | Deployment | What I see | Evidence | Cause | Fix | Prevention |
|---|------------|------------|----------|-------|-----|------------|
| 1 | lab-pending | | | | | |
| 2 | lab-imagepull | | | | | |
| 3 | lab-crashloop | | | | | |
| 4 | lab-oom | | | | | |
| 5 | lab-web (503) | | | | | |
| 6 | lab-ready | | | | | |
| 7 | lab-config | | | | | |

## Commands you will use

```bash
kubectl get pods -n lab
kubectl describe pod <name> -n lab | tail -n 20
kubectl logs <name> -n lab
kubectl logs <name> -n lab --previous
kubectl get events -n lab --sort-by=.lastTimestamp | tail -n 20
kubectl get svc,endpoints,ingress -n lab
kubectl rollout status deploy/<name> -n lab --timeout=60s
```

## Hints for the networking case (5)

Add `127.0.0.1 lab.local` to your hosts file, or use the header:

```bash
curl -s -o /dev/null -w "%{http_code}\n" -H "Host: lab.local" http://localhost:8081/
kubectl get endpoints lab-web -n lab
kubectl describe svc lab-web -n lab
kubectl get pods -n lab --show-labels | grep lab-web
```

After the fix the status code should be `200`.

## Extra challenge: write your own break

Create an eighth broken manifest for a failure you have not seen yet (for example a wrong `targetPort`, a missing PVC, a taint, or a wrong `command`), apply it, and ask a classmate or yourself next day to fix it from the evidence only.

## Verify

- `./triage.sh lab` prints nothing under "not Running or not Ready" and no Services without endpoints.
- The Ingress returns `200`.
- Your table is complete, with the exact event or log line for each case.

## Cleanup

```bash
kubectl delete namespace lab
```
