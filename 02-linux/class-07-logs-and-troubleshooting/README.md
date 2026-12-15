# Class 07: Logs and Troubleshooting

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 03, 04, and 06

Most DevOps work is finding out why something is broken. This class gives you a method and the tools to read logs, check resources, and fix a failing service.

## 1. Where logs live

| Place | What is in it |
|-------|---------------|
| `journalctl` | systemd journal: services, boot, kernel |
| `/var/log/syslog` | General system messages (Ubuntu) |
| `/var/log/auth.log` | Logins, `sudo`, SSH |
| `/var/log/dpkg.log`, `/var/log/apt/` | Package installs |
| `/var/log/<app>/` | Application logs (nginx, mysql, and so on) |
| `dmesg` | Kernel messages (hardware, out-of-memory kills) |

Containers and Kubernetes also write to stdout. You will read those with `docker logs` and `kubectl logs` in later weeks.

## 2. journalctl

```bash
journalctl -u ssh -n 50 --no-pager          # last 50 lines of a service
journalctl -u ssh -f                        # follow live
journalctl -p err -b                        # errors since boot
journalctl --since "10 min ago"             # recent window
journalctl --since "2027-01-15 10:00" --until "2027-01-15 10:30"
```

## 3. Log levels

From most to least severe: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`. Application logs usually use `ERROR`, `WARN`, `INFO`, `DEBUG`. Filter by level to cut noise.

## 4. Log rotation

Logs grow forever unless rotated. `logrotate` renames, compresses, and deletes old logs on a schedule. Config lives in `/etc/logrotate.conf` and `/etc/logrotate.d/`. A full disk caused by logs is a classic incident.

## 5. A troubleshooting method

Use the same steps every time:

1. **Define the symptom.** What exactly fails, since when, for whom?
2. **Check the basics.** Is it running? Is the machine healthy?
3. **Read the logs** around the time it failed.
4. **Check what changed.** Deployments, configs, permissions, certificates.
5. **Form one hypothesis and test it.** Change one thing at a time.
6. **Fix, then verify.**
7. **Prevent.** Add an alert, a test, or documentation.

## 6. The first-five-minutes checklist

| Question | Command |
|----------|---------|
| Is the service up? | `systemctl status <svc>` |
| Why did it fail? | `journalctl -u <svc> -n 50` |
| CPU and load? | `uptime`, `top` |
| Memory? | `free -h` |
| Disk? | `df -h` |
| Is it listening? | `ss -tulpn` |
| Does it answer? | `curl -I http://localhost:8080` |
| Recent kernel problems (for example out of memory)? | `dmesg -T \| tail` |

## 7. Common causes of a service that will not start

| Cause | Sign in the logs |
|-------|------------------|
| Missing config or file | `No such file or directory` |
| Wrong permissions | `Permission denied` |
| Port already in use | `Address already in use` |
| Wrong user or path in unit file | `status=203/EXEC` |
| Out of memory | `Killed`, `oom-kill` in `dmesg` |
| Dependency down | `Connection refused` |

## Real projects

- Reading `journalctl` after a failed deployment
- Tracing an incident from an alert to a log line
- Pod and container logs in Kubernetes use the same habits
- Postmortems cite exact log lines and timestamps

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Changing several things at once | Change one thing, then test |
| Restarting before reading logs | You lose the evidence. Read first |
| Looking at the wrong time window | Use `--since` around the failure |
| Fixing the symptom only | Find the cause and add prevention |

## Recap

- Logs are in `journalctl`, `/var/log`, and `dmesg`.
- Use a fixed method: symptom, basics, logs, changes, hypothesis, fix, verify.
- Most startup failures are config, permission, port, or path problems.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
