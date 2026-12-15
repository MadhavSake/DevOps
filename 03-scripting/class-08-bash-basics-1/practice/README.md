# Practice: Class 08

## 🟢 Easy

1. Write `hello.sh` that prints your username, hostname, and today's date on separate lines.
2. Write `args.sh` that prints the number of arguments and each argument on its own line.
3. Run a failing command and a successful one, and print `$?` after each.

## 🟡 Medium

4. Write `backup-one.sh <file>`: if the file exists, copy it to `<file>.bak`. If not, print an error to stderr and exit 1.
5. Write `is-root.sh`: print "running as root" or "not root" using `id -u`. Exit 0 in both cases.
6. Write `port-check.sh <port>`: use `ss -tuln` to say whether the port is listening. Exit 0 if listening, 1 if not.
7. Make `disk-check.sh` accept the path to check as the second argument (default `/`).

## 🔴 Hard

8. Break-and-fix: write this script and explain the bug, then fix it:

   ```bash
   #!/usr/bin/env bash
   dir=$1
   rm -rf $dir/*
   ```

   (Use a throwaway folder to test. Hint: what if `$1` is empty or has a space?)
9. Break-and-fix: a script has `set -e` and runs `grep needle file.txt` where `needle` is not in the file. It stops silently. Explain why and write two ways to handle it.
10. Write `require.sh`: check that `git`, `docker`, and `aws` are installed (use `command -v`). List the missing ones and exit 1 if any is missing.
11. Run `shellcheck` on all your scripts and fix every warning. Write down the two most useful warnings you saw.

## Self-check

- I quote variables.
- I use exit codes on purpose.
- My scripts start with `set -euo pipefail`.

Solutions: [solutions/README.md](solutions/README.md)
