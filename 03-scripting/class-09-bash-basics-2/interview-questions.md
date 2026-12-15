# Interview questions: Class 09 (Bash basics 2)

## 🟢 Basic

<details>
<summary>1. How do you loop over a list of servers in Bash?</summary>

`for s in web-1 web-2 db-1; do echo "$s"; done`, or loop over an array with `for s in "${servers[@]}"`.
</details>

<details>
<summary>2. What does `local` do in a function?</summary>

It limits the variable to the function. Without it, the variable is global and can overwrite values elsewhere in the script.
</details>

<details>
<summary>3. Explain the five fields of a cron line.</summary>

Minute, hour, day of month, month, day of week, followed by the command. For example `0 2 * * *` runs every day at 02:00.
</details>

<details>
<summary>4. How do you add numbers in Bash?</summary>

Use arithmetic expansion: `total=$((a + b))`.
</details>

## 🟡 Practical

<details>
<summary>5. Why does a cron job fail when the same command works in your terminal?</summary>

cron runs with a minimal environment: a short `PATH`, a different working directory, and no profile. Use absolute paths, set variables inside the script, and redirect output (`>> file 2>&1`) to see errors.
</details>

<details>
<summary>6. Why is `for f in $(ls)` a bad idea?</summary>

It breaks on file names with spaces or special characters. Use `for f in *` or `find ... -print0 | xargs -0`.
</details>

<details>
<summary>7. How do you keep a job from running twice at the same time?</summary>

Use a lock: `flock -n /tmp/job.lock ./job.sh`. The second run exits at once if the first still holds the lock.
</details>

## 🔴 Scenario

<details>
<summary>8. Write (or describe) a retry loop for a flaky command.</summary>

```bash
for attempt in 1 2 3; do
  if cmd; then break; fi
  echo "attempt $attempt failed" >&2
  sleep $((attempt * 2))
done
```
Exit non-zero if every attempt failed, and use increasing delays (backoff) for network calls.

**Interviewer looks for:** a limited number of attempts and a failure exit code.
</details>

<details>
<summary>9. Your nightly backup script has not produced a file for a week. How do you investigate?</summary>

Check that cron is running (`systemctl status cron`) and the schedule (`crontab -l`). Read the job's log or cron entries in the journal. Run the script by hand with the same user and path. Check disk space, permissions, and the time zone. Then add alerting, so a missed backup is noticed within a day, and log every run.

**Interviewer looks for:** checking the scheduler first, then the script, then adding monitoring.
</details>

<details>
<summary>10. A backup script deletes old backups by name. What could go wrong, and how do you make it safe?</summary>

A wrong pattern or an empty variable could delete the wrong files. Quote variables, use `${var:?}`, match a strict pattern, list the files before deleting (dry run), only delete after the new backup succeeds, and keep a minimum number of backups.

**Interviewer looks for:** safe-delete habits.
</details>
