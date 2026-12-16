# Class 14: GitHub Flow and Pull Requests

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 13](../class-13-git-basics-branching/README.md), a GitHub account

GitHub hosts the repository and adds the team workflow around it: pull requests, reviews, and checks. CI/CD in Week 11 starts from this workflow.

## 1. Remotes

A **remote** is a copy of the repo on a server. The default name is `origin`.

| Command | Use |
|---------|-----|
| `git clone <url>` | Copy a repo and set `origin` |
| `git remote -v` | Show remotes |
| `git push -u origin branch` | Upload a branch and track it |
| `git fetch` | Download new commits without changing your files |
| `git pull` | `fetch` and merge into the current branch |
| `git push` | Upload local commits on the tracked branch |

## 2. Authentication

| Method | How | Notes |
|--------|-----|-------|
| GitHub CLI | `gh auth login` | Easiest. Browser login, stores a token securely |
| HTTPS + credential manager | `git clone https://...` | Git for Windows and WSL helper store the token |
| SSH key | `ssh-keygen -t ed25519`, add the public key in GitHub settings | No password prompts. Use a passphrase |
| Personal access token | Fine-grained token with the least scope | Never paste a token into code, chat, or commit messages |

## 3. GitHub flow

```
main (always deployable)
  \
   feature branch --commits--> push --> Pull Request --> review + checks --> merge --> delete branch
```

1. Branch from `main` with a clear name: `feature/health-check`, `fix/disk-limit`.
2. Commit small changes.
3. Push the branch and open a **pull request** (PR).
4. Teammates review. Automated checks (CI) run.
5. Fix feedback by pushing more commits.
6. Merge into `main`, then delete the branch.
7. `main` is deployed (CD, later weeks).

## 4. A good pull request

- **Small:** one purpose, ideally under a few hundred changed lines.
- **Title:** says what changes (`Add disk check to health script`).
- **Description:** why, what, how it was tested, and anything risky. Link the issue: `Fixes #12`.
- **Checks green** before merge.
- **Review:** comment on the code, not the person. Ask questions. Approve when you would be happy to deploy it.

A PR template (`.github/pull_request_template.md`) gives everyone the same checklist.

## 5. Merge methods

| Method | Result | When to use |
|--------|--------|-------------|
| Merge commit | Keeps all commits plus a merge commit | When the full history matters |
| Squash and merge | One commit on `main` for the whole PR | Most teams. Clean history |
| Rebase and merge | Commits replayed on `main`, no merge commit | Linear history, small PRs |

## 6. Protecting `main`

In repository **Settings**, use **Rulesets** (or branch protection) to:

- Require a pull request before merging
- Require approvals and status checks
- Block force pushes and deletion
- Require conversations to be resolved

On the GitHub Free plan these rules are enforced on **public** repositories. Private repositories need a paid plan.

## 7. Other things to know

- **Fork workflow:** for open source, you fork a repo, push to your fork, and open a PR to the original.
- **CODEOWNERS:** a file that requests reviews from the right people automatically.
- **Issues and Projects:** track work. `Fixes #12` in a PR closes the issue on merge.
- **Secret scanning and push protection:** GitHub can block pushes that contain known secret formats.
- **Draft PRs:** share work early without asking for a final review.

## Real projects

- Infrastructure changes (Terraform) are reviewed as PRs, with `terraform plan` shown in the PR
- GitHub Actions run on every PR (Week 11)
- GitOps: merging a PR is what changes production
- Audit trail: who changed what, who approved it, and why

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Pushing straight to `main` | Use a branch and a PR. Protect `main` |
| Huge PRs nobody can review | Split by purpose |
| Merging with failing checks | Require checks |
| Force-pushing a shared branch | Avoid it. If you must, use `--force-with-lease` and tell the team |
| Leaving old branches | Delete after merge |
| Committing a token | Revoke it first, then clean up |

## Recap

- Clone, branch, commit, push, PR, review, merge, delete.
- Keep PRs small and describe why.
- Protect `main` so changes go through review and checks.
- Authenticate with `gh` or SSH, and never share tokens.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
