# Practice: Class 14

## 🟢 Easy

1. Show the remotes of a cloned repo and explain `origin`.
2. Explain the difference between `git fetch` and `git pull`, and run both.
3. Write a good title and a three-line description for a PR that adds a disk check to a script.
4. Add a `Fixes #1` line to a PR body in a repo that has issue #1. What happens when the PR merges?

## 🟡 Medium

5. Create a PR from a fork: fork a public practice repo (for example `octocat/Spoon-Knife`), change a file, push to your fork, and open a **draft** PR against your own fork's `main`. Do not open PRs against repos you do not own unless you mean to contribute.
6. Compare the three merge methods. Make the same PR three times and show the resulting `git log --oneline --graph` for each.
7. Add a `CODEOWNERS` file (`.github/CODEOWNERS`) that makes you the owner of `*.sh` files. Open a PR that changes a `.sh` file and look at the review request.
8. Use `gh pr list`, `gh pr view`, `gh pr checks`, and `gh pr diff` on a PR. What does each show?

## 🔴 Hard

9. Break-and-fix: your PR shows "This branch has conflicts that must be resolved". Reproduce it and resolve it by merging `main` into your branch.
10. Break-and-fix: you pushed a fake secret (`AKIAIOSFODNN7EXAMPLE`) in a commit on a feature branch that is not merged yet. List, in order, what you do. What changes if it was real and already merged to `main`?
11. Turn on a branch rule or ruleset on a public practice repo that requires a PR and blocks force pushes. Try to push to `main` directly and read the message.
12. Write a short team guide (10 lines) for your own repos: branch names, commit style, PR size, review rules, and merge method.

## Self-check

- I never push directly to `main` on a team repo.
- I can open, update, review, and merge a PR from the terminal and the web.
- I know what to do first when a secret reaches GitHub.

Solutions: [solutions/README.md](solutions/README.md)
