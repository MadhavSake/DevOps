# Interview questions: Class 07 (Logs and troubleshooting)

## 🟢 Basic

<details>
<summary>1. Where do you look for logs on a Linux server?</summary>

`journalctl` for systemd services and the kernel, `/var/log` for system and application files (`syslog`, `auth.log`, app folders), and `dmesg` for kernel messages.
</details>

<details>
<summary>2. How do you see the last 50 log lines of a service and follow new ones?</summary>

`journalctl -u <service> -n 50` and `journalctl -u <service> -f`.
</details>

<details>
<summary>3. What is log rotation and why does it matter?</summary>

Rotation renames, compresses, and removes old log files on a schedule (`logrotate`). Without it, logs fill the disk and can take the server down.
</details>

<details>
<summary>4. Name the common log levels from most to least severe.</summary>

Emergency, alert, critical, error, warning, notice, info, debug. Application logs usually use ERROR, WARN, INFO, DEBUG.
</details>

## 🟡 Practical

<details>
<summary>5. How do you show only errors since the last boot?</summary>

`journalctl -p err -b`.
</details>

<details>
<summary>6. How do you find which process is using a port?</summary>

`sudo ss -tulpn | grep :<port>` or `sudo lsof -i :<port>`.
</details>

<details>
<summary>7. What does `status=203/EXEC` mean in `systemctl status`?</summary>

systemd could not execute the command in `ExecStart`. Typical causes are a wrong path, a missing execute bit, a bad shebang line, or the service user not having access to the file.
</details>

## 🔴 Scenario

<details>
<summary>8. Walk me through how you troubleshoot a service that is down.</summary>

Define the symptom and the time it started. Check the service state (`systemctl status`), then read logs around that time (`journalctl -u`). Check machine health (CPU, memory, disk, ports). Ask what changed (deploy, config, permissions, certificates). Form one hypothesis, change one thing, and test. Verify the fix, then add an alert or test to prevent a repeat.

**Interviewer looks for:** a method, evidence before action, and prevention.
</details>

<details>
<summary>9. A service shows "Permission denied" in its logs but works when you run it by hand. Why?</summary>

By hand it runs as your user, but systemd runs it as the `User=` in the unit file, with a minimal environment. That user may not have access to the file, directory, or port. Check ownership and permissions along the whole path, the unit's `User=`, and any `ProtectSystem` or similar hardening options.

**Interviewer looks for:** awareness that services run under a different identity.
</details>

<details>
<summary>10. The disk filled up overnight. What do you check and what do you do?</summary>

`df -h` to find the full filesystem, then `du -sh` to drill down, with logs as the first suspect (`journalctl --disk-usage`, `/var/log`). Check for deleted-but-open files with `lsof +L1`. Free space safely (rotate or vacuum logs, clean caches), find what grew, and add log rotation limits and a disk alert.

**Interviewer looks for:** safe cleanup and a prevention step.
</details>
