# Class 10: Week 2 Mini Project (Server Health Script)

**Time:** 60 min (10 revision, 40 project, 10 interview)
**Prerequisites:** Classes 06 to 09

Last week you audited a server by hand. This week you automate it. You will write `health-check.sh`, a script that checks a server, logs the result, and returns a proper exit code so cron or a CI job can act on it.

## 1. Week 2 revision

| Class | You should be able to |
|-------|-----------------------|
| 06 | Find and signal a process, read `systemctl status`, write a unit file |
| 07 | Follow a troubleshooting method and read `journalctl` |
| 08 | Write a script with arguments, conditions, and exit codes |
| 09 | Use loops, functions, arrays, and cron |

Quick check (answer out loud):

1. What is the difference between SIGTERM and SIGKILL?
2. What does `set -euo pipefail` do?
3. Why does a cron job often need absolute paths?
4. How do you see why a service failed?

## 2. The project

Write `health-check.sh` that:

| # | Requirement |
|---|-------------|
| 1 | Checks disk usage of `/` against a limit (default 80 percent) |
| 2 | Checks memory usage against a limit (default 80 percent) |
| 3 | Checks 1-minute load average against the number of CPU cores |
| 4 | Lists failed systemd services (if systemd is available) |
| 5 | Prints the top 5 processes by CPU |
| 6 | Writes every line with a timestamp to a log file |
| 7 | Exits 0 when healthy and 1 when at least one check found a problem |
| 8 | Reads limits from environment variables (`DISK_LIMIT`, `MEM_LIMIT`, `LOG_FILE`) with defaults |
| 9 | Runs from cron every 5 minutes and logs its output |

Step-by-step instructions and a skeleton are in the [POC](poc/README.md). A reference solution is in [practice/solutions](practice/solutions/health-check.sh). Try it yourself first.

## 3. How good scripts are built

- One function per check. Each function logs and counts a problem.
- A single `log` function adds the timestamp.
- Configuration comes from variables at the top, not numbers buried in the code.
- The exit code at the end summarizes the result.
- It never deletes or changes anything. It only reads and reports.

## 4. What a monitoring system does with it

```
cron (every 5 min) -> health-check.sh -> log file + exit code
                                            |
                         exit 1 -> alert (email, Slack, CloudWatch alarm)
```

In later weeks the same pattern appears as Kubernetes probes, CI job status, and CloudWatch alarms.

## Recap

- Scripts become useful when they log, return exit codes, and run on a schedule.
- Small functions and variables at the top make a script easy to change.
- Next week: networking and Git.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
