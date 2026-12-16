# Practice: Class 13

Use a new throwaway repository for each task.

## 🟢 Easy

1. Make a repo with three commits. Show them with `git log --oneline`.
2. Explain the difference between `git diff` and `git diff --staged` with an example.
3. Create `.gitignore` for `*.log` and `.env`. Prove that a `test.log` file is ignored.
4. Create a branch, make one commit on it, and delete the branch after merging.

## 🟡 Medium

5. Make a commit with a typo in the message and fix it with `git commit --amend`. Explain when this is safe.
6. Make two branches that edit the same line of the same file. Merge them, and resolve the conflict.
7. Commit a file named `secret.txt`, then stop tracking it without deleting it from disk (`git rm --cached`). Add it to `.gitignore`. Explain why this is not enough if the secret was real.
8. Use `git stash` to switch branches in the middle of a change, then restore the change.
9. Use `git log --oneline --graph --all` and draw the result on paper for your repo.

## 🔴 Hard

10. Break-and-fix: you ran `git reset --hard HEAD~1` and lost a commit. Use `git reflog` to find it and recover it with `git branch recovered <hash>`.
11. Use `git revert` on a commit in the middle of history (not the last one). What happens if later commits touch the same lines?
12. Compare `git merge` and `git rebase`: create the same situation twice and show both logs. Explain which you would use on a shared branch.
13. Use `git bisect` to find which of 10 commits added the text `bug` to a file (script it with `git bisect run`).

## Self-check

- I branch for every change.
- I can resolve a conflict calmly and finish the merge.
- I know which undo commands are safe on shared history.

Solutions: [solutions/README.md](solutions/README.md)
