# Class 13: Git Basics and Branching

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 02 and 03

Git records the history of your files. Every DevOps tool you will meet (GitHub Actions, Argo CD, Terraform repos) starts from a Git repository, so this is a core skill.

## 1. The three areas

```
Working directory  --git add-->  Staging area  --git commit-->  Repository (history)
 (your files)                   (what goes in                    (commits)
                                 the next commit)
```

- **Working directory:** the files you edit.
- **Staging area (index):** the changes you picked for the next commit.
- **Repository:** the saved commits. Each commit has an ID (a hash), an author, a message, and a parent.

## 2. First commands

```bash
git init -b main                 # start a repository
git status                       # what changed?
git add file.txt                 # stage a file (git add . stages everything)
git commit -m "Add file.txt"     # save the staged changes
git log --oneline --graph --all  # history as a graph
git diff                         # unstaged changes
git diff --staged                # staged changes
```

One-time setup (you did this in Class 02):

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 3. Good commits

- One logical change per commit.
- A short imperative message: `Add health check script`, `Fix disk threshold`.
- Do not commit secrets, large binaries, or generated files.
- Many teams use the **Conventional Commits** style: `feat: add login`, `fix: handle empty config`, `docs: update README`.

## 4. Branches

A branch is a movable pointer to a commit. Branches let you work on a change without touching `main`.

```bash
git branch                       # list branches
git switch -c feature/login      # create and switch
git switch main                  # go back
git merge feature/login          # bring the branch into main
git branch -d feature/login      # delete a merged branch
```

```
main:      A---B---C
                    \
feature:             D---E
```

After `git merge feature` on main:

```
main:      A---B---C---------F   (merge commit)
                    \       /
feature:             D---E
```

If `main` did not move, Git just moves the pointer forward. That is a **fast-forward**. Use `git merge --no-ff` to always create a merge commit.

## 5. Merge conflicts

A conflict happens when two branches change the same lines. Git stops and marks the file:

```
<<<<<<< HEAD
port=8000
=======
port=9090
>>>>>>> change-port
```

To resolve: edit the file to the final content (remove the markers), then:

```bash
git add config.txt
git commit                       # finishes the merge
```

To cancel the merge: `git merge --abort`.

## 6. Undoing things safely

| Situation | Command |
|-----------|---------|
| Discard changes in a file (not staged) | `git restore file` |
| Unstage a file | `git restore --staged file` |
| Fix the last commit message (not pushed) | `git commit --amend` |
| Undo a commit by adding a new one (safe, shared history) | `git revert <hash>` |
| Throw away local commits (dangerous) | `git reset --hard <hash>` |
| Save work in progress | `git stash`, then `git stash pop` |

Rule: **never rewrite history that others already have** (no `reset --hard` plus force push on shared branches). Use `revert` there.

## 7. .gitignore

A `.gitignore` file lists files Git must not track:

```
.env
*.pem
node_modules/
__pycache__/
*.tfstate
```

Check why a file is ignored: `git check-ignore -v .env`. A file that is already committed stays tracked. Remove it from tracking with `git rm --cached file`. Rotate any secret that was committed.

## 8. Merge vs rebase (brief)

- **Merge** keeps the true history and adds a merge commit.
- **Rebase** replays your commits on top of another branch for a straight history. Do it only on your own, unpushed branches.

## Real projects

- Every Terraform, Kubernetes, and pipeline file lives in Git
- Branches map to pull requests and CI runs (next class)
- GitOps uses Git as the source of truth for what runs in a cluster
- `git log` and `git blame` show who changed a config and why

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Committing `.env` or keys | Add to `.gitignore` before the first commit. If committed, rotate the secret |
| Working directly on `main` | Create a branch per change |
| Vague messages like "fix" | Say what and why |
| `git add .` without checking | Run `git status` and `git diff --staged` first |
| `reset --hard` on shared history | Use `revert` |
| Panicking at a conflict | Read the markers, decide the final text, `add`, `commit` |

## Recap

- Three areas: working directory, staging, repository.
- Branch for every change. Merge back, resolve conflicts by editing and committing.
- `restore` and `revert` undo safely. Never rewrite shared history.
- `.gitignore` keeps secrets and junk out.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
