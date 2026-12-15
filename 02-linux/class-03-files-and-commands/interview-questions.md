# Interview questions: Class 03 (Linux files and commands)

## 🟢 Basic

<details>
<summary>1. What is the difference between an absolute and a relative path?</summary>

An absolute path starts at `/` and points to the same place from anywhere (`/etc/hosts`). A relative path starts from the current directory (`../logs`) and depends on where you are.
</details>

<details>
<summary>2. What are `/etc`, `/var/log`, and `/tmp` used for?</summary>

`/etc` holds configuration files, `/var/log` holds log files, and `/tmp` holds temporary files that may be cleared on reboot.
</details>

<details>
<summary>3. What is the difference between `>` and `>>`?</summary>

`>` writes output to a file and replaces its contents. `>>` appends to the end of the file.
</details>

<details>
<summary>4. What does a pipe do?</summary>

It sends the standard output of one command as the input of the next, so you can chain small tools, for example `grep ERROR app.log | wc -l`.
</details>

## 🟡 Practical

<details>
<summary>5. When would you use `grep` and when `find`?</summary>

`grep` searches inside file contents. `find` searches for files by name, size, type, or time. They are often combined: `find /var/log -name "*.log" | xargs grep ERROR`.
</details>

<details>
<summary>6. How do you count the ERROR lines in a log file?</summary>

`grep -c ERROR app.log`, or `grep ERROR app.log | wc -l`.
</details>

<details>
<summary>7. How do you find the five largest folders under `/var`?</summary>

`du -sh /var/* 2>/dev/null | sort -h | tail -n 5`.
</details>

## 🔴 Scenario

<details>
<summary>8. A server's disk is 95 percent full. How do you find the cause?</summary>

Run `df -h` to see which filesystem is full. Use `du -sh /* | sort -h` and drill into the largest directory. Look for big or old logs, core dumps, caches, and container layers. Use `find / -xdev -type f -size +500M` for large files. Also check deleted files held open by processes with `lsof +L1`. Fix by rotating or compressing logs, cleaning caches, or expanding the volume, and add disk alerts.

**Interviewer looks for:** a systematic approach and care before deleting.
</details>

<details>
<summary>9. How do you watch a log live and show only errors?</summary>

`tail -f app.log | grep --line-buffered ERROR`.
</details>

<details>
<summary>10. Why is `rm -rf $DIR/*` dangerous in a script?</summary>

If `$DIR` is empty or unset, the command becomes `rm -rf /*`. Use `set -u` so unset variables cause an error, check the variable before the delete, and use `${DIR:?}` to fail if it is empty.

**Interviewer looks for:** defensive scripting habits.
</details>
