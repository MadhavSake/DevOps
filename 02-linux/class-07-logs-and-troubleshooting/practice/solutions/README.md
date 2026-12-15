# Solutions: Class 07

**1.** `journalctl -u ssh -n 20 --no-pager`

**2.** `journalctl -p err -b --no-pager`

**3.** `journalctl --since "15 min ago" --no-pager`

**4.** `/var/log/auth.log` (or `journalctl -u ssh` plus `journalctl _COMM=sudo`).

**5.** Lines such as `Stopping cron.service`, `Stopped cron.service`, `Started cron.service`. Each shows the time and the unit.

**6.**
```bash
sudo ss -tulpn | grep :22
```
`Netid` is tcp or udp, `State` is LISTEN, `Local Address:Port` shows where it listens, and `Process` shows the program and PID.

**7.** `journalctl -u ssh --since today --no-pager | grep -c Failed`

**8.** Example:
```
Symptom: users get 502 from the load balancer since 10:05, right after the deploy
What I checked first: pods/service status, the load balancer target health
Evidence: backend log "connection refused to :8080" at 10:05:12
Hypothesis: the new version listens on a different port
Change made: set the container port back to 8080
Result: targets healthy, 502 stopped
Prevention: add a readiness probe and a smoke test in the pipeline
```

**9.** The second process fails with `OSError: [Errno 98] Address already in use`. Start it on a different port, for example `python3 -m http.server 8081`.

**10.** `status=217/USER` and a message like `Failed to determine user credentials: No such process`. Fix the user name.

**11.**
```bash
tail -f app.log | grep --line-buffered ERROR >> errors-seen.txt
```
Test with `echo "ERROR test" >> app.log` from another terminal.

**12.** `journalctl --disk-usage`. Reduce with `sudo journalctl --vacuum-time=7d` or `--vacuum-size=200M`, and set `SystemMaxUse=` in `/etc/systemd/journald.conf` to cap it permanently.
