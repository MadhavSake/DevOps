# Interview questions: Class 14 (GitHub flow and pull requests)

## 🟢 Basic

<details>
<summary>1. What is a pull request?</summary>

A request to merge one branch into another, with a place for review, discussion, and automated checks. It gives the team a record of what changed and who approved it.
</details>

<details>
<summary>2. What is GitHub flow?</summary>

Branch from `main`, commit, push, open a pull request, get review and passing checks, merge, and delete the branch. `main` is always deployable.
</details>

<details>
<summary>3. What is `origin`?</summary>

The default name for the remote repository you cloned from.
</details>

<details>
<summary>4. How do you authenticate to GitHub from the command line?</summary>

With `gh auth login`, an SSH key added to your account, or HTTPS with a credential manager storing a personal access token. Never put tokens in code or commit them.
</details>

## 🟡 Practical

<details>
<summary>5. When would you use squash merge, merge commit, or rebase merge?</summary>

Squash for a clean one-commit-per-PR history (most common). Merge commit when the full branch history matters. Rebase and merge for a linear history with small, well-formed commits.
</details>

<details>
<summary>6. How do you protect the `main` branch?</summary>

With rulesets or branch protection: require pull requests, approvals, and passing status checks, block force pushes and deletion, and require resolved conversations. Add CODEOWNERS to request the right reviewers.
</details>

<details>
<summary>7. What makes a good code review?</summary>

Small PRs, a clear description, review of logic, safety, tests, and readability, constructive comments about the code, and a quick turnaround. Check security issues such as secrets and permissions.
</details>

## 🔴 Scenario

<details>
<summary>8. A developer pushed a secret to a feature branch. What do you do?</summary>

Revoke or rotate the secret immediately, because anyone who saw the push can copy it. Remove it from the branch history and force-push with `--force-with-lease`, check the access logs, and enable push protection and secret scanning to prevent a repeat.

**Interviewer looks for:** rotate first, clean second.
</details>

<details>
<summary>9. A PR has conflicts with `main`. How do you resolve it?</summary>

Fetch, merge `origin/main` into your branch (or rebase if the team allows it on private branches), resolve the conflict markers, run the tests, commit, and push. The PR updates automatically.
</details>

<details>
<summary>10. Someone force-pushed over `main` and commits disappeared. What now?</summary>

Find the previous tip: `git reflog` on someone's clone, or the PR and push events on GitHub. Reset `main` to the old commit and push it back, then block force pushes with a ruleset so it cannot happen again.

**Interviewer looks for:** recovery steps and the prevention rule.
</details>
