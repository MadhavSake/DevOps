# POC 15: Build and protect `devops-journey`

**Goal:** Create a portfolio repository with a README, scripts, templates, a check, and a protected `main`, then change it only through pull requests.
**Time:** 40 min
**Track:** GitHub (free, public repo). Cost: free.

Files in this folder: [check-site.sh](check-site.sh), [shellcheck.yml](shellcheck.yml), [CODEOWNERS](CODEOWNERS), [README-template.md](README-template.md). The PR template is in [Class 14](../../class-14-github-flow-pull-requests/poc/pull_request_template.md).

## Part A: create the repository

```bash
mkdir -p ~/devops-journey && cd ~/devops-journey
git init -b main
cp README-template.md README.md        # copy from this repo folder, then edit it
printf '.env\n*.pem\n*.key\n*.tfstate\n*.tfstate.*\n.terraform/\n.venv/\n__pycache__/\n.vscode/\n' > .gitignore
git add . && git commit -m "chore: initial README and .gitignore"
gh repo create devops-journey --public --source=. --push
```

Do the first push directly to `main`. After the ruleset is on, you cannot do that again.

## Part B: protect `main`

In the browser: **Settings, Rules, Rulesets, New ruleset, New branch ruleset**.

| Field | Value |
|-------|-------|
| Name | `protect-main` |
| Enforcement status | Active |
| Target branches | Add target, Include default branch |
| Restrict deletions | On |
| Block force pushes | On |
| Require a pull request before merging | On. Required approvals: **0** while you work alone (you cannot approve your own PR) |
| Require status checks to pass | On. Add `shellcheck` after the workflow has run once (Part D) |

Save it. Test: `git commit --allow-empty -m "test" && git push` should now be rejected.

## Part C: add content through pull requests

Do each step as its own branch and PR (squash merge, delete branch).

**PR 1: scripts**

```bash
git switch -c feat/scripts
mkdir scripts
cp ~/path/to/health-check.sh scripts/health-check.sh     # your Week 2 script
cp check-site.sh scripts/check-site.sh                   # from this folder
chmod +x scripts/*.sh
bash scripts/check-site.sh https://example.com ; echo "exit code: $?"
git add . && git commit -m "feat: add health-check and check-site scripts"
git push -u origin feat/scripts
gh pr create --fill
```

**PR 2: templates**

```bash
git switch main && git pull
git switch -c chore/templates
mkdir -p .github
cp pull_request_template.md .github/pull_request_template.md     # from Class 14
cp CODEOWNERS .github/CODEOWNERS
sed -i 's/YOUR-GITHUB-USERNAME/<your username>/' .github/CODEOWNERS
git add . && git commit -m "chore: add PR template and CODEOWNERS"
git push -u origin chore/templates
gh pr create --fill
```

**PR 3: a ShellCheck workflow (first look at GitHub Actions)**

```bash
git switch main && git pull
git switch -c ci/shellcheck
mkdir -p .github/workflows
cp shellcheck.yml .github/workflows/shellcheck.yml
git add . && git commit -m "ci: run ShellCheck on scripts"
git push -u origin ci/shellcheck
gh pr create --fill
gh pr checks --watch
```

Expected: the `shellcheck` job runs on the PR. If it reports problems, fix the scripts in the same branch and push again. This is the loop you will use for all CI work in Week 11.

## Part D: require the check

After the workflow has run once, edit the ruleset and add the required status check `shellcheck`. From now on a PR with a failing check cannot be merged.

## Part E: update the README

Open a fourth PR that updates the README table with what you built (Week 1 audit report, Week 2 health check, Week 3 site checker) and one screenshot or sample output of `check-site.sh`.

## Verify

- `git push` directly to `main` is rejected.
- The repo shows at least three merged PRs.
- The `shellcheck` check is green and required.
- `git log --oneline` on `main` has one squashed commit per PR.
- A search of the repo for keys and tokens finds nothing (`git grep -iE "akia|secret|password" || echo clean`).

## Cleanup

Keep this repository. It is your portfolio. If you must remove it: Settings, Danger Zone, Delete this repository.
