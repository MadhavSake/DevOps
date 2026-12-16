# Class 20: Week 4 Project (Containerize an App) and Trivy

**Time:** 60 min (10 Trivy, 40 project, 10 interview)
**Prerequisites:** Classes 16 to 19

Today you add image security scanning with Trivy and finish Project #1: a containerized app with a clean Dockerfile, a Compose stack, a scan, and a registry push, all delivered through a pull request in your `devops-journey` repo.

## 1. Why scan images

Images contain OS packages and libraries. Any of them can have a known vulnerability (a **CVE**). Scanning finds them before an attacker does, and before you deploy.

- **Trivy** is a free, open-source scanner from Aqua Security.
- It scans container images, filesystems, Git repos, Kubernetes manifests, Terraform, and Dockerfiles.
- Output lists the package, the CVE ID, the severity (UNKNOWN, LOW, MEDIUM, HIGH, CRITICAL), the installed version, and the fixed version.

## 2. Running Trivy

No install needed. Use the official image:

```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  -v "$HOME/.cache/trivy:/root/.cache" \
  aquasec/trivy:latest image devops-sample:1.0
```

Or install it on Ubuntu (see the [Trivy install docs](https://trivy.dev/latest/getting-started/installation/)) and run `trivy image devops-sample:1.0`.

Useful options:

| Option | Use |
|--------|-----|
| `--severity HIGH,CRITICAL` | Show only serious findings |
| `--ignore-unfixed` | Hide findings that have no fix yet |
| `--exit-code 1` | Return 1 if findings match. This fails a CI step |
| `--format json -o out.json` | Machine-readable report |
| `trivy config .` | Scan Dockerfile, Kubernetes, and Terraform files for misconfigurations |
| `trivy fs .` | Scan a project folder and its dependency files |

## 3. Reading and acting on a result

1. Find the **severity** and whether a **fixed version** exists.
2. Is it in the **OS layer** (base image) or in an **app dependency**?
3. Fix by updating the base image tag or the dependency, rebuild, and scan again.
4. If there is no fix, decide: is the vulnerable code reachable? Document an exception with an expiry date (`.trivyignore`), do not hide it silently.
5. Re-scan regularly. New CVEs appear for old images every day.

Not every finding is equally urgent. Look at severity, exposure (internet-facing?), and whether the vulnerable code is used.

## 4. Scanning in a pipeline

```
build image -> trivy image --exit-code 1 --severity CRITICAL -> push only if it passes
```

This is the "shift left" idea: catch problems in CI, not in production. In Week 11 you add this step to GitHub Actions. ECR `scanOnPush` (Class 19) adds a second check at the registry.

## 5. Project #1: containerize an app

Deliver this in your `devops-journey` repo with pull requests:

| # | Deliverable |
|---|-------------|
| 1 | The sample app and a good `Dockerfile`: multi-stage, slim, pinned versions, non-root, health check |
| 2 | `.dockerignore` that keeps secrets and junk out |
| 3 | `compose.yaml` with the app and Redis, with health checks and a volume |
| 4 | A Trivy scan of the image, a short report, and one fix that lowers the findings |
| 5 | The image in a registry (local registry or ECR) with version and SHA tags |
| 6 | A README section: how to build, run, scan, and what you measured (image size, build time with and without cache, finding counts) |
| 7 | A pull request for each part, squash merged |

Steps and a helper script are in the [POC](poc/README.md).

## 6. What good looks like

- The final image is small, runs as non-root, and passes a scan with no CRITICAL findings that have fixes.
- One command (`docker compose up -d --build`) starts the stack.
- No secrets are in the image or the repo.
- Measurements, not guesses, are in the README.

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Scanning once and never again | Scan in every pipeline run and on a schedule |
| Failing on every LOW finding | Gate on CRITICAL (and HIGH with a fix), report the rest |
| Hiding findings with a blanket ignore | Add specific CVE ignores with a reason and an expiry |
| Treating a clean scan as proof of security | It only finds known CVEs. Use least privilege, non-root, and updates too |
| `FROM python:latest` | Pin the version so scans are reproducible |

## Recap

- Trivy finds known vulnerabilities and misconfigurations in images and files.
- Fix by updating base images and dependencies, then scan again.
- Gate pipelines on serious, fixable findings.
- Project #1 ties Weeks 1 to 4 together in your portfolio.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
