# POC 14: Your first pull request

**Goal:** Go through the full GitHub flow: create a repo, branch, push, open a pull request, review it, squash merge, and clean up.
**Time:** 30 min
**Track:** GitHub (free). You need a GitHub account. Cost: free.

The sample template is [pull_request_template.md](pull_request_template.md). Keep a copy of it next to your practice repo.

## Part A: authenticate

Pick one method.

**Option 1: GitHub CLI (recommended)**

```bash
# Ubuntu install steps: https://github.com/cli/cli/blob/trunk/docs/install_linux.md
gh auth login            # choose GitHub.com, HTTPS, login with a web browser
gh auth status
```

**Option 2: SSH key**

```bash
ssh-keygen -t ed25519 -C "you@example.com"
cat ~/.ssh/id_ed25519.pub      # paste into GitHub, Settings, SSH and GPG keys
ssh -T git@github.com          # expect: "Hi <username>! You've successfully authenticated"
```

Never paste a private key or token into a chat, a file in a repo, or a screenshot.

## Part B: create a repository

With the CLI:

```bash
mkdir -p ~/devops/pr-poc && cd ~/devops/pr-poc
git init -b main
echo "# PR practice" > README.md
git add README.md && git commit -m "Add README"
gh repo create pr-poc --public --source=. --push
```

Or in the browser: create an empty repo named `pr-poc`, then:

```bash
git remote add origin https://github.com/<you>/pr-poc.git
git push -u origin main
```

## Part C: the pull request

1. Make a branch with a change. Copy `pull_request_template.md` into the folder `.github/` of the repo:

   ```bash
   git switch -c feature/add-notes
   mkdir -p .github
   cp ~/pull_request_template.md .github/pull_request_template.md   # adjust the source path
   echo "## Notes" >> README.md
   echo "- Branch, commit, push, PR" >> README.md
   git add .
   git commit -m "docs: add notes and PR template"
   git push -u origin feature/add-notes
   ```

2. Open the PR:

   ```bash
   gh pr create --title "docs: add notes and PR template" --body "Adds a short notes section and the PR template. Tested by reading the rendered README."
   ```

   (Or click "Compare and pull request" in the browser.)

3. Review your own PR in the browser:
   - Open the **Files changed** tab.
   - Click the `+` next to a line and leave a comment.
   - Submit the review as "Comment".

4. Answer the comment with a new commit on the same branch:

   ```bash
   echo "- Review comments are fixed with new commits" >> README.md
   git commit -am "docs: address review comment"
   git push
   ```

   The PR updates by itself.

5. Merge with **Squash and merge**, and delete the branch:

   ```bash
   gh pr merge --squash --delete-branch
   ```

6. Update your local `main`:

   ```bash
   git switch main
   git pull
   git log --oneline
   ```

   Expected: one new squashed commit on `main`, even though the PR had two commits.

## Part D: a conflict in a PR (optional)

1. Create two branches from `main` that edit the same README line, and open a PR for each.
2. Merge the first PR.
3. On the second PR, GitHub shows "This branch has conflicts". Resolve it locally:

   ```bash
   git switch second-branch
   git fetch origin
   git merge origin/main
   # fix the markers, then
   git add README.md && git commit
   git push
   ```

## Verify

- The PR page shows your comment, the second commit, and the merged state.
- `git log --oneline` on `main` has the squashed commit.
- The feature branch is deleted on GitHub and locally (`git branch -a`).

## Cleanup

Delete the practice repository when you are done. In the browser: Settings, Danger Zone, Delete this repository. With the CLI (needs an extra permission):

```bash
gh auth refresh -s delete_repo
gh repo delete pr-poc --yes
```
