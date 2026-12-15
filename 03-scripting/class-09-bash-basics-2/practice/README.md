# Practice: Class 09

## 🟢 Easy

1. Write a loop that prints the numbers 1 to 10 and whether each is even or odd.
2. Create an array of three server names and print each with its position.
3. Write a function `greet` that takes a name and prints a greeting. Call it twice.

## 🟡 Medium

4. Write `count-lines.sh` that takes file names as arguments and prints the line count of each, and the total at the end.
5. Write a `while read` loop that reads `servers.txt` (one name per line) and prints `Pinging <name>` for each non-empty, non-comment line (comments start with `#`).
6. Write `cleanup-old.sh <dir> <days>` that lists (does not delete) files older than N days, using `find -mtime`. Add a `--delete` flag that deletes them, after printing what it will delete.
7. Write a cron line that runs a script every weekday at 18:30, and another for the first day of each month at 03:00. Explain each field.

## 🔴 Hard

8. Write `retry.sh <times> <command...>` that runs the command up to N times with a 2-second pause and exits 0 on the first success, or 1 if all attempts fail.
9. Break-and-fix: this cron job does nothing. Find at least three problems:

   ```
   * * * * * backup.sh data backups
   ```

10. Use `flock` so a slow job cannot overlap itself: `flock -n /tmp/job.lock ./backup.sh ...`. Run two copies at once and show that the second exits immediately.
11. Extend `check-services.sh` with a `-v` flag that also prints each service's uptime (`systemctl show -p ActiveEnterTimestamp`). Use `case` or `getopts` to read the flag.

## Self-check

- I use `for`, `while`, arrays, and functions without looking them up.
- I know why cron jobs need absolute paths and log redirection.
- I made at least one script safe to run twice.

Solutions: [solutions/README.md](solutions/README.md)
