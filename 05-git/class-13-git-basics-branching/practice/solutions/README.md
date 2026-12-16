# Solutions: Class 13

**1.**
```bash
git init -b main && for i in 1 2 3; do echo $i >> a.txt; git add a.txt; git commit -m "Change $i"; done
git log --oneline
```

**2.** `git diff` compares the working directory with the staging area. After `git add a.txt`, that diff is empty and `git diff --staged` shows the staged change.

**3.**
```bash
printf '*.log\n.env\n' > .gitignore
touch test.log
git status --short            # test.log is not listed
git check-ignore -v test.log
```

**4.** `git switch -c x; ...commit...; git switch main; git merge x; git branch -d x`.

**5.** `git commit --amend -m "Correct message"`. It is safe only if the commit has not been pushed, because it creates a new commit hash.

**6.** See Part C of the POC.

**7.**
```bash
git rm --cached secret.txt
echo "secret.txt" >> .gitignore
git commit -am "Stop tracking secret.txt"
```
The file is still in older commits, so anyone with the history can read it. A real secret must be rotated, and history rewritten if needed (for example with `git filter-repo`).

**8.** `git stash`, switch branch, work, switch back, `git stash pop`.

**10.**
```bash
git reflog
git branch recovered <hash-before-reset>
```

**11.** Reverting an old commit creates a new commit that applies the opposite change. If later commits changed the same lines, Git reports a conflict. Resolve it, `git add`, then `git revert --continue`.

**12.** Merge: keeps the real history and creates a merge commit. Rebase: replays your commits on the new base for a straight line, but it rewrites commit hashes. On shared branches use merge (or squash merge). Rebase only your own unpushed work.

**13.** Example:
```bash
git bisect start
git bisect bad HEAD
git bisect good <first-hash>
git bisect run sh -c '! grep -q bug file.txt'
git bisect reset
```
