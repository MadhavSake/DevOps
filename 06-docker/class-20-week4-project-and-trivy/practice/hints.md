# Hints: Class 20

- **Task 1:** Larger images carry more packages and so more CVEs. alpine is tiny, `python:3.12` is Debian with many tools.
- **Task 3:** It hides findings that have no patched version. You cannot fix those, so failing the build on them only blocks the team.
- **Task 4:** `trivy image --severity HIGH,CRITICAL --exit-code 1 nginx:1.27` (or through the `aquasec/trivy` container).
- **Task 5:** Old images have many unpatched CVEs. Scanning shows why you update base images.
- **Task 6:** `jq '[.Results[].Vulnerabilities[]? | select(.Severity=="CRITICAL")] | length' report.json`.
- **Task 8:** Trivy config checks include "image runs as root" and "no healthcheck".
- **Task 10:** A new base tag is clean and reproducible. `apt-get upgrade` in the Dockerfile works but makes builds less reproducible and may add layers.
- **Task 11:** Registry scans and SBOMs (`trivy image --format cyclonedx`) tell you what is inside each image. A shared base image lets you fix once and rebuild everywhere.
- **Task 12:** `docker build ... && ./scan-image.sh image && docker push image`. Exit code 1 from the scan stops `&&`.
