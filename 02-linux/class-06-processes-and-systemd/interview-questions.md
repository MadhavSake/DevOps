# Interview questions: Class 06 (Processes and systemd)

## 🟢 Basic

<details>
<summary>1. What is a process, and what is a PID?</summary>

A process is a running program. The PID is its unique ID. Each process also has a parent PID. PID 1 is the init system, which is `systemd` on Ubuntu.
</details>

<details>
<summary>2. What is the difference between `kill` and `kill -9`?</summary>

`kill` sends SIGTERM (15), which lets the process clean up and exit. `kill -9` sends SIGKILL, which stops the process immediately with no cleanup. Use SIGTERM first.

**Interviewer looks for:** that you know the order and the reason.
</details>

<details>
<summary>3. What does systemd do?</summary>

It starts the system, runs and supervises services, restarts them on failure, and collects their logs in the journal. You control it with `systemctl` and read logs with `journalctl`.
</details>

<details>
<summary>4. What is the difference between `systemctl start` and `systemctl enable`?</summary>

`start` runs the service now. `enable` makes it start at boot. `enable --now` does both.
</details>

## 🟡 Practical

<details>
<summary>5. How do you find which process uses the most memory?</summary>

`ps aux --sort=-%mem | head`, or `top` and press `M`.
</details>

<details>
<summary>6. How do you read the load average?</summary>

`uptime` shows the average number of runnable or waiting processes over 1, 5, and 15 minutes. Compare it with the core count from `nproc`. A load above the core count means work is queueing.
</details>

<details>
<summary>7. What are the three sections of a systemd unit file?</summary>

`[Unit]` for description and ordering, `[Service]` for how to run it (`ExecStart`, `User`, `Restart`), and `[Install]` for when it starts (`WantedBy=multi-user.target`).
</details>

## 🔴 Scenario

<details>
<summary>8. A service will not start. How do you troubleshoot?</summary>

Run `systemctl status <service>` to see the state and exit code. Run `journalctl -u <service> -n 50` for the error. Check the unit file path and `ExecStart`, the user and permissions, config files, and ports in use (`ss -tulpn`). After editing the unit, run `daemon-reload`. Verify with `status`.

**Interviewer looks for:** status, then logs, then permissions and config, in that order.
</details>

<details>
<summary>9. A process ignores `kill`. What do you do?</summary>

Confirm with `ps` that it is still running and check its state. If it is in `D` (uninterruptible I/O) state, even SIGKILL waits until the I/O completes, so look at the disk or network issue. Otherwise send `kill -9` after giving SIGTERM time to work, then find out why it ignores SIGTERM and fix it.

**Interviewer looks for:** knowledge that `D` state cannot be killed.
</details>

<details>
<summary>10. The load average is 12 on a 4-core server but CPU usage is low. What could be wrong?</summary>

Processes are waiting, probably on disk or network I/O. Check `top` (the `wa` value), `vmstat 1 5`, `iostat -x`, and stuck mounts. Also look for processes in `D` state.

**Interviewer looks for:** that load is not the same as CPU usage.
</details>
