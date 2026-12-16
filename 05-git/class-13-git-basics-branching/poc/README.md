# POC 13: Commits, branches, a conflict, and an undo

**Goal:** Practice the full local Git cycle in a throwaway repository.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL). No GitHub or AWS needed. Cost: free.

## Part A: first commits

```bash
mkdir -p ~/devops/git-poc && cd ~/devops/git-poc
git init -b main
echo "# Git practice" > README.md
git status
git add README.md
git commit -m "Add README"
echo "second line" >> README.md
git diff
git commit -am "Update README"
git log --oneline --graph --all
```

Expected: two commits in the log.

## Part B: a branch and a fast-forward merge

```bash
git switch -c feature/login
echo "login page" > login.txt
git add login.txt
git commit -m "Add login page"
git switch main
git merge feature/login
git log --oneline --graph --all
git branch -d feature/login
```

Expected: `Fast-forward`, because `main` did not move while you worked on the branch.

## Part C: a merge conflict, on purpose

```bash
printf 'port=8080\n' > config.txt
git add config.txt && git commit -m "Add config"

git switch -c change-port
printf 'port=9090\n' > config.txt
git commit -am "Use port 9090"

git switch main
printf 'port=8000\n' > config.txt
git commit -am "Use port 8000"

git merge change-port
```

Expected: `CONFLICT (content): Merge conflict in config.txt`.

Resolve it:

```bash
cat config.txt                  # see the markers <<<<<<<, =======, >>>>>>>
printf 'port=9090\n' > config.txt   # write the final content yourself
git add config.txt
git commit                      # accept the default merge message
git log --oneline --graph --all
```

Practice the escape hatch once: repeat the setup on a new branch pair and run `git merge --abort` instead of resolving.

## Part D: ignore secrets

```bash
echo "SECRET=abc123" > .env
git status --short              # .env shows up as untracked: dangerous
echo ".env" > .gitignore
git status --short              # .env is gone from the list
git check-ignore -v .env
git add .gitignore && git commit -m "Ignore .env"
```

## Part E: undo safely

```bash
# 1. discard an unstaged change
echo "oops" >> README.md
git restore README.md

# 2. unstage a file
echo "temp" > temp.txt
git add temp.txt
git restore --staged temp.txt
rm temp.txt

# 3. revert a commit (keeps history, safe for shared branches)
echo "debug" > debug.txt
git add debug.txt && git commit -m "Add debug file"
git revert --no-edit HEAD
git log --oneline | head -n 3
ls debug.txt || echo "debug.txt is gone again"

# 4. stash work in progress
echo "wip" > wip.txt && git add wip.txt
git stash
git status --short              # clean
git stash pop
git status --short
```

## Verify

- `git log --oneline --graph --all` shows a branch and a merge commit.
- `.env` is never listed as a change.
- After `git revert`, the log has a new "Revert ..." commit and the file is gone.

## Cleanup

```bash
cd ~ && rm -rf ~/devops/git-poc
```
