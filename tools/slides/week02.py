"""Builds the five Week 2 slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gifs  # noqa: E402
import week01 as w1  # noqa: E402
from deck import Deck, NAVY, BLUE, MUTED, TEXT  # noqa: E402
from week01 import GREEN, ORANGE, RED, interview, gif_path, out  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

PANEL = RGBColor(0xEE, 0xF2, 0xF8)


# ------------------------------------------------------------- diagrams
def diagram_process_tree(d):
    s = d.canvas("A process tree")
    d.box(s, 5.15, 1.65, 3.0, 0.85, "systemd (PID 1)", NAVY, size=22)
    kids = [("sshd", "remote logins"), ("cron", "scheduled jobs"),
            ("your service", "systemd runs it"), ("bash", "your shell")]
    w, gap = 2.4, 0.5
    total = len(kids) * w + (len(kids) - 1) * gap
    x0 = (13.333 - total) / 2
    for i, (name, desc) in enumerate(kids):
        x = x0 + i * (w + gap)
        d.arrow(s, 6.65, 2.5, x + w / 2, 3.4, MUTED, 2, head=False)
        d.box(s, x, 3.4, w, 0.85, name, BLUE, size=22)
        d.label(s, x, 4.3, w, 0.4, desc, 16)
    d.arrow(s, x0 + 3 * (w + gap) + w / 2, 4.75, x0 + 3 * (w + gap) + w / 2, 5.3, MUTED, 2, head=False)
    d.box(s, x0 + 3 * (w + gap), 5.3, w, 0.85, "sleep 600", GREEN, size=22)
    d.label(s, 0.7, 6.3, 11.9, 0.5, "Every process has a PID and a parent. Stop the parent and its children can be affected.", 18)


def diagram_method(d):
    s = d.canvas("A troubleshooting method")
    steps = [("1. Symptom", "what, since when,\nfor whom?"), ("2. Basics", "is it running?\nhealthy host?"),
             ("3. Logs", "read the window\naround the failure"), ("4. Changes", "deploy, config,\npermissions")]
    steps2 = [("5. Hypothesis", "one idea,\none change"), ("6. Fix + verify", "prove it works"),
              ("7. Prevent", "alert, test,\nnotes")]
    w, gap = 2.5, 0.65
    x = 0.9
    for i, (t, sub) in enumerate(steps):
        d.box(s, x, 1.8, w, 0.95, t, BLUE, size=20)
        d.label(s, x, 2.8, w, 0.8, sub, 16)
        if i < 3:
            d.arrow(s, x + w, 2.27, x + w + gap, 2.27, MUTED, 3)
        x += w + gap
    x = 0.9 + (w + gap)
    d.arrow(s, 11.2, 3.0, 11.2, 3.9, MUTED, 3)
    d.arrow(s, 11.2, 3.9, 2.3, 3.9, MUTED, 3, head=False)
    d.arrow(s, 2.3, 3.9, 2.3, 4.35, MUTED, 3)
    colors = [NAVY, NAVY, GREEN]
    for i, (t, sub) in enumerate(steps2):
        d.box(s, 0.9 + i * (w + gap), 4.4, w, 0.95, t, colors[i], size=20)
        d.label(s, 0.9 + i * (w + gap), 5.4, w, 0.8, sub, 16)
        if i < 2:
            d.arrow(s, 0.9 + i * (w + gap) + w, 4.87, 0.9 + (i + 1) * (w + gap), 4.87, MUTED, 3)
    d.label(s, 0.7, 6.3, 11.9, 0.5, "Read logs before you restart. Change one thing at a time.", 18)


def diagram_cron(d):
    s = d.canvas("cron: five fields, then the command")
    fields = [("*/5", "minute\n0-59"), ("*", "hour\n0-23"), ("*", "day of month\n1-31"),
              ("*", "month\n1-12"), ("*", "day of week\n0-7")]
    x = 0.9
    for i, (val, name) in enumerate(fields):
        d.box(s, x, 1.9, 1.9, 1.0, val, BLUE, size=36)
        d.label(s, x - 0.1, 3.0, 2.1, 0.8, name, 16)
        x += 2.1
    d.box(s, 11.4, 1.9, 1.3, 1.0, "cmd", NAVY, size=24)
    d.label(s, 0.9, 4.1, 11.8, 0.4, "Examples", 20, NAVY, True, align=PP_ALIGN.LEFT)
    ex = [("*/5 * * * *", "every 5 minutes"), ("0 2 * * *", "every day at 02:00"),
          ("30 18 * * 1-5", "weekdays at 18:30"), ("0 3 1 * *", "1st of the month at 03:00")]
    for i, (cron, meaning) in enumerate(ex):
        d.box(s, 0.9, 4.65 + i * 0.5, 3.0, 0.42, cron, PANEL, TEXT, size=16)
        d.label(s, 4.1, 4.65 + i * 0.5, 6, 0.42, meaning, 16, TEXT, align=PP_ALIGN.LEFT)


def diagram_monitor(d):
    s = d.canvas("From a check to an alert")
    d.box(s, 0.9, 2.1, 2.4, 1.1, "cron\nevery 5 min", NAVY, size=20)
    d.box(s, 4.2, 2.1, 2.8, 1.1, "health-check.sh", BLUE, size=22)
    d.box(s, 8.0, 1.6, 2.6, 0.9, "log file", PANEL, TEXT, size=20)
    d.box(s, 8.0, 2.8, 2.6, 0.9, "exit code", PANEL, TEXT, size=20)
    d.arrow(s, 3.3, 2.65, 4.2, 2.65, MUTED, 4)
    d.arrow(s, 7.0, 2.4, 8.0, 2.05, MUTED, 3)
    d.arrow(s, 7.0, 2.9, 8.0, 3.25, MUTED, 3)
    d.arrow(s, 10.6, 3.25, 11.4, 3.25, ORANGE, 3)
    d.box(s, 11.4, 2.8, 1.5, 0.9, "alert", RED, size=20)
    d.label(s, 0.9, 4.1, 11.8, 0.5, "exit 0 = healthy, exit 1 = problem", 22, NAVY, True)
    d.label(s, 0.9, 4.8, 11.8, 1.4, "Later weeks: the same pattern becomes Kubernetes probes,\n"
            "CI job status, and CloudWatch alarms.", 20, TEXT)


# --------------------------------------------------------------------- 06
def class06():
    d = Deck("Class 06: Processes and systemd")
    d.title_slide("Processes and systemd", "See what runs, stop it safely, and run your own service",
                  "Class 06  |  Week 2 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Find and read processes: ps, top, free, uptime",
        "Stop processes the right way: SIGTERM before SIGKILL",
        "Control services with systemctl, read logs with journalctl",
        "Write a unit file and watch systemd restart a crashed service (POC)",
    ])
    diagram_process_tree(d)
    d.table("Seeing processes", ["Command", "Use"], [
        ["ps aux", "All processes: user, CPU, memory"],
        ["ps -ef --forest", "Processes as a parent and child tree"],
        ["pgrep -a name", "Find PIDs by name"],
        ["top / htop", "Live view. P sorts by CPU, M by memory"],
        ["uptime, nproc", "Load average and CPU cores"],
        ["free -h", "Memory and swap"],
    ], [0.3, 0.7], size=20)
    d.bullets("Reading the load average", [
        "uptime shows load for the last 1, 5, and 15 minutes",
        "Compare it with the core count from nproc",
        ("4 cores, load 4: fully busy", ["Load well above 4: work is waiting in a queue"]),
        "High load with low CPU usually means processes wait on disk or network",
    ], size=24)
    d.table("Signals", ["Signal", "Number", "Meaning"], [
        ["SIGTERM", "15", "Please stop. The process can clean up. Default for kill"],
        ["SIGKILL", "9", "Stopped by the kernel. No cleanup. Last resort"],
        ["SIGHUP", "1", "Often means reload your config"],
        ["SIGINT", "2", "What Ctrl+C sends"],
    ], [0.18, 0.14, 0.68], size=22)
    d.picture("SIGTERM and SIGKILL (animated)",
              gif_path("02-linux/class-06-processes-and-systemd", "signals.gif"),
              "Press F5 (slideshow) to play. Always try SIGTERM first.")
    d.table("Foreground and background", ["Command", "Meaning"], [
        ["cmd &", "Run in the background"],
        ["jobs, fg, bg", "List, bring to front, resume in background"],
        ["Ctrl+Z", "Pause the foreground job"],
        ["nohup cmd &", "Keep running after the terminal closes"],
    ], [0.3, 0.7], size=22)
    d.table("systemctl and journalctl", ["Command", "Use"], [
        ["systemctl status ssh", "State, PID, recent logs"],
        ["sudo systemctl start | stop | restart ssh", "Control it now"],
        ["sudo systemctl enable --now ssh", "Start at boot and start now"],
        ["systemctl is-active ssh", "Prints active or inactive"],
        ["systemctl --failed", "List failed units"],
        ["journalctl -u ssh -n 50", "Last 50 log lines"],
        ["sudo systemctl daemon-reload", "After editing a unit file"],
    ], [0.5, 0.5], size=18)
    d.code("A unit file", """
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
""", "/etc/systemd/system/heartbeat.service", size=18)
    d.bullets("systemd in WSL", [
        "New Ubuntu installs usually have systemd on",
        "Check: ps -p 1 -o comm=   (should print systemd)",
        "If it prints init, add to /etc/wsl.conf: [boot] and systemd=true",
        "Then run wsl --shutdown in PowerShell and reopen Ubuntu",
    ], size=24)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["kill -9 first", "SIGTERM first, then SIGKILL"],
        ["Edited a unit, nothing changed", "sudo systemctl daemon-reload"],
        ["Works by hand, fails in systemd", "Absolute paths, correct User=, Environment="],
        ["enable without start", "Use enable --now"],
    ], [0.4, 0.6], size=22)
    d.code("POC: process control and a service", """
