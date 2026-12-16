# Class 15: Week 3 Mini Project (A Protected Portfolio Repo)

**Time:** 60 min (10 revision, 40 project, 10 interview)
**Prerequisites:** Classes 11 to 14

You will create the public repository that holds your own DevOps work. It follows the same rules real teams use: a README, ignored secrets, a PR template, code owners, a protected `main`, and an automatic check. You will keep adding to it for the rest of the course, and it is what you show in interviews.

## 1. Week 3 revision

| Class | You should be able to |
|-------|-----------------------|
| 11 | Read IPs, CIDR, ports; tell `refused` from `timeout`; use `ss`, `nc` |
| 12 | Debug DNS, HTTP, and TLS with `dig`, `curl`, `openssl` |
| 13 | Commit, branch, merge, resolve conflicts, undo safely |
| 14 | Run the GitHub flow: PR, review, squash merge |

Quick check (answer out loud):

1. What does `Connection refused` tell you that a timeout does not?
2. How many addresses are in a `/24`?
3. Which status code means the backend did not answer in time?
4. What is the first thing you do when a key reaches GitHub?

## 2. The project

Create a public repository named `devops-journey` that contains:

| # | Item |
|---|------|
| 1 | `README.md` with your goal, a table of what you built, and how to run each item |
| 2 | `.gitignore` for secrets, keys, state files, and editor files |
| 3 | `scripts/` with `health-check.sh` (Week 2) and `check-site.sh` (below) |
| 4 | `.github/pull_request_template.md` |
| 5 | `.github/CODEOWNERS` |
| 6 | `.github/workflows/shellcheck.yml`, a first look at GitHub Actions |
| 7 | A ruleset that protects `main`: PR required, status check required, no force pushes |
| 8 | At least three merged pull requests, each from a branch, with squash merge |

`check-site.sh <url>` is new: it combines this week's networking skills. It resolves the name, tests the TCP port, checks the TLS certificate expiry, and prints the HTTP status. Exit code 0 means all good.

The steps, files, and a sample script are in the [POC](poc/README.md).

## 3. What interviewers look at in a repo

- A clear README that explains what each part does and how to run it
- Small commits with meaningful messages
- Pull requests with descriptions, not a single "initial commit"
- No secrets in the history
- Scripts that pass ShellCheck and return exit codes

## Recap

- Networking tools tell you which layer is broken. Git and PRs give your work a record.
- A protected `main` plus automatic checks is how teams keep quality up.
- From now on, every project goes into this repo through pull requests.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
