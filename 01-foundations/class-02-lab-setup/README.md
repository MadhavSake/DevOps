# Class 02: Lab Setup (WSL2, Docker, AWS CLI)

**Time:** 60 min (15 explanation, 35 POC, 10 interview + recap)
**Prerequisites:** Windows 10 (22H2) or Windows 11, admin rights, 16 GB RAM recommended (8 GB minimum), virtualization enabled in BIOS, an AWS account

By the end of this class you have a working Linux environment on Windows, Docker running, the AWS CLI logged in, and a budget alert protecting your account.

## 1. What each tool is for

| Tool | Why you need it |
|------|-----------------|
| **WSL2** (Windows Subsystem for Linux) | Runs a real Linux (Ubuntu) inside Windows. Almost all DevOps tools expect Linux. |
| **Docker Desktop** | Runs containers on your machine. Uses WSL2 as its engine. |
| **VS Code** | Editor. The WSL extension lets you edit files inside Linux. |
| **Git** | Version control. You will install it inside WSL. |
| **AWS CLI v2** | Talk to your AWS account from the terminal. |

Later weeks add `kubectl`, `kind`, `helm`, and `terraform`. You will install them when needed.

## 2. How the pieces fit

```
Windows
 |- VS Code (with WSL extension)
 |- Docker Desktop  --->  WSL2 backend
 |- WSL2: Ubuntu  (you work here: bash, git, aws, kubectl, terraform)
 |- AWS CLI (Windows or inside Ubuntu) ---> your AWS account
```

Tip: do your daily work inside the Ubuntu terminal, and keep project files in the Linux home folder (`~/`), not under `/mnt/c`. File access is much faster there.

## 3. AWS account safety (do this before any AWS lab)

1. **Do not use the root user for labs.** Root has unlimited power. Protect it with MFA and use it only for account-level tasks.
2. **Use a normal identity.** Best option: IAM Identity Center (SSO) or the browser-based `aws login`, which gives short-lived credentials. If you use an IAM user, enable MFA and avoid long-lived keys where you can.
3. **Never put access keys in code, screenshots, or Git.** The repo `.gitignore` blocks common files, but it cannot protect you if you paste a key into a README.
4. **Set a budget alert.** AWS bills do not stop on their own.
5. **Clean up after each lab.** Resources keep billing until you delete them.

## 4. Free local alternative

You can do most labs without AWS cost:

| AWS thing | Local replacement |
|-----------|-------------------|
| EC2, EKS | Docker containers, `kind` (Kubernetes in Docker) |
| S3, many other services | LocalStack (local AWS emulator) |
| ECR | Local registry or Docker Hub |

Class 02 sets up the base. Later classes explain each local option.

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Virtualization is off in BIOS | Enable Intel VT-x / AMD-V (SVM) in BIOS |
| Docker Desktop installed but WSL integration off | Docker Desktop, Settings, Resources, WSL integration, enable Ubuntu |
| Project files kept on `C:\` and used from WSL | Keep them under `~/` in Ubuntu for speed |
| AWS keys pasted into a file in Git | Rotate the key immediately and use a credentials method that does not live in the repo |
| Using the root account | Create an identity with limited permissions |

## Recap

- WSL2 gives Linux, Docker Desktop gives containers, AWS CLI gives cloud access.
- Use limited AWS identities, a budget alert, and cleanup after each lab.
- Every cloud lab has a free local option.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
