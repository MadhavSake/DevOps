# POC 20: Scan, fix, and deliver Project #1

**Goal:** Scan the bad and good images with Trivy, fix a finding, gate on a threshold, and deliver the project through pull requests.
**Time:** 40 min
**Track:** Local (Docker Desktop, internet access for the vulnerability database). Cost: free. The optional ECR step costs cents.

Files: [scan-image.sh](scan-image.sh) and [trivyignore-example](trivyignore-example).

## Part A: scan two images

Make sure both images exist (from Class 17):

```bash
cd 06-docker/sample-app
docker build -f Dockerfile.bad -t devops-sample:bad .
docker build -t devops-sample:1.0 .
```

Scan them (the first run downloads the vulnerability database, which takes a minute):

```bash
cd ../class-20-week4-project-and-trivy/poc
chmod +x scan-image.sh
SEVERITY=HIGH,CRITICAL ./scan-image.sh devops-sample:bad  || echo "exit code $?"
SEVERITY=HIGH,CRITICAL ./scan-image.sh devops-sample:1.0  || echo "exit code $?"
```

Record in `scan-report.md`:

| Image | Size | CRITICAL | HIGH | Notes |
|-------|------|----------|------|-------|
| bad | | | | |
| 1.0 | | | | |

Expected: the `bad` image has far more findings than `1.0`, because it uses a large base image with many packages. The exact numbers change daily.

## Part B: read one finding

Pick one HIGH finding and write down: package, installed version, fixed version, and whether it is in the OS layer or in Python dependencies.

```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v "$HOME/.cache/trivy:/root/.cache" \
  aquasec/trivy:latest image --severity HIGH,CRITICAL --format table devops-sample:1.0 | head -n 40
```

## Part C: fix and re-scan

1. If a Python dependency has a fix, update its pinned version in `06-docker/sample-app/requirements.txt`.
2. If the base image has findings, rebuild with a refreshed base: `docker build --pull --no-cache -t devops-sample:1.1 .`
3. Scan again and compare:

   ```bash
   SEVERITY=HIGH,CRITICAL ./scan-image.sh devops-sample:1.1 || echo "exit code $?"
   ```

4. Update `scan-report.md` with the new numbers and what you changed.

## Part D: gate on a threshold

The script returns exit code 1 when it finds issues at the chosen severity (`--exit-code 1`, with `--ignore-unfixed`).

```bash
SEVERITY=CRITICAL ./scan-image.sh devops-sample:1.1; echo "exit code: $?"
```

This is the check you will put in GitHub Actions in Week 11.

Scan the Dockerfile and Compose file for misconfigurations:

```bash
docker run --rm -v "$PWD/../../sample-app":/work aquasec/trivy:latest config /work
```

Read each finding. Typical ones are "no HEALTHCHECK" or "running as root". The good Dockerfile should have few or none, and the bad one should show several.

## Part E: an exception, done properly

If a finding has no fix and does not affect you, add it to `.trivyignore` with a reason and an expiry date. See [trivyignore-example](trivyignore-example). Do not add an ignore without a comment.

## Part F: deliver Project #1 through pull requests

In your `devops-journey` repo (from Class 15), one branch and one PR for each:

1. `feat/sample-app`: copy `06-docker/sample-app` as `docker/sample-app/` with the good `Dockerfile` and `.dockerignore`.
2. `feat/compose`: add `docker/compose.yaml` (with Redis, a health check, and a volume).
3. `feat/trivy-report`: add `docker/scan-report.md` and `docker/scan-image.sh`.
4. `docs/docker-readme`: add a README section with how to build, run, and scan, plus your measurements.

```bash
git switch -c feat/sample-app
mkdir -p docker && cp -r /path/to/06-docker/sample-app docker/sample-app
git add . && git commit -m "feat: add containerized sample app" && git push -u origin feat/sample-app
gh pr create --fill
```

Repeat for the other three. Merge each with squash merge. If you added a registry push, include the exact commands.

## Part G (optional, AWS): scan in ECR

Create the ECR repository from Class 19 with `scanOnPush=true`, push `1.1`, and compare ECR's severity counts with Trivy's. They use different databases, so numbers can differ slightly. Delete the repository afterward.

## Verify

- `scan-report.md` has numbers for `bad`, `1.0`, and the fixed image, and they went down.
- `scan-image.sh` returns 1 when findings match and 0 when clean.
- Four merged PRs, a green history, and no secrets in the repo (`git grep -iE "password|secret|AKIA" || echo clean`).
- `docker compose up -d --build` starts the stack from a fresh clone.

## Cleanup

```bash
docker compose down -v 2>/dev/null
docker rmi devops-sample:bad devops-sample:1.1 2>/dev/null
```