sleep 600 &                         # start, then find and stop it
pgrep -a sleep ; kill $(pgrep -f "sleep 600")

sudo cp heartbeat.sh /opt/heartbeat/ && sudo chmod 755 /opt/heartbeat/heartbeat.sh
sudo cp heartbeat.service /etc/systemd/system/ && sudo systemctl daemon-reload
sudo systemctl enable --now heartbeat
journalctl -u heartbeat -n 5 --no-pager

sudo pkill -9 -f heartbeat.sh ; sleep 4   # systemd restarts it
systemctl show heartbeat -p MainPID       # new PID
""", size=17)
    interview(d, [
        ["kill vs kill -9?", "SIGTERM lets the process clean up. SIGKILL stops it instantly with no cleanup"],
        ["A service will not start. Steps?", "systemctl status, journalctl -u, check path, user, permissions, port"],
        ["Load 12 on 4 cores, CPU low. Why?", "Processes wait on I/O. Check top wa, vmstat, D state"],
    ])
    d.bullets("Recap", [
        "ps, top, free, uptime show what the machine is doing",
        "SIGTERM first, SIGKILL last",
        "systemd runs services. systemctl controls them, journalctl shows logs",
        "Next class: logs and a troubleshooting method",
    ])
    return d.save(out("02-linux/class-06-processes-and-systemd/slides/class-06-processes-and-systemd.pptx"))


# --------------------------------------------------------------------- 07
def class07():
    d = Deck("Class 07: Logs and troubleshooting")
    d.title_slide("Logs and Troubleshooting", "A method for finding out why something is broken",
                  "Class 07  |  Week 2 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Know where Linux logs live",
        "Read logs with journalctl",
        "Follow a fixed troubleshooting method",
        "Fix two real faults in a failing service (POC)",
    ])
    d.table("Where logs live", ["Place", "What is in it"], [
        ["journalctl", "systemd journal: services, boot, kernel"],
        ["/var/log/syslog", "General system messages"],
        ["/var/log/auth.log", "Logins, sudo, SSH"],
        ["/var/log/<app>/", "Application logs"],
        ["dmesg", "Kernel messages, such as out-of-memory kills"],
    ], [0.3, 0.7], size=22)
    d.code("journalctl", """
