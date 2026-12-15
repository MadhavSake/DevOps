# Practice: Class 02

## 🟢 Easy

1. In Ubuntu, run `pwd`, `whoami`, `cat /etc/os-release`. Write down what each shows.
2. Run `docker ps -a` and `docker images`. What changed after `hello-world`?
3. Run `aws configure list` (or `aws configure list-profiles`). Which credential method is in use?

## 🟡 Medium

4. Create `~/devops/test-repo`, run `git init`, add a README, and commit. Then add a remote (an empty GitHub repo) and push.
5. Run `docker run --rm -it ubuntu:24.04 bash` and look around. Exit and confirm the container is gone.
6. Create a second AWS CLI profile and use it with `--profile`. Explain when you would use two profiles.

## 🔴 Hard

7. Time how long `ls` takes on a folder with 1000 files in `~/` and in `/mnt/c/Users/...`. Explain the difference.
8. Break-and-fix: stop Docker Desktop, then run `docker ps` in Ubuntu. Write down the error and the fix. Then turn off WSL integration for Ubuntu, retry, and fix it again.
9. Enable MFA on your AWS user and test that a CLI call requires MFA if your policy needs it. Write down what you changed.

## Self-check

- I know why labs should not use the AWS root account.
- I can start, stop, and verify Docker from Ubuntu.
- I have a working budget alert.

Solutions: [solutions/README.md](solutions/README.md)
