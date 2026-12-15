# POC 02: Working lab (WSL2, Docker, AWS CLI, budget alert)

**Goal:** A Linux terminal on Windows, Docker running a container, the AWS CLI authenticated, and a budget alert.
**Time:** 35 min (installs may take longer on slow connections)
**Track:** Parts A to C are local and free. Part D uses your AWS account. A small budget costs nothing.

## Prerequisites

- Admin access on Windows
- Virtualization enabled (check in Task Manager, Performance, CPU: "Virtualization: Enabled")

## Part A: WSL2 and Ubuntu

Open **PowerShell as Administrator**:

```powershell
wsl --install -d Ubuntu
```

Restart if asked. Open "Ubuntu" from the Start menu and create a Linux username and password.

Verify (back in PowerShell):

```powershell
wsl --list --verbose
```

Expected: `Ubuntu` with `VERSION 2` and `STATE Running` or `Stopped`.

Inside Ubuntu, update packages and install Git:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y git curl unzip
git --version
```

Set your Git identity (use your own name and email):

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Part B: VS Code with WSL

1. Install [VS Code](https://code.visualstudio.com/) on Windows.
2. Install the **WSL** extension (ms-vscode-remote.remote-wsl).
3. In Ubuntu:

   ```bash
   mkdir -p ~/devops && cd ~/devops
   code .
   ```

Expected: VS Code opens with "WSL: Ubuntu" in the bottom-left corner.

## Part C: Docker Desktop

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and keep "Use WSL 2 based engine" enabled.
2. Docker Desktop, Settings, Resources, WSL integration: enable **Ubuntu**.
3. In Ubuntu:

   ```bash
   docker --version
   docker run --rm hello-world
   ```

Expected: a message that starts with "Hello from Docker!".

## Part D: AWS CLI and budget alert (AWS track)

Install the AWS CLI v2 inside Ubuntu:

```bash
cd /tmp
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o awscliv2.zip
unzip -q awscliv2.zip
sudo ./aws/install
aws --version
```

Log in with limited credentials. Pick the option your account supports:

| Option | Command | Notes |
|--------|---------|-------|
| Browser login (short-lived) | `aws login` | Check `aws login --help` first. Needs a recent AWS CLI v2. |
| IAM Identity Center (SSO) | `aws configure sso` | Best for organizations |
| IAM user keys | `aws configure` | Use only if the other options are unavailable. Enable MFA and never commit the keys. |

Verify who you are:

```bash
aws sts get-caller-identity
```

Expected: JSON with `Account` and `Arn`. The ARN should **not** end in `:root`.

Create a budget alert in the console:

1. AWS Console, Billing and Cost Management, **Budgets**, Create budget.
2. Choose "Use a template", then "Monthly cost budget".
3. Set the amount (for example 5 USD), add your email, and create it.

## Verify checklist

- [ ] `wsl --list --verbose` shows Ubuntu on version 2
- [ ] `git --version` works in Ubuntu
- [ ] `docker run --rm hello-world` works in Ubuntu
- [ ] `aws sts get-caller-identity` returns a non-root ARN
- [ ] A budget alert exists in AWS

## Troubleshooting

| Symptom | Likely cause and fix |
|---------|----------------------|
| `wsl --install` says virtualization is disabled | Enable virtualization in BIOS |
| `Cannot connect to the Docker daemon` in Ubuntu | Docker Desktop is not running, or WSL integration is off for Ubuntu |
| `aws: command not found` | Open a new terminal, or check that `/usr/local/bin` is in `PATH` |
| `aws sts get-caller-identity` shows `ExpiredToken` | Log in again |

## Cleanup

Nothing needs deletion. If you created an IAM user with keys only for testing, delete the keys when you are done.
