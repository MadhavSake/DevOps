# Practice: Class 10

## 🟢 Easy

1. Run the reference script and read each log line. Which line tells you the script finished?
2. Change `DISK_LIMIT` through the environment only (do not edit the file) to make the disk check fail.
3. Add a check that prints the system uptime as an `INFO` line.

## 🟡 Medium

4. Add `check_port <port>` that warns when nothing listens on the port. Call it for port 22.
5. Add `--quiet`: only `WARN` and `RESULT` lines are printed. The log file still gets everything.
6. Add a `check_inodes` function using `df -i /` with its own limit (default 80).
7. Make the script write to `/var/log/health-check.log` when run as root, and to `./health.log` otherwise.

## 🔴 Hard

8. Break-and-fix: the script works by hand but cron shows nothing in the log. List three things you check, in order.
9. Make the script safe against overlap with `flock` so two runs cannot happen at once.
10. Add a `--json` flag that prints one JSON object (`{"host": "...", "problems": 1, "disk": 42, ...}`). Do not install anything. Use `printf`.
11. Write a systemd service and timer (`health.service`, `health.timer`) that replaces the cron job. Compare both approaches in five lines.

## Self-check

- Each check is a function and the exit code summarizes the run.
- I can change limits without editing the file.
- I tested both the healthy and the failing case.

Solutions: [solutions/README.md](solutions/README.md) (the reference script is `solutions/health-check.sh`)
