# Interview questions: Class 02 (Lab setup)

## 🟢 Basic

<details>
<summary>1. What is WSL2?</summary>

Windows Subsystem for Linux version 2 runs a real Linux kernel in a lightweight virtual machine on Windows. It lets you use Linux tools and shells without dual boot.

**Interviewer looks for:** you understand it is a real Linux kernel, not an emulator.
</details>

<details>
<summary>2. Why not use the AWS root account for daily work?</summary>

Root has unrestricted access and cannot be limited by IAM policies. If its credentials leak, the whole account is at risk. Use root only for account-level tasks, protect it with MFA, and use limited identities for everything else.

**Interviewer looks for:** least privilege.
</details>

<details>
<summary>3. What does `aws sts get-caller-identity` do?</summary>

It returns the account ID, user or role ID, and ARN of the identity making the call. It is the quickest way to confirm which identity and account the CLI is using.

**Interviewer looks for:** you check identity before making changes.
</details>

<details>
<summary>4. Where does the AWS CLI look for credentials?</summary>

In order: command-line options, environment variables, then shared config and credentials files (`~/.aws/config` and `~/.aws/credentials`), including SSO and assumed roles, and finally container or instance credentials.

**Interviewer looks for:** awareness of the credential chain.
</details>

## 🟡 Practical

<details>
<summary>5. What is the difference between an IAM user, an IAM role, and IAM Identity Center?</summary>

An IAM user is a long-lived identity with its own credentials. An IAM role has no long-term credentials and is assumed temporarily by users, services, or other accounts. IAM Identity Center gives people single sign-on access to accounts with short-lived credentials. Roles and Identity Center are preferred over long-lived user keys.

**Interviewer looks for:** preference for temporary credentials.
</details>

<details>
<summary>6. Why set up an AWS budget alert?</summary>

Resources keep billing until deleted. A budget alert emails you when spend passes a threshold so a forgotten resource or runaway process is caught early.

**Interviewer looks for:** cost awareness as part of engineering.
</details>

<details>
<summary>7. Why keep project files inside the Linux home folder when using WSL2?</summary>

The native Linux filesystem is much faster than accessing Windows drives through `/mnt/c`, and Linux file permissions work correctly there.

**Interviewer looks for:** hands-on WSL experience.
</details>

## 🔴 Scenario

<details>
<summary>8. You accidentally pushed an AWS access key to a public GitHub repo. What do you do?</summary>

Treat the key as compromised. Disable or delete the key right away. Review CloudTrail and billing for suspicious activity. Remove the secret from the repo history if appropriate (deleting the latest commit is not enough). Replace long-lived keys with roles or short-lived credentials, and add secret scanning to prevent a repeat.

**Interviewer looks for:** revoke first, then investigate, remove, replace, prevent.
</details>

<details>
<summary>9. `docker ps` in WSL says "Cannot connect to the Docker daemon". How do you troubleshoot?</summary>

Check that Docker Desktop is running. Check that WSL integration is enabled for that distro in Docker Desktop settings. Check `wsl --list --verbose` to confirm the distro is on WSL2. Restart Docker Desktop or run `wsl --shutdown` and retry.

**Interviewer looks for:** a logical order, from simplest cause to least likely.
</details>

<details>
<summary>10. A teammate's CLI commands run against the wrong AWS account. How do you prevent that?</summary>

Use named profiles, check `aws sts get-caller-identity` before changes, show the account in the shell prompt, use separate roles per environment, and add guardrails such as least-privilege permissions and approval steps for production.

**Interviewer looks for:** practical safety habits.
</details>
