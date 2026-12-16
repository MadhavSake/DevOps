# Solutions: Class 20

**1.** `python:3.12` normally has many more findings than `alpine:3.20`, because it is a full Debian image with many packages, while alpine has very few. Fewer packages means a smaller attack surface.

**2.** UNKNOWN, LOW, MEDIUM, HIGH, CRITICAL.

**3.** It skips vulnerabilities that have no patched version yet. A pipeline gate should block on things the team can fix, not on issues nobody can solve today.

**4.**
```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest \
  image --severity HIGH,CRITICAL --exit-code 1 nginx:1.27
```

**5.** `python:3.8` (old) usually shows many more CRITICAL and HIGH findings than a current image, because it is no longer updated. Keep base images current.

**6.**
```bash
trivy image --format json -o report.json devops-sample:1.0
jq '[.Results[].Vulnerabilities[]? | select(.Severity=="CRITICAL")] | length' report.json
```

**7.** `trivy fs 06-docker/sample-app`. Pin an old Flask or gunicorn version and rerun to see a dependency finding.

**8.** For a Dockerfile with `USER root` and no `HEALTHCHECK`, `trivy config` reports "image should not run as root" and "no HEALTHCHECK". Fix: add a non-root `USER` and a `HEALTHCHECK` instruction.

**9.** Example: `CVE-2099-0001  # no fix, code path unused. Owner: madhav. Review by 2027-03-01`. An ignore without a reason hides a real risk, and nobody remembers why later.

**10.** Option 1: move to a newer base tag that includes the patched `libssl` (clean, reproducible, may change other packages). Option 2: add `RUN apt-get update && apt-get upgrade -y libssl3 && rm -rf /var/lib/apt/lists/*` (quick, but builds depend on the package repo at build time and are less reproducible). Rebuild and scan again to prove the fix.

**11.** Find affected images from the registry scan results or from SBOMs (`trivy image --format cyclonedx`) across all images. Fix the library in the shared base image or dependency file, rebuild all affected images in CI, scan, and roll out in order of exposure (internet-facing first). Track progress in a ticket and report the status.

**12.**
```bash
#!/usr/bin/env bash
set -euo pipefail
image="${1:?usage: $0 <image:tag>}"
docker build -t "$image" 06-docker/sample-app
SEVERITY=CRITICAL ./scan-image.sh "$image"
docker push "$image"
```
If the scan finds CRITICAL issues it exits 1, `set -e` stops the script, and the push never runs. Test it by changing the Dockerfile to `FROM python:3.8`.

**13.** Example policy: (1) Block a release on any CRITICAL finding that has a fix. (2) HIGH findings with a fix must be fixed within 14 days. (3) Exceptions need a written reason, an owner, and an expiry, approved by the tech lead. (4) Rescan all running images weekly and on every build. (5) Update base images at least monthly.