journalctl -u ssh -n 50 --no-pager      # last 50 lines of a service
journalctl -u ssh -f                    # follow live
journalctl -p err -b                    # errors since boot
journalctl --since "10 min ago"         # a recent window
journalctl --since "2027-01-15 10:00" --until "2027-01-15 10:30"
""", size=20)
    d.bullets("Log levels and rotation", [
        "Severity from high to low: emerg, alert, crit, err, warning, notice, info, debug",
        "Apps usually use ERROR, WARN, INFO, DEBUG. Filter by level to cut noise",
        "logrotate renames, compresses, and deletes old logs on a schedule",
        "Without rotation, logs fill the disk. A classic incident",
    ], size=24)
    diagram_method(d)
    d.table("First five minutes checklist", ["Question", "Command"], [
        ["Is the service up?", "systemctl status <svc>"],
        ["Why did it fail?", "journalctl -u <svc> -n 50"],
        ["CPU and load?", "uptime, top"],
        ["Memory and disk?", "free -h, df -h"],
        ["Is it listening?", "ss -tulpn"],
        ["Does it answer?", "curl -I http://localhost:8080"],
        ["Kernel problems?", "dmesg -T | tail"],
    ], [0.4, 0.6], size=18)
    d.table("Why a service will not start", ["Cause", "Sign in the logs"], [
        ["Missing config or file", "No such file or directory"],
        ["Wrong permissions", "Permission denied"],
        ["Port already in use", "Address already in use"],
        ["Wrong path or user in the unit", "status=203/EXEC or 217/USER"],
        ["Out of memory", "Killed, oom-kill in dmesg"],
        ["Dependency down", "Connection refused"],
    ], [0.45, 0.55], size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Changing several things at once", "Change one thing, then test"],
        ["Restarting before reading logs", "You lose the evidence. Read first"],
        ["Looking at the wrong time window", "Use --since around the failure"],
        ["Fixing only the symptom", "Find the cause, add prevention"],
    ], [0.45, 0.55], size=22)
    d.code("POC: two faults, one service", """
