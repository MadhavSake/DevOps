# Practice: Class 04

## 🟢 Easy

1. Read this and explain it in words: `-rw-r----- 1 bob devops 200 Jan 15 notes.txt`.
2. Convert to numeric: `rwxr-x---`, `rw-r--r--`, `rwx------`.
3. Convert to symbolic: `644`, `750`, `600`.

## 🟡 Medium

4. Create a file `secret.txt` that only you can read and write. Prove it by trying to read it as another user.
5. Create `run.sh` that prints "hi". Run it before and after `chmod +x`. Explain the first error.
6. Make a directory where you can enter and list but not create files (hint: remove `w`).
7. Add a user to the `devops` group with `usermod`. Then do it wrong (`-G` without `-a`) on a test user and see which groups remain. Explain.

## 🔴 Hard

8. Sticky bit: create `/srv/shared-tmp` with mode `1777`. As alice and bob, create files and try to delete each other's files. Explain what you observe.
9. Break-and-fix SSH key: create a fake key file with `644` permissions. Run `ssh -i keyfile localhost` and read the warning. Fix with `chmod 600`.
10. Directory execute bit: create a folder with a file inside, set the folder to `600`, and try `cd` and `ls`. Explain what works and what does not.
11. Scenario: a web server running as user `www-data` cannot read `/var/www/site/index.html` (mode `640`, owner `deploy:deploy`). List three valid fixes and say which you prefer and why.

## Self-check

- I can read `ls -l` output quickly.
- I know why `777` is a bad fix.
- I can set up a shared folder with group access.

Solutions: [solutions/README.md](solutions/README.md)
