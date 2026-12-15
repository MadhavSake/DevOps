# Class 05: Week 1 Mini Project (Server Audit)

**Time:** 60 min (10 revision, 40 project, 10 interview)
**Prerequisites:** Classes 01 to 04

Friday is for putting the week together. You will audit a Linux system and write a short report using only the commands you learned this week.

## 1. Week 1 revision

| Class | You should be able to |
|-------|-----------------------|
| 01 | Explain DevOps, the lifecycle, CI vs CD, and name 2027 roles |
| 02 | Open Ubuntu, run Docker, and confirm your AWS identity |
| 03 | Navigate, search logs, use pipes and redirects, check disk usage |
| 04 | Read and set permissions, manage users and groups |

Quick check (answer out loud):

1. What does `grep ERROR app.log | wc -l` do?
2. What does `chmod 750` mean?
3. Which AWS identity should you never use for labs?

## 2. The project

You are the new engineer on a server. Your manager asks for a basic audit. Produce `audit-report.txt` that answers:

1. System info: OS, kernel, hostname, uptime
2. Disk: usage per filesystem and the five biggest folders under `/var`
3. Users: accounts with a login shell, and members of the `sudo` group
4. Permissions: world-writable files in your project folder, and any private-key-looking files with loose permissions
5. Logs: count of ERROR lines in the sample app log and top service by errors
6. Findings and recommendations (written by you, in 3 to 5 bullets)

Step-by-step instructions are in the [POC](poc/README.md).

## 3. What a good audit looks like

- Every number comes from a command, and the command is shown in the report.
- Findings are specific ("`/tmp/key.pem` has mode 644, should be 600"), not vague.
- Recommendations are safe: they say what to change and what to verify afterward.

## Recap

- Commands you know now already cover a basic audit.
- Next week: processes, systemd, logs, and Bash scripting, so you can automate what you did by hand.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