sudo systemctl start webapp ; systemctl status webapp --no-pager
journalctl -u webapp -n 10 --no-pager
#  ERROR config file /etc/webapp/app.conf not found       -> create it

sudo systemctl start webapp
#  ERROR cannot read ... (permission denied)  (runs as nobody, file is 600)
ls -l /etc/webapp/app.conf
sudo chmod 644 /etc/webapp/app.conf ; sudo systemctl restart webapp
systemctl is-active webapp                                # active
""", size=17)
    interview(d, [
        ["Where do you look for logs?", "journalctl, /var/log, dmesg"],
        ["Permission denied in logs, works by hand. Why?", "systemd runs it as User=, a different identity with different access"],
        ["Disk full overnight. What do you do?", "df -h, du to drill down, vacuum logs safely, then add rotation limits and an alert"],
    ])
    d.bullets("Recap", [
        "Logs: journalctl, /var/log, dmesg",
        "Follow a method: symptom, basics, logs, changes, hypothesis, fix, prevent",
        "Most startup failures are config, permission, port, or path",
        "Next class: Bash basics",
    ])
    return d.save(out("02-linux/class-07-logs-and-troubleshooting/slides/class-07-logs-and-troubleshooting.pptx"))


# --------------------------------------------------------------------- 08
def class08():
    d = Deck("Class 08: Bash basics 1")
    d.title_slide("Bash Basics 1", "Variables, arguments, conditions, and exit codes",
                  "Class 08  |  Week 2 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Write and run a script",
        "Use variables, quoting, and command substitution",
        "Read arguments and exit codes",
        "Make decisions with if and test conditions",
        "Write three small scripts (POC)",
    ])
    d.code("Your first script", """
