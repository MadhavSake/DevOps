# Hints: Class 10

- **Task 2:** `DISK_LIMIT=1 ./health-check.sh`.
- **Task 3:** `uptime -p`.
- **Task 4:** `ss -tuln | grep -q ":$1 "`.
- **Task 5:** Make `log` print to the screen only when not quiet, and always append to the file.
- **Task 6:** `df -i --output=ipcent / | tail -n 1 | tr -dc '0-9'`.
- **Task 7:** `[ "$(id -u)" -eq 0 ]`.
- **Task 8:** Check the cron service, the cron line (absolute paths), and whether the user can write to the log file.
- **Task 9:** `exec 9>/tmp/health.lock; flock -n 9 || exit 0` near the top.
- **Task 11:** A timer needs `OnCalendar=*:0/5` (every 5 minutes) and `WantedBy=timers.target`.
