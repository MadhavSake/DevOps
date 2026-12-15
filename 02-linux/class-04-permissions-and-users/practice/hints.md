# Hints: Class 04

- **Task 1:** Owner bob can read and write. Group devops can read. Others have no access.
- **Task 2 and 3:** r=4, w=2, x=1. Add per set.
- **Task 4:** `chmod 600 secret.txt`, then `sudo -u alice cat secret.txt`.
- **Task 5:** The first error is "Permission denied" because the file is not executable (when run as `./run.sh`).
- **Task 6:** `chmod 500 dir` (read and execute, no write).
- **Task 7:** `usermod -G` replaces all supplementary groups.
- **Task 8:** `chmod 1777`. The `t` in `drwxrwxrwt` shows the sticky bit.
- **Task 10:** Without `x` you cannot `cd` into the directory or access files by name.
- **Task 11:** Think group membership, changing the group, and an ACL.