#!/usr/bin/env bash
echo "Hello, $(whoami)"
""", "Save as hello.sh, then run:", size=24)
    d.code("Run it", """
chmod +x hello.sh
./hello.sh
bash hello.sh        # also works without the x bit
""", "The first line (shebang) tells Linux which program runs the file.", size=24)
    d.code("Variables and quoting", """
name="web-1"                 # no spaces around =
echo "Server: $name"         # double quotes expand variables
echo 'Server: $name'         # single quotes print the text as is
today=$(date +%F)            # command substitution
echo "${name}_backup_$today"
""", "Always quote variables: \"$file\"", size=20)
    d.table("Arguments, input, and defaults", ["Syntax", "Meaning"], [
        ["$1, $2", "First and second argument"],
        ["$#", "Number of arguments"],
        ["\"$@\"", "All arguments, each kept as one word"],
        ["${VAR:-default}", "VAR, or default if unset"],
        ["${1:?message}", "Fail with a message if missing"],
        ["read -r answer", "Read a line from the keyboard"],
    ], [0.35, 0.65], size=20)
    d.code("Exit codes", """
ls /etc/hosts ; echo $?      # 0   success
ls /nope      ; echo $?      # 2   failure
exit 3                       # your script can return a code too
""", "0 means success. Anything else means failure. CI and cron read it.", size=22)
    d.code("Conditions", """
if [ -f "$file" ]; then
  echo "exists"
elif [ -d "$file" ]; then
  echo "it is a directory"
else
  echo "missing"
fi
""", "Spaces inside [ ] matter.", size=22)
    d.table("Test operators", ["Test", "True when"], [
        ["-f file, -d dir", "File or directory exists"],
        ["-r, -w, -x", "Readable, writable, executable"],
        ["-z \"$s\", -n \"$s\"", "String empty, string not empty"],
        ["\"$a\" = \"$b\"", "Strings equal"],
        ["$n -gt 5, -lt, -eq, -ne", "Number comparisons"],
    ], [0.4, 0.6], size=22)
    d.code("Combining and safe scripts", """
mkdir backup && echo "created"         # second runs only if the first succeeds
cd /missing || echo "cannot cd"        # second runs only if the first fails

set -euo pipefail    # -e stop on error, -u unset var is an error, pipefail
""", size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["name = \"x\" (spaces around =)", "name=\"x\""],
        ["Unquoted $var", "\"$var\""],
        ["[$a -eq 1] without spaces", "[ \"$a\" -eq 1 ]"],
        ["Windows line endings (CRLF)", "Keep LF. dos2unix script.sh"],
        ["rm -rf $DIR/* with empty DIR", "set -u and \"${DIR:?}\""],
    ], [0.5, 0.5], size=20)
    d.code("POC: three scripts", """
./greet.sh "Madhav Sake"            # arguments and defaults
./check-file.sh /etc/hosts ; echo $?   # 0
./check-file.sh /nope      ; echo $?   # 1
./check-file.sh            ; echo $?   # 2 (usage error)
./disk-check.sh 1          ; echo $?   # 1 (limit 1 percent: warns)
shellcheck *.sh                        # fix every warning
""", size=19)
    interview(d, [
        ["What does set -euo pipefail do?", "Stops on errors, unset variables are errors, pipes fail if any part fails"],
        ["Why quote variables?", "Prevents word splitting and wildcard expansion that can hit the wrong files"],
        ["bad interpreter on the server. Why?", "Windows CRLF line endings. Use dos2unix and keep LF in Git"],
    ])
    d.bullets("Recap", [
        "Shebang, chmod +x, then run. Start with set -euo pipefail",
        "Quote variables. Use $(...) for command output",
        "Exit code 0 is success. [ ] tests files, strings, numbers",
        "&& runs on success, || on failure",
        "Next class: loops, functions, and cron",
    ])
    return d.save(out("03-scripting/class-08-bash-basics-1/slides/class-08-bash-basics-1.pptx"))


# --------------------------------------------------------------------- 09
def class09():
    d = Deck("Class 09: Bash basics 2")
    d.title_slide("Bash Basics 2", "Loops, functions, arrays, and cron",
                  "Class 09  |  Week 2 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "Repeat work with for and while loops",
        "Organize code with functions and arrays",
        "Run scripts on a schedule with cron",
        "Check services in a loop and rotate backups (POC)",
    ])
    d.code("Loops", """
