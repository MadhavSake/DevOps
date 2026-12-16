# Hints: Class 13

- **Task 2:** `git diff` shows changes not yet staged. After `git add`, they appear under `git diff --staged`.
- **Task 3:** `git check-ignore -v test.log`.
- **Task 5:** Amending rewrites the last commit. It is safe only before you push.
- **Task 7:** Anything committed once exists in history. For a real secret, rotate it.
- **Task 10:** `git reflog` lists where HEAD was. Pick the hash from before the reset.
- **Task 11:** You may get a conflict. Resolve it like a merge conflict, then `git revert --continue`.
- **Task 12:** Rebase rewrites commits, so avoid it on branches others use.
- **Task 13:** `git bisect start; git bisect bad; git bisect good <hash>; git bisect run sh -c '! grep -q bug file.txt'`.
