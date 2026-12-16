# DevOps Journey

My hands-on DevOps practice, built week by week. Every change goes through a pull request.

## Goal

Become job-ready for a DevOps, Platform, or SRE role by building and documenting real projects.

## What I built

| Week | Project | Folder |
|------|---------|--------|
| 1 | Linux server audit | (add link) |
| 2 | Server health check script with cron | `scripts/health-check.sh` |
| 3 | Website checker: DNS, TCP, TLS, HTTP | `scripts/check-site.sh` |

## How to run

```bash
bash scripts/health-check.sh
bash scripts/check-site.sh https://example.com
```

Both scripts return exit code 0 when healthy and 1 when a check fails.

## Rules for this repository

- No direct pushes to `main`. Use a branch and a pull request.
- Squash merge. Delete branches after merge.
- No secrets in the repository.
- Scripts must pass ShellCheck.

## What I learned

(Add three lines after each week.)
