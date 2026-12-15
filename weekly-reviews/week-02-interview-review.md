# Week 2 interview review

Answer each in 30 seconds out loud. Full answers are in each class's `interview-questions.md`.

## Processes and systemd ([Class 06](../02-linux/class-06-processes-and-systemd/interview-questions.md))

1. `kill` vs `kill -9`?
2. `systemctl start` vs `enable`?
3. A service will not start. How do you troubleshoot?
4. Load average is 12 on a 4-core server but CPU is low. Why?

## Logs and troubleshooting ([Class 07](../02-linux/class-07-logs-and-troubleshooting/interview-questions.md))

5. Where are logs on a Linux server?
6. What does `status=203/EXEC` mean?
7. A service says "Permission denied" but works when you run it by hand. Why?
8. The disk filled up overnight. What do you do?

## Bash basics 1 ([Class 08](../03-scripting/class-08-bash-basics-1/interview-questions.md))

9. What does `set -euo pipefail` do?
10. Why quote variables?
11. A script fails with `bad interpreter`. Why?
12. A CI step shows green but the script failed halfway. What do you check?

## Bash basics 2 ([Class 09](../03-scripting/class-09-bash-basics-2/interview-questions.md))

13. Why does a cron job fail when the command works by hand?
14. How do you stop a job from running twice at once?
15. Your nightly backup has not produced a file for a week. Where do you look?

## Server health script ([Class 10](../03-scripting/class-10-week2-mini-project/interview-questions.md))

16. Your health check says OK but users report the site is down. Why?
17. How do you alert on a failing check?

## Self-score

| Score | Next step |
|-------|-----------|
| 14 to 17 answered clearly | Move on to Week 3 |
| 9 to 13 | Redo the practice tasks for the weak classes |
| Below 9 | Repeat the POCs, then retry |