for server in web-1 web-2 db-1; do echo "Checking $server"; done

count=0
while [ "$count" -lt 3 ]; do
  echo "count=$count"; count=$((count + 1))
done

while IFS= read -r line; do echo "Line: $line"; done < servers.txt
""", "break leaves a loop, continue skips to the next item.", size=19)
    d.picture("A for loop over servers (animated)",
              gif_path("03-scripting/class-09-bash-basics-2", "loop.gif"),
              "Press F5 (slideshow) to play. One failing item sets the final exit code.")
    d.code("Arrays and functions", """
services=(ssh cron rsyslog)
echo "${services[0]}"            # first item
echo "${#services[@]}"           # number of items

log() { echo "$(date '+%F %T') $*"; }

check_disk() {
  local used
  used=$(df --output=pcent / | tail -n 1 | tr -dc '0-9')
  echo "$used"
}
log "disk is $(check_disk)% full"
""", size=19)
    d.code("case and a retry loop", """
case "$1" in
  start) echo "starting" ;;
  stop)  echo "stopping" ;;
  *)     echo "Usage: $0 {start|stop}" >&2; exit 2 ;;
esac

for attempt in 1 2 3; do
  if curl -fsS https://example.com >/dev/null; then break; fi
  echo "attempt $attempt failed"; sleep 2
done
""", size=19)
    diagram_cron(d)
    d.table("cron pitfalls", ["Pitfall", "Fix"], [
        ["Minimal environment", "Use absolute paths, set PATH in the script"],
        ["Output goes nowhere", ">> /path/job.log 2>&1"],
        ["Works by hand, not in cron", "Test with the same user and full paths"],
        ["Time zone surprises", "cron uses the server's time zone"],
        ["Job overlaps itself", "flock -n /tmp/job.lock script.sh"],
    ], [0.4, 0.6], size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["for f in $(ls)", "for f in * (works with spaces)"],
        ["= inside [ ] for numbers", "-eq, -lt, -gt"],
        ["Forgetting local", "Variables leak into the whole script"],
        ["No lock on slow jobs", "flock -n"],
    ], [0.45, 0.55], size=22)
    d.code("POC: services, backups, cron", """
./check-services.sh ssh cron ; echo $?              # 0 if both are active
for i in 1 2 3 4 5; do ./backup.sh data backups; sleep 1; done
ls backups                                         # only 3 newest remain

