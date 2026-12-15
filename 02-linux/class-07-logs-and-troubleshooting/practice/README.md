# Practice: Class 07

## 🟢 Easy

1. Show the last 20 lines of the journal for the `ssh` (or `cron`) service.
2. Show only error-level messages since the last boot.
3. Show journal entries from the last 15 minutes.
4. Which file would you read for logins and `sudo` usage?

## 🟡 Medium

5. Stop and start `cron` while following its logs with `journalctl -u cron -f` in a second terminal. Describe the lines that appear.
6. Find which process is listening on port 22 (or any port) using `ss -tulpn`. Explain each column you use.
7. Write a one-line command that counts how many journal lines from `ssh` today contain the word `Failed`.
8. Fill in the troubleshooting template for a made-up case: "the app returns 502 after a deployment".

## 🔴 Hard

9. Break-and-fix 3: start a second listener on the same port as the first one (for example two `python3 -m http.server 8080`). Read the error, and fix it by using a different port.
10. Break-and-fix 4: in `webapp.service`, change `User=nobody` to `User=doesnotexist`. Reload and start. Find the status code and message that tell you the cause.
11. Write a tiny script that tails a log file and prints a line to a file every time it sees `ERROR` (use `tail -f | grep --line-buffered`). Test it by appending lines.
12. Scenario: the disk is 100 percent full and `journalctl` itself is large. Find out how big the journal is (`journalctl --disk-usage`) and list two safe ways to reduce it.

## Self-check

- I follow a method instead of guessing.
- I read logs before restarting anything.
- I can name three common startup failure causes and the log line for each.

Solutions: [solutions/README.md](solutions/README.md)
