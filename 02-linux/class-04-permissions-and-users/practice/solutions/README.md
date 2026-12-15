# Solutions: Class 04

**1.** A regular file owned by user `bob` and group `devops`. Bob can read and write. Members of `devops` can read. Everyone else has no access.

**2.** `rwxr-x---` = 750. `rw-r--r--` = 644. `rwx------` = 700.

**3.** 644 = `rw-r--r--`. 750 = `rwxr-x---`. 600 = `rw-------`.

**4.**
```bash
touch secret.txt && chmod 600 secret.txt
sudo -u alice cat secret.txt    # Permission denied
```

**5.** `./run.sh` fails with "Permission denied" because the execute bit is missing. `chmod +x run.sh` fixes it. Running `bash run.sh` works without `x` because bash only needs to read the file.

**6.** `mkdir d && chmod 500 d`. You can `cd` and `ls`, but `touch d/x` fails.

**7.** `usermod -G devops user` replaces all supplementary groups with only `devops`. `usermod -aG devops user` appends.

**8.** With the sticky bit, users can create files, but only the file owner (or root) can delete or rename them. Alice cannot delete bob's file.

**9.** SSH prints "WARNING: UNPROTECTED PRIVATE KEY FILE!" and ignores the key. `chmod 600 keyfile` fixes it.

**10.** With `600` on a directory, `ls` may list names (if `r` is set) but `cd` fails and you cannot open files inside, because `x` is missing.

**11.** Valid fixes:
1. Add `www-data` to a group that owns the file and keep `640` (preferred: least privilege).
2. Change the file's group to `www-data` with `chgrp`.
3. Use an ACL: `setfacl -m u:www-data:r index.html`.

Avoid `chmod 777` or `chmod 644` on everything without understanding who needs access. For sensitive files, prefer the first option.