crontab -e
* * * * * /home/me/bp/backup.sh /home/me/bp/data /home/me/bp/backups >> /home/me/bp/backup.log 2>&1
crontab -l | grep -v bash-poc2 | crontab -        # remove the test job
""", size=17)
    interview(d, [
        ["Cron job fails but works by hand. Why?", "Minimal environment. Use absolute paths and redirect output"],
        ["How do you stop a job overlapping itself?", "flock -n /tmp/job.lock ./job.sh"],
        ["Nightly backup missing for a week?", "Check cron, the log, run by hand, then add alerting for missed backups"],
    ])
    d.bullets("Recap", [
        "for and while repeat work. Arrays hold lists",
        "Functions keep scripts readable. local limits scope",
        "case handles options. A retry loop handles flaky steps",
        "cron: five time fields, a minimal environment, always log output",
        "Next class: the Week 2 mini project",
    ])
    return d.save(out("03-scripting/class-09-bash-basics-2/slides/class-09-bash-basics-2.pptx"))


# --------------------------------------------------------------------- 10
def class10():
    d = Deck("Class 10: Week 2 mini project")
    d.title_slide("Week 2 Mini Project", "Build health-check.sh and schedule it",
                  "Class 10  |  Week 2 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Revise Week 2",
        "Turn last week's manual audit into a script",
        "Log results and return a meaningful exit code",
        "Schedule it with cron",
    ])
    d.table("Week 2 revision", ["Class", "You should be able to"], [
        ["06", "Find and signal a process, read systemctl status, write a unit file"],
        ["07", "Follow a troubleshooting method and read journalctl"],
        ["08", "Write scripts with arguments, conditions, and exit codes"],
        ["09", "Use loops, functions, arrays, and cron"],
    ], [0.12, 0.88], size=20)
    d.table("Project requirements", ["#", "health-check.sh must..."], [
        ["1-3", "Check disk, memory, and load against limits"],
        ["4", "List failed systemd services"],
        ["5", "Print the top 5 processes by CPU"],
        ["6", "Write every line with a timestamp to a log file"],
        ["7", "Exit 0 when healthy, 1 on any problem"],
        ["8", "Read limits from environment variables with defaults"],
        ["9", "Run from cron every 5 minutes"],
    ], [0.12, 0.88], size=20)
    diagram_monitor(d)
    d.bullets("How a good script is built", [
        "One function per check. Each logs and counts a problem",
        "One log function adds the timestamp",
        "Settings at the top, not numbers buried in the code",
        "The exit code at the end summarizes the run",
        "It only reads and reports. It never changes anything",
    ], size=24)
    d.code("The skeleton", """
DISK_LIMIT="${DISK_LIMIT:-80}"
MEM_LIMIT="${MEM_LIMIT:-80}"
LOG_FILE="${LOG_FILE:-./health.log}"
problems=0

log()     { echo "$(date '+%F %T') $*" | tee -a "$LOG_FILE"; }
problem() { log "WARN $*"; problems=$((problems + 1)); }

check_disk() { ... }   check_memory() { ... }   check_load() { ... }

if [ "$problems" -gt 0 ]; then log "RESULT $problems problem(s)"; exit 1; fi
log "RESULT healthy"
""", size=17)
    d.code("Test both cases, then schedule", """
./health-check.sh ; echo "exit code: $?"                # 0, RESULT healthy
DISK_LIMIT=1 MEM_LIMIT=1 ./health-check.sh ; echo $?    # 1, WARN lines

*/5 * * * * LOG_FILE=/home/me/health/health.log /home/me/health/health-check.sh >/dev/null 2>&1
""", size=18)
    interview(d, [
        ["Health check says OK but users see the site down?", "It checks the host, not the user path. Add HTTP checks and external monitoring"],
        ["How do you test a health script?", "Run healthy for exit 0, force each failure for exit 1, run from cron, read the log"],
        ["How do you alert on a failure?", "Mail or webhook from a plain server. In AWS, a metric plus a CloudWatch alarm to SNS"],
    ])
    d.bullets("Recap and next week", [
        "A useful script logs, returns exit codes, and runs on a schedule",
        "Week 3: networking (TCP/IP, DNS, HTTP, TLS) and Git",
        "Update your skills tracker and read the Week 2 interview sheet",
    ])
    return d.save(out("03-scripting/class-10-week2-mini-project/slides/class-10-week2-mini-project.pptx"))


if __name__ == "__main__":
    gifs.signal_gif(gif_path("02-linux/class-06-processes-and-systemd", "signals.gif"))
    gifs.loop_gif(gif_path("03-scripting/class-09-bash-basics-2", "loop.gif"))
    warnings = []
    for fn in (class06, class07, class08, class09, class10):
        warnings += [f"{fn.__name__}: {x}" for x in fn()]
    print("Built 5 decks.")
    for line in warnings:
        print("WARN", line)
