# Interview questions: Class 13 (Git basics and branching)

## 🟢 Basic

<details>
<summary>1. What is the difference between the working directory, the staging area, and the repository?</summary>

The working directory holds your files as you edit them. The staging area holds the changes you selected for the next commit (`git add`). The repository holds saved commits (`git commit`).
</details>

<details>
<summary>2. What is a branch?</summary>

A lightweight, movable pointer to a commit. It lets you develop a change in isolation and merge it later.
</details>

<details>
<summary>3. What is the difference between `git fetch` and `git pull`?</summary>

`fetch` downloads new commits and updates remote-tracking branches without changing your files. `pull` is `fetch` plus a merge (or rebase) into your current branch.
</details>

<details>
<summary>4. What does `.gitignore` do?</summary>

It tells Git which files not to track, such as `.env`, keys, build output, and state files. It does not affect files that are already tracked.
</details>

## 🟡 Practical

<details>
<summary>5. What is the difference between `git merge` and `git rebase`?</summary>

Merge combines two branches and keeps the true history, often with a merge commit. Rebase moves your commits on top of another branch to create a linear history, but rewrites commit hashes. Do not rebase commits that others already use.
</details>

<details>
<summary>6. What is the difference between `git revert` and `git reset`?</summary>

`revert` adds a new commit that undoes an earlier one, so history stays intact and is safe on shared branches. `reset` moves the branch pointer (and with `--hard` discards changes), so it rewrites history and is risky on shared branches.
</details>

<details>
<summary>7. How do you resolve a merge conflict?</summary>

Open the conflicted file, decide the final content between the `<<<<<<<`, `=======`, and `>>>>>>>` markers, remove the markers, `git add` the file, and `git commit`. Use `git merge --abort` to cancel.
</details>

## 🔴 Scenario

<details>
<summary>8. You committed an AWS access key and pushed it. What do you do?</summary>

Treat the key as compromised. Disable and rotate it first. Check CloudTrail for misuse. Then remove it from the history if needed (`git filter-repo`, and force-push with team agreement), and add the file to `.gitignore`. Add secret scanning and a pre-commit check to stop it happening again.

**Interviewer looks for:** rotate first, because deleting the commit does not remove copies.
</details>

<details>
<summary>9. You ran `git reset --hard` and lost commits. Can you recover?</summary>

Often yes. `git reflog` lists where HEAD pointed recently. Find the hash from before the reset and create a branch from it (`git branch recovered <hash>`). Commits that were never committed (only in the working directory) cannot be recovered.

**Interviewer looks for:** knowledge of `reflog`.
</details>

<details>
<summary>10. A bug appeared sometime in the last 50 commits. How do you find the commit?</summary>

Use `git bisect`: mark a bad and a good commit, and Git binary-searches the history. With a test script, `git bisect run` finds the commit automatically in about log2(50), roughly six steps.

**Interviewer looks for:** a systematic search, not reading every commit.
</details>
