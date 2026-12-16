# Interview questions: Class 20 (Trivy and containerizing an app)

## 🟢 Basic

<details>
<summary>1. What is Trivy and what does it scan?</summary>

An open-source security scanner. It scans container images, filesystems, Git repositories, Kubernetes manifests, Terraform, and Dockerfiles for known vulnerabilities (CVEs), misconfigurations, and exposed secrets.
</details>

<details>
<summary>2. What is a CVE?</summary>

A public identifier (such as CVE-2024-12345) for a known security vulnerability in software. Scanners match installed package versions against databases of CVEs.
</details>

<details>
<summary>3. Why scan images in CI instead of only in production?</summary>

It is cheaper and safer to catch a vulnerability before it ships. A failed scan blocks the release, so only reviewed images reach the registry and the cluster ("shift left").
</details>

<details>
<summary>4. What are the severity levels?</summary>

UNKNOWN, LOW, MEDIUM, HIGH, and CRITICAL (based on CVSS scores).
</details>

## 🟡 Practical

<details>
<summary>5. How do you make a pipeline fail on serious vulnerabilities?</summary>

Run Trivy with `--severity CRITICAL` (or HIGH,CRITICAL) and `--exit-code 1`, usually with `--ignore-unfixed`. A non-zero exit code fails the step.
</details>

<details>
<summary>6. How do you reduce the number of vulnerabilities in an image?</summary>

Use a slim or distroless base, update the base image tag regularly, use multi-stage builds so build tools are not shipped, remove unused packages, and update dependencies. Rescan after each change.
</details>

<details>
<summary>7. What would you do with a finding that has no fix?</summary>

Check whether the vulnerable code is reachable and exposed. If the risk is acceptable, record an exception with a reason, an owner, and an expiry date, and monitor for a fix. Consider mitigations such as network restrictions or removing the package.
</details>

## 🔴 Scenario

<details>
<summary>8. A critical vulnerability is found in the base image the night before a release. What do you do?</summary>

Block the release. Confirm the finding, its exposure, and the fixed version. Update the base image or package, rebuild, retest, and rescan. If there is no fix, assess exploitability, apply mitigations, and follow the documented risk-acceptance process with approval from the right owner. Communicate status to stakeholders.

**Interviewer looks for:** risk assessment, not blindly ignoring or blindly blocking.
</details>

<details>
<summary>9. How would you secure the container image supply chain end to end?</summary>

Use trusted, pinned base images. Build in CI from reviewed code. Scan images and dependencies, generate an SBOM, and sign images. Store them in a private registry with immutable tags and scanning on push. Restrict who can push, and have the cluster pull only from approved registries. Rescan running images regularly.

**Interviewer looks for:** a complete chain, not one tool.
</details>

<details>
<summary>10. Your scan is clean. Is the app secure?</summary>

No. A clean scan means no known CVEs were found in the scanned packages. It does not check logic bugs, weak authentication, exposed secrets in code, or runtime misconfiguration. Combine scanning with least privilege, non-root containers, network policies, code review, and monitoring.

**Interviewer looks for:** knowing the limits of scanners.
</details>
