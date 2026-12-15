# Practice: Class 05

## 🟢 Easy

1. Add a section to your report that shows memory (`free -h`) and CPU count (`nproc`).
2. Add the date and your username to the report header.

## 🟡 Medium

3. Add a section listing the five largest files under your home folder.
4. Add a section listing files modified in the last 24 hours under `/var/log` (permission errors sent to `/dev/null`).
5. Add a check for users with UID 0 other than root: `awk -F: '$3 == 0 {print $1}' /etc/passwd`.

## 🔴 Hard

6. Break-and-fix: you hand your report to a teammate and they say "I cannot tell which command produced which section". Improve the format so every section shows the command and the time it ran.
7. Turn the whole audit into a single `.sh` script (a preview of Week 2). It must stop if a command fails, and it must not delete anything.
8. Scenario write-up: using your findings, write a short (5 line) message to a manager about the biggest risk and the recommended fix.

## Self-check

- Every claim in my report comes from a command.
- I did not use `chmod 777` to fix anything.
- I can explain each finding to a non-technical person.

Solutions: [solutions/README.md](solutions/README.md)
