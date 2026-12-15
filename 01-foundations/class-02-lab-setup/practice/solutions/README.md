# Solutions: Class 02

**1.** `pwd` shows the current directory (for example `/home/you`). `whoami` shows your Linux user. `/etc/os-release` shows the distribution and version (Ubuntu).

**2.** After `hello-world`, `docker images` lists the `hello-world` image. `docker ps -a` shows nothing if you used `--rm`, or an exited container if you did not.

**3.** `aws configure list` shows where credentials come from (for example `shared-credentials-file`, `sso`, `env`, or `login`).

**4.**
```bash
mkdir -p ~/devops/test-repo && cd ~/devops/test-repo
git init -b main
echo "# test" > README.md
git add README.md
git commit -m "first commit"
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

**5.** The container is removed on exit because of `--rm`. Without `--rm` it stays in `docker ps -a`.

**6.** Use separate profiles for separate accounts or roles (for example personal and work, or dev and prod), so you do not run a command against the wrong account.

**7.** Files under `/mnt/c` are accessed across the Windows and Linux boundary, which is slower than the native Linux filesystem. Keep projects in `~/`.

**8.** Error: `Cannot connect to the Docker daemon at unix:///var/run/docker.sock`. Fix: start Docker Desktop and enable WSL integration for Ubuntu.

**9.** Example: attach an IAM policy that denies actions when `aws:MultiFactorAuthPresent` is false, then use `aws sts get-session-token` with an MFA code. (This is an advanced exercise. Read the IAM docs linked in extra-reading.)
