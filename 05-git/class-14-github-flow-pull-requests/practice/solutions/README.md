# Solutions: Class 14

**1.** `git remote -v` shows `origin <url> (fetch)` and `(push)`. `origin` is the default name for the server copy you cloned from.

**2.** `git fetch` updates `origin/main` and others without touching your files. `git pull` does a fetch plus a merge into the current branch.

**3.** Title: `Add disk usage check to health-check.sh`. Description:
```
Adds check_disk() that warns when / is above DISK_LIMIT (default 80).
Needed because full disks were the cause of last week's outage.
Tested with DISK_LIMIT=1 (exit 1) and the default (exit 0).
```

**4.** When the PR merges into the default branch, issue #1 closes automatically and links to the PR.

**6.** Merge commit: a merge node and all commits. Squash: one commit with the PR title. Rebase: each commit replayed with no merge node.

**7.** `.github/CODEOWNERS`:
```
*.sh @your-username
```
Opening a PR that changes a `.sh` file adds you as a requested reviewer.

**8.** `gh pr list` lists PRs, `gh pr view` shows one in detail, `gh pr checks` shows CI status, `gh pr diff` prints the diff.

**9.**
```bash
git switch my-branch
git fetch origin
git merge origin/main
# edit the conflicted files, then
git add -A && git commit
git push
```

**10.** For a fake or an unmerged secret: (1) treat it as exposed, (2) rotate or revoke it if it could be real, (3) remove it from the branch history (`git rebase -i` or `git filter-repo`) and force-push the feature branch, with `--force-with-lease`, (4) check that push protection or secret scanning is on. If it was real and merged to `main`: rotate first, check access logs (CloudTrail), then clean the history with agreement from the team, because copies and clones may still exist.

**11.** A direct push is rejected with a message such as "Changes must be made through a pull request".

**12.** Example: branches `feature/*` and `fix/*`, Conventional Commits, PRs under 300 changed lines, one approval from a code owner, squash merge, delete the branch after merge, no direct pushes to `main`.
