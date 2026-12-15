# Class 06: Processes and systemd

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 03 and 04

Every running program is a process, and on modern Linux servers `systemd` starts and supervises the services. This class shows how to see, control, and run services.

## 1. What is a process?

- A **process** is a running program. It has a **PID** (process ID) and a **parent** (PPID).
- PID 1 is the first process. On Ubuntu it is `systemd`, which starts everything else.
- A process runs as a user and uses CPU, memory, and open files.

| Command | Use |
|---------|-----|
| `ps aux` | All processes with user, CPU, and memory |
| `ps -ef --forest` | Processes as a tree (parent and child) |
| `pgrep -a nginx` | Find PIDs by name |
| `top` (or `htop`) | Live view. `q` to quit, `P` sort by CPU, `M` sort by memory |
| `uptime` | Load average for 1, 5, and 15 minutes |
| `free -h` | Memory and swap |
| `nproc` | Number of CPU cores |

**Load average rule of thumb:** compare it with the core count. On a 4-core machine, a load of 4 is fully busy, and a load well above 4 means processes are waiting.

## 2. Signals and kill

`kill` does not always kill. It sends a **signal**.

| Signal | Number | Meaning |
|--------|--------|---------|
| SIGTERM | 15 | "Please stop." The process can clean up. Default for `kill`. |
| SIGKILL | 9 | Stopped immediately by the kernel. No cleanup. Last resort. |
| SIGHUP | 1 | Often means "reload your config" |
| SIGINT | 2 | What Ctrl+C sends |

```bash
kill 1234          # SIGTERM, ask politely
kill -9 1234       # SIGKILL, only if it ignores SIGTERM
pkill -f myscript  # signal by name pattern
```

Always try SIGTERM first. SIGKILL can leave temporary files and corrupt data.

## 3. Foreground and background

| Command | Meaning |
|---------|---------|
| `cmd &` | Run in the background |
| `jobs`, `fg`, `bg` | List, bring to front, resume in background |
| Ctrl+Z | Pause the foreground job |
| `nohup cmd &` | Keep running after you close the terminal |

For anything that must stay running, use a service (next section), not `nohup`.

## 4. systemd and services

A **service** is a process managed by systemd: it starts at boot, restarts on failure, and writes logs to the journal.

| Command | Use |
|---------|-----|
| `systemctl status ssh` | State, recent logs, PID |
| `sudo systemctl start / stop / restart ssh` | Control now |
| `sudo systemctl enable ssh` | Start at boot (`enable --now` does both) |
| `sudo systemctl disable ssh` | Do not start at boot |
| `systemctl is-active ssh` | Prints `active` or `inactive` |
| `systemctl --failed` | List failed units |
| `journalctl -u ssh -n 50` | Last 50 log lines of a service |
| `sudo systemctl daemon-reload` | Re-read unit files after editing |

## 5. A unit file

```ini
[Unit]
Description=Heartbeat demo service
After=network.target

[Service]
ExecStart=/opt/heartbeat/heartbeat.sh
Restart=on-failure
RestartSec=2
User=nobody

[Install]
WantedBy=multi-user.target
```

| Section | Purpose |
|---------|---------|
| `[Unit]` | Description and ordering |
| `[Service]` | What to run, as which user, restart behavior |
| `[Install]` | When to start (`multi-user.target` = normal boot) |

Unit files live in `/etc/systemd/system/`.

## 6. systemd in WSL

New Ubuntu installs from `wsl --install` usually have systemd on. Check:

```bash
ps -p 1 -o comm=      # prints systemd if enabled
```

If it prints `init`, enable it:

```bash
echo -e "[boot]\nsystemd=true" | sudo tee /etc/wsl.conf
```

Then run `wsl --shutdown` in PowerShell and open Ubuntu again.

## Real projects

- Checking whether a service is running and restarting it
- Finding the process that eats CPU or memory during an incident
- Running an app as a systemd service with auto-restart on a VM or EC2 instance
- Understanding what Kubernetes restarts and why (`CrashLoopBackOff` is the same idea)

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `kill -9` first | Try SIGTERM, then SIGKILL |
| Edited a unit file, nothing changed | Run `sudo systemctl daemon-reload` |
| Service works by hand but fails in systemd | systemd has a minimal environment. Use absolute paths and set `User=` and `Environment=` |
| `enable` without `start` | `enable` only affects boot. Use `enable --now` |
| `nohup` for production services | Use a unit with `Restart=` |

## Recap

- `ps`, `top`, `free`, and `uptime` show what the machine is doing.
- `kill` sends signals. SIGTERM first, SIGKILL last.
- systemd runs services. `systemctl` controls them and `journalctl` shows their logs.
- A unit file has `[Unit]`, `[Service]`, and `[Install]`.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
