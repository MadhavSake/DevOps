# Interview questions: Class 10 (Week 2 review)

## 🟢 Basic

<details>
<summary>1. Why do monitoring scripts return exit codes?</summary>

Schedulers, CI jobs, and monitoring systems use the exit code to decide whether a run passed. 0 means healthy, and a non-zero value triggers an alert or fails the pipeline.
</details>

<details>
<summary>2. How do you read the memory usage of a Linux server?</summary>

`free -h` shows total, used, and available memory. Look at **available**, not just free, because Linux uses spare memory for the file cache.
</details>

<details>
<summary>3. How do you list services that failed to start?</summary>

`systemctl --failed`.
</details>

## 🟡 Practical

<details>
<summary>4. How do you make a script's limits configurable without editing it?</summary>

Read environment variables with defaults: `DISK_LIMIT="${DISK_LIMIT:-80}"`, then run `DISK_LIMIT=90 ./script.sh`. Keep configuration at the top of the script.
</details>

<details>
<summary>5. What is the difference between cron and a systemd timer?</summary>

cron is simple, universal, and uses one line per job. A systemd timer pairs with a service unit, writes logs to the journal, supports dependencies and randomized delays, and shows up in `systemctl list-timers`. Both run jobs on a schedule.
</details>

<details>
<summary>6. How do you find the top CPU consumers right now?</summary>

`ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head`, or `top` and sort by CPU.
</details>

## 🔴 Scenario

<details>
<summary>7. Your health check shows "OK" but users report the site is down. What is wrong?</summary>

The check measures the machine (disk, memory, load), not the user experience. Add checks that act like a user, such as an HTTP request to the real endpoint and its status code, a check on the dependency (database), and latency. Use synthetic checks and monitoring from outside the server.

**Interviewer looks for:** that you distinguish host health from service health.
</details>

<details>
<summary>8. A health script causes load on the server because it runs every second. How do you fix it?</summary>

Reduce the frequency to what the alert needs (for example every minute), make checks cheap, avoid heavy commands, add a lock to stop overlap, and use a proper monitoring agent for high-frequency metrics.
</details>

<details>
<summary>9. How would you alert on a failing check?</summary>

Send the failure to something that notifies people: on a plain server, a cron job that sends mail or calls a webhook (Slack). In AWS, publish a custom metric or log line and create a CloudWatch alarm that notifies SNS. Alert on symptoms users care about, and avoid noisy alerts that nobody reads.

**Interviewer looks for:** a path from check to notification, and awareness of alert fatigue.
</details>

<details>
<summary>10. How would you test a health script before relying on it?</summary>

Run it in a healthy state and expect exit 0. Force each failure (lower limits, stop a service, fill a test disk) and expect exit 1 and a clear message. Run it from cron to verify the environment, and read the log to confirm every check is written.

**Interviewer looks for:** testing the failure path, not only the happy path.
</details>
