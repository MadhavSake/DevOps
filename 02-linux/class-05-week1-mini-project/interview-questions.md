# Interview questions: Class 05 (Linux troubleshooting review)

## 🟢 Basic

<details>
<summary>1. How do you check how much disk space is free?</summary>

`df -h` shows free and used space per filesystem. `du -sh <dir>` shows the size of a folder.
</details>

<details>
<summary>2. How do you see who is logged in and which users exist?</summary>

`who` or `w` for logged-in users, and `cat /etc/passwd` or `getent passwd` for accounts.
</details>

<details>
<summary>3. How do you find the kernel version and OS?</summary>

`uname -r` for the kernel and `cat /etc/os-release` for the distribution.
</details>

## 🟡 Practical

<details>
<summary>4. How do you find files that anyone can write to?</summary>

`find <dir> -type f -perm -o+w`. Use `-perm -0002` as an alternative.
</details>

<details>
<summary>5. How do you find files modified in the last day?</summary>

`find <dir> -type f -mtime -1`. Use `-mmin -60` for the last hour.
</details>

<details>
<summary>6. How do you list accounts that can log in?</summary>

`grep -E "/bin/(bash|sh|zsh)$" /etc/passwd | cut -d: -f1`. Accounts with `/usr/sbin/nologin` or `/bin/false` cannot log in interactively.
</details>

<details>
<summary>7. How do you save both output and errors of a command to one file?</summary>

`cmd > out.txt 2>&1`, or `cmd &> out.txt` in bash.
</details>

## 🔴 Scenario

<details>
<summary>8. You join a new team and get access to an unknown server. What do you check first?</summary>

Confirm where you are (`hostname`, `whoami`, `uname -a`). Check resource health (`uptime`, `free -h`, `df -h`). Check what is running and listening (`ps aux`, `ss -tulpn`). Check recent logs (`journalctl -p err -n 50`). Look at users and sudo access. Do not change anything until you understand what is running.

**Interviewer looks for:** read-only investigation first.
</details>

<details>
<summary>9. You find a user other than root with UID 0. What does it mean and what do you do?</summary>

It has root-level power and may be a backdoor or a misconfiguration. Treat it as a security incident: preserve evidence (logs, `last`, shell history), notify the security team, lock the account, check for other changes, and review how access was gained before cleanup.

**Interviewer looks for:** incident handling, not just deleting the user.
</details>

<details>
<summary>10. A teammate asks you to run `chmod -R 777 /` to fix a permission error. What do you say?</summary>

Never do it. It removes access control on the entire system, can break services such as SSH and sudo, and creates a major security hole. Instead, find the specific user, group, and path involved, and grant the minimum access needed.

**Interviewer looks for:** a clear refusal with a safe alternative.
</details>
