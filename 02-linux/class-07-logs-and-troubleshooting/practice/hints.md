# Hints: Class 07

- **Task 1:** `journalctl -u ssh -n 20 --no-pager`.
- **Task 2:** `-p err -b`.
- **Task 4:** `/var/log/auth.log`, or `journalctl -u ssh` on systems without that file.
- **Task 6:** The `Local Address:Port` column shows the port, and `Process` shows the program.
- **Task 7:** `journalctl -u ssh --since today | grep -c Failed`.
- **Task 9:** Look for `Address already in use` in the second process's output.
- **Task 10:** systemd reports `status=217/USER`.
- **Task 11:** `--line-buffered` stops grep from holding output in a buffer.
- **Task 12:** `journalctl --vacuum-time=7d` or `--vacuum-size=200M`.
