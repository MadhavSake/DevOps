# Practice: Class 20

## 🟢 Easy

1. Scan `alpine:3.20` and `python:3.12` with Trivy. Which has more findings, and why?
2. List the five severity levels Trivy uses.
3. What does `--ignore-unfixed` do, and why is it useful for a pipeline gate?
4. Write the command that scans `nginx:1.27` and fails (exit code 1) on HIGH or CRITICAL findings.

## 🟡 Medium

5. Scan an old image such as `python:3.8` and a current one. Compare the number of CRITICAL findings. What does this tell you about base image age?
6. Write a JSON report with `--format json -o report.json` and count CRITICAL findings with `jq` (or Python).
7. Run `trivy fs` on `06-docker/sample-app` to scan the dependency file. Update one pinned dependency to an older version and see a new finding appear.
8. Use `trivy config` on a Dockerfile that has `USER root` and no `HEALTHCHECK`. List the misconfigurations and fix them.
9. Create a `.trivyignore` entry with a reason and an expiry comment. Explain why an ignore without a reason is dangerous.

## 🔴 Hard

10. Break-and-fix: a scan reports a CRITICAL finding in `libssl` with a fixed version, in your base image layer. Show two ways to fix it (new base tag, `apt-get upgrade` in the Dockerfile) and the trade-off of each.
11. Scenario: a CRITICAL CVE is announced for a library that is in 40 of your images. Describe how you find which images are affected and how you roll out the fix. (Hint: SBOM, registry scan, central base image.)
12. Add a script `ci-scan.sh` that builds an image, scans it, and pushes it only if the scan passes. Test the failing path with an old base image.
13. Write a five-line policy for your team: when to block a release, when to accept risk, who approves exceptions, and how often to rescan.

## Self-check

- I read severity, installed version, fixed version, and layer for a finding.
- I gate pipelines on serious, fixable findings.
- Every exception has a reason, an owner, and an expiry.

Solutions: [solutions/README.md](solutions/README.md)
