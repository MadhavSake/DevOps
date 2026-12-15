"""Builds the five Week 1 slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from deck import Deck  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def out(path):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    return full


import gifs  # noqa: E402
from deck import NAVY, BLUE, MUTED, WHITE, TEXT, LIGHT, ROW_ALT  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

GREEN = RGBColor(0x16, 0xA3, 0x4A)
ORANGE = RGBColor(0xEA, 0x8A, 0x0E)
RED = RGBColor(0xDC, 0x26, 0x26)
GRAY = RGBColor(0xE2, 0xE8, 0xF0)


def gif_path(folder, name):
    full = os.path.join(ROOT, folder, "slides", "images", name)
    return full


# ------------------------------------------------------------- diagrams
def diagram_lifecycle(d):
    s = d.canvas("The delivery lifecycle")
    top = ["Plan", "Code", "Build", "Test"]
    bottom = ["Release", "Deploy", "Operate", "Monitor"]
    tools_top = ["GitHub Issues", "Git, GitHub", "Docker, Actions", "Actions, Trivy"]
    tools_bot = ["Helm", "Argo CD, Terraform", "Kubernetes, AWS", "CloudWatch, Grafana"]
    xs = [0.9, 3.95, 7.0, 10.05]
    w, h = 2.4, 0.95
    for i, x in enumerate(xs):
        d.box(s, x, 1.75, w, h, top[i], BLUE, size=24)
        d.label(s, x - 0.2, 2.72, w + 0.4, 0.4, tools_top[i], 14)
        d.box(s, xs[3 - i], 4.5, w, h, bottom[i], NAVY, size=24)
        d.label(s, xs[3 - i] - 0.2, 5.47, w + 0.4, 0.4, tools_bot[i], 14)
    for i in range(3):
        d.arrow(s, xs[i] + w, 2.22, xs[i + 1], 2.22, BLUE)
        d.arrow(s, xs[i + 1], 4.97, xs[i] + w, 4.97, NAVY)
    d.arrow(s, 11.25, 3.15, 11.25, 4.5, MUTED)
    d.arrow(s, 2.1, 4.5, 2.1, 3.15, GREEN, 4)
    d.label(s, 2.25, 3.55, 2.2, 0.4, "Feedback", 18, GREEN, True)
    d.label(s, 0.7, 6.1, 11.9, 0.5, "It is a loop. What you learn from monitoring becomes the next plan.", 18)


def diagram_wall(d):
    s = d.canvas("Before DevOps and with DevOps")
    d.label(s, 0.7, 1.5, 6, 0.4, "Before: a wall between teams", 20, NAVY, True, align=PP_ALIGN.LEFT)
    d.box(s, 1.2, 2.05, 2.6, 1.0, "Developers\n\"it is done\"", BLUE, size=20)
    d.box(s, 5.6, 1.95, 0.5, 1.2, "", RGBColor(0x94, 0xA3, 0xB8), shape=MSO_SHAPE.RECTANGLE)
    d.label(s, 4.65, 3.15, 2.4, 0.4, "throw over the wall", 14)
    d.box(s, 7.9, 2.05, 2.6, 1.0, "Operations\n\"it is broken\"", NAVY, size=20)
    d.arrow(s, 3.8, 2.55, 5.5, 2.55, RED, 4)
    d.arrow(s, 6.2, 2.55, 7.9, 2.55, RED, 4)
    d.label(s, 10.7, 2.1, 2.2, 0.9, "slow, manual,\nblame game", 18, RED, True)
    d.label(s, 0.7, 3.95, 6, 0.4, "With DevOps: one team, one pipeline", 20, NAVY, True, align=PP_ALIGN.LEFT)
    d.box(s, 1.2, 4.5, 9.3, 1.1, "Dev + Ops own the change from commit to production",
          GREEN, size=22)
    d.label(s, 1.2, 5.75, 3.0, 0.4, "automated pipeline", 16, GREEN, True)
    d.label(s, 4.4, 5.75, 3.0, 0.4, "fast feedback", 16, GREEN, True)
    d.label(s, 7.5, 5.75, 3.0, 0.4, "shared ownership", 16, GREEN, True)


def diagram_setup(d):
    s = d.canvas("How the pieces fit")
    d.box(s, 0.7, 1.6, 8.6, 5.0, "", RGBColor(0xEE, 0xF2, 0xF8), shape=MSO_SHAPE.RECTANGLE, line=BLUE)
    d.label(s, 0.9, 1.65, 3, 0.4, "Your Windows PC", 16, BLUE, True, align=PP_ALIGN.LEFT)
    d.box(s, 1.1, 2.3, 3.0, 1.2, "VS Code\n(WSL extension)", BLUE, size=20)
    d.box(s, 1.1, 4.7, 3.0, 1.2, "Docker Desktop\n(WSL2 engine)", BLUE, size=20)
    d.box(s, 5.3, 3.2, 3.6, 2.2, "WSL2: Ubuntu\nbash, git, aws,\nkubectl, terraform", NAVY, size=20)
    d.arrow(s, 4.1, 2.95, 5.3, 3.6, MUTED, 3)
    d.label(s, 3.9, 2.3, 1.8, 0.4, "edits files", 14)
    d.arrow(s, 4.1, 5.3, 5.3, 4.9, MUTED, 3)
    d.label(s, 3.9, 5.5, 1.8, 0.4, "runs in", 14)
    d.box(s, 10.3, 3.4, 2.4, 1.8, "Your AWS\naccount", ORANGE, size=22)
    d.arrow(s, 8.9, 4.3, 10.3, 4.3, ORANGE, 4)
    d.label(s, 8.9, 3.85, 1.4, 0.4, "AWS CLI", 16, ORANGE, True)
    d.label(s, 0.7, 6.7, 11.9, 0.35, "Keep project files in ~/ (Linux), not /mnt/c. It is much faster.", 16)


def diagram_tree(d):
    s = d.canvas("The Linux filesystem")
    d.box(s, 5.9, 1.65, 1.5, 0.8, "/", NAVY, size=30)
    kids = [("/home", "your files"), ("/etc", "configuration"), ("/var/log", "logs"),
            ("/tmp", "temporary files"), ("/usr, /bin", "programs"), ("/proc", "live system info")]
    w, gap = 1.75, 0.28
    total = len(kids) * w + (len(kids) - 1) * gap
    x0 = (13.333 - total) / 2
    for i, (name, desc) in enumerate(kids):
        x = x0 + i * (w + gap)
        d.arrow(s, 6.65, 2.45, x + w / 2, 3.6, MUTED, 2, head=False)
        d.box(s, x, 3.6, w, 0.9, name, BLUE, size=20)
        d.label(s, x - 0.1, 4.6, w + 0.2, 0.7, desc, 16)
    d.label(s, 0.7, 5.8, 11.9, 0.9, "No drive letters. Everything starts at / and branches down.\n"
            "Config is in /etc, logs are in /var/log.", 20, TEXT)


def diagram_perm(d):
    s = d.canvas("Reading -rwxr-x--- (mode 750)")
    cols = [("-", "type", "file", 1.7, GRAY, TEXT),
            ("rwx", "owner", "alice", 3.0, BLUE, WHITE),
            ("r-x", "group", "devops", 3.0, BLUE, WHITE),
            ("---", "others", "everyone else", 3.0, RGBColor(0x94, 0xA3, 0xB8), WHITE)]
    x = 0.9
    sums = ["", "4+2+1 = 7", "4+0+1 = 5", "0+0+0 = 0"]
    for i, (sym, name, who, w, fill, fg) in enumerate(cols):
        d.box(s, x, 1.9, w, 1.1, sym, fill, fg, size=40)
        d.label(s, x, 3.1, w, 0.4, name, 22, NAVY, True)
        d.label(s, x, 3.55, w, 0.4, who, 16)
        if sums[i]:
            d.label(s, x, 4.15, w, 0.4, sums[i], 20, TEXT, True)
        x += w + 0.25
    d.box(s, 0.9, 5.0, 11.2, 0.9, "chmod 750 deploy.sh", NAVY, size=28)
    d.label(s, 0.9, 6.05, 11.2, 0.4, "r = 4 (read)   w = 2 (write)   x = 1 (execute). Add them per set.", 18)


def diagram_audit(d):
    s = d.canvas("From commands to a report")
    names = [("Run commands", "uname, df, find,\ngrep, getent", BLUE),
             ("Save output", "> starts the file\n>> appends", BLUE),
             ("Read findings", "specific, with the\ncommand shown", NAVY),
             ("Recommend", "safe fix and\nhow to verify", GREEN)]
    w, gap = 2.5, 0.65
    x = 0.9
    for i, (title, sub, color) in enumerate(names):
        d.box(s, x, 2.3, w, 1.2, title, color, size=22)
        d.label(s, x, 3.6, w, 0.9, sub, 16)
        if i < 3:
            d.arrow(s, x + w, 2.9, x + w + gap, 2.9, MUTED, 4)
        x += w + gap
    d.label(s, 0.9, 5.2, 11.5, 0.9, "Output: audit-report.txt, one section per question.\n"
            "Every number in it comes from a command.", 20, TEXT)


def interview(d, rows):
    d.table("Interview questions", ["Question", "Short answer"], rows,
            [0.38, 0.62], size=16)


# --------------------------------------------------------------------- 01
def class01():
    d = Deck("Class 01: DevOps in 2027")
    d.title_slide("DevOps in 2027", "Roles, lifecycle, and what employers expect",
                  "Class 01  |  Week 1 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain what DevOps is, and what problem it solves",
        "Name the stages of the delivery lifecycle",
        "Tell CI, Continuous Delivery, and Continuous Deployment apart",
        "Know the 2027 roles and the skills each one asks for",
        "Build your own skills tracker (POC)",
    ])
    d.bullets("What is DevOps?", [
        "Dev and Ops share ownership of delivering and running software",
        "Automation does the repetitive work: build, test, deploy",
        "Fast feedback: small changes, released often, fixed quickly",
        "Not one tool and not one job title",
        "It is culture + practices + tools",
    ])
    diagram_wall(d)
    d.bullets("The problem it solves", [
        "Before: developers wrote code and handed it to Ops",
        "Releases were slow, manual, and risky, a few times a year",
        "When something broke: \"it works on my machine\"",
        ("After: one team owns the change from commit to production",
         ["Automated pipelines catch problems early",
          "Rollback and monitoring make failures cheap"]),
    ])
    diagram_lifecycle(d)
    d.table("Lifecycle and tools in this course", ["Stage", "What happens", "Tools"], [
        ["Code", "Write and review", "Git, GitHub"],
        ["Build and Test", "Make an artifact, check it", "Docker, GitHub Actions, Trivy"],
        ["Release and Deploy", "Put it in front of users", "Helm, Argo CD, Terraform"],
        ["Operate", "Keep it running", "Kubernetes, AWS, Linux"],
        ["Monitor", "Health, alerts, learning", "CloudWatch, Prometheus, Grafana"],
    ], [0.22, 0.38, 0.40])
    d.table("Core practices", ["Practice", "Meaning"], [
        ["CI", "Every change is built and tested automatically"],
        ["Continuous Delivery", "Every passing change is ready to release (manual gate)"],
        ["Continuous Deployment", "Every passing change is released automatically"],
        ["IaC", "Infrastructure defined in files (Terraform)"],
        ["GitOps", "Git is the source of truth for the cluster (Argo CD)"],
        ["DevSecOps", "Security checks run inside the pipeline"],
    ], [0.3, 0.7])
    d.picture("CI, Continuous Delivery, Continuous Deployment (animated)",
              gif_path("01-foundations/class-01-devops-2027", "pipeline.gif"),
              "Press F5 (slideshow) to play. Delivery waits for a person. Deployment does not.")
    d.table("DORA metrics: how teams measure delivery", ["Metric", "Question it answers"], [
        ["Deployment frequency", "How often do we release?"],
        ["Lead time for changes", "How long from commit to production?"],
        ["Change failure rate", "How many releases cause a problem?"],
        ["Time to restore service", "How fast do we recover?"],
    ], [0.35, 0.65], size=22)
    d.table("Roles in the 2027 market", ["Role", "What they do", "Common skills"], [
        ["Platform engineer", "Internal tools, self-service infra", "Kubernetes, Terraform, CI/CD"],
        ["SRE", "Reliability, SLOs, incidents", "Linux, observability, Python/Go"],
        ["Cloud engineer", "Design and run cloud infra", "AWS, networking, Terraform"],
        ["DevSecOps", "Security in the pipeline", "Scanning, secrets, policy"],
        ["MLOps", "Infra for ML training and serving", "Kubernetes, GPUs, Python"],
    ], [0.22, 0.38, 0.40])
    d.bullets("What employers ask for", [
        "Baseline: Linux, networking, Git, CI/CD, Docker, Kubernetes, Terraform, one cloud",
        "Stand-out: GitOps, DevSecOps, observability, SRE practices, cost control",
        "Entry-level roles are scarce, so projects and a GitHub portfolio matter",
        "You do not need to be a developer, but you do need scripting",
        "AI drafts code and config. You must review, debug, and own the result",
    ], size=22)
    d.table("Common mistakes", ["Mistake", "Why it hurts"], [
        ["Tools without concepts", "You cannot debug or answer scenarios"],
        ["DevOps = Jenkins + Docker", "Culture and reliability are half the job"],
        ["Watching videos only", "Interviews test hands-on judgment"],
        ["Skipping Linux and networking", "Every later tool depends on them"],
    ], [0.4, 0.6], size=22)
    d.bullets("POC: build your skills tracker", [
        "Create a folder devops-journey and copy skills-tracker-template.md",
        "Open 3 real job postings (DevOps, Platform, or SRE)",
        "Tally every tool or skill they list",
        "Map each skill to a lifecycle stage and rate yourself 0 to 3",
        "Write your top 3 focus skills",
        "Keep the file. You update it every Friday",
    ], size=24)
    interview(d, [
        ["What is DevOps?", "Shared ownership of build and run, with automation and fast feedback"],
        ["CI vs Delivery vs Deployment?", "CI tests every change. Delivery is ready to release. Deployment releases automatically"],
        ["Releases are slow and break. First step?", "Measure, add automated tests, shrink releases, add monitoring and rollback"],
    ])
    d.bullets("Recap", [
        "DevOps = shared ownership + automation + fast feedback",
        "The lifecycle is a loop. Monitoring feeds the next plan",
        "CI builds and tests, CD releases, IaC defines infra, GitOps drives clusters",
        "Roles differ, the baseline skills are the same",
        "Next class: set up your lab (WSL2, Docker, AWS CLI)",
    ])
    return d.save(out("01-foundations/class-01-devops-2027/slides/class-01-devops-2027.pptx"))


# --------------------------------------------------------------------- 02
def class02():
    d = Deck("Class 02: Lab setup")
    d.title_slide("Lab Setup", "WSL2, Docker Desktop, AWS CLI, and a budget alert",
                  "Class 02  |  Week 1 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Run Ubuntu on Windows with WSL2",
        "Run containers with Docker Desktop",
        "Log in to AWS with a safe, limited identity",
        "Set a budget alert so you never get a surprise bill",
    ])
    d.table("What each tool is for", ["Tool", "Why you need it"], [
        ["WSL2 + Ubuntu", "A real Linux. Most DevOps tools expect it"],
        ["Docker Desktop", "Runs containers, uses WSL2 as its engine"],
        ["VS Code + WSL extension", "Edit files inside Linux"],
        ["Git", "Version control (installed in Ubuntu)"],
        ["AWS CLI v2", "Talk to your AWS account from the terminal"],
    ], [0.32, 0.68])
    diagram_setup(d)
    d.bullets("AWS account safety (before any lab)", [
        "Do not use the root user for labs. Protect root with MFA",
        "Use a limited identity: SSO, aws login (short-lived), or IAM user with MFA",
        "Never put access keys in code, screenshots, or Git",
        "Set a budget alert. AWS bills do not stop by themselves",
        "Clean up after every lab. Resources bill until deleted",
    ], size=24)
    d.table("Free local alternatives", ["AWS thing", "Local replacement"], [
        ["EC2, EKS", "Docker containers, kind (Kubernetes in Docker)"],
        ["S3 and many services", "LocalStack (local AWS emulator)"],
        ["ECR", "Local registry or Docker Hub"],
    ], [0.35, 0.65], size=22)
    d.code("POC part A: WSL2 and Ubuntu", """
# PowerShell as Administrator
wsl --install -d Ubuntu
wsl --list --verbose          # expect VERSION 2

# inside Ubuntu
sudo apt update && sudo apt upgrade -y
sudo apt install -y git curl unzip
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
""", size=18)
    d.code("POC part B and C: VS Code and Docker", """
# inside Ubuntu
mkdir -p ~/devops && cd ~/devops
code .                        # opens VS Code with 'WSL: Ubuntu'

# Docker Desktop: Settings > Resources > WSL integration > Ubuntu
docker --version
docker run --rm hello-world   # expect 'Hello from Docker!'
""", size=18)
    d.code("POC part D: AWS CLI and identity", """
cd /tmp
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o awscliv2.zip
unzip -q awscliv2.zip && sudo ./aws/install
aws --version

aws login            # or: aws configure sso   (check --help first)
aws sts get-caller-identity   # the ARN must NOT end in :root
""", size=18)
    d.bullets("Budget alert and checklist", [
        "Console: Billing and Cost Management > Budgets > Create budget",
        "Template: Monthly cost budget, for example 5 USD, add your email",
        "wsl --list --verbose shows Ubuntu on version 2",
        "docker run --rm hello-world works inside Ubuntu",
        "aws sts get-caller-identity returns a non-root ARN",
    ], size=24)
    d.table("Troubleshooting", ["Symptom", "Likely fix"], [
        ["wsl --install says virtualization is off", "Enable VT-x / AMD-V in BIOS"],
        ["Cannot connect to the Docker daemon", "Start Docker Desktop, enable WSL integration"],
        ["aws: command not found", "Open a new terminal, check PATH"],
        ["ExpiredToken", "Log in again"],
    ], [0.45, 0.55], size=20)
    interview(d, [
        ["Why not use the AWS root account?", "Unlimited power, cannot be restricted. If leaked, the whole account is at risk"],
        ["What does aws sts get-caller-identity do?", "Shows the account and ARN you are acting as"],
        ["You pushed an AWS key to GitHub. What now?", "Disable the key, check CloudTrail, remove from history, switch to roles"],
    ])
    d.bullets("Recap", [
        "WSL2 gives Linux, Docker Desktop gives containers, AWS CLI gives cloud access",
        "Use limited identities, a budget alert, and cleanup after each lab",
        "Every cloud lab has a free local option",
        "Next class: Linux files and commands",
    ])
    return d.save(out("01-foundations/class-02-lab-setup/slides/class-02-lab-setup.pptx"))


# --------------------------------------------------------------------- 03
def class03():
    d = Deck("Class 03: Linux files and commands")
    d.title_slide("Linux: Files and Commands", "Navigate, read, search, and chain commands",
                  "Class 03  |  Week 1 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Move around the Linux filesystem",
        "Create, copy, move, delete, and read files",
        "Search with grep and find",
        "Chain commands with pipes and redirection",
        "Investigate an application log (POC)",
    ])
    diagram_tree(d)
    d.table("The Linux filesystem", ["Path", "What lives there"], [
        ["/home/<user>  (~)", "Your files"],
        ["/etc", "System and service configuration"],
        ["/var/log", "Log files"],
        ["/tmp", "Temporary files, cleared on reboot"],
        ["/usr, /bin, /opt", "Programs and optional software"],
        ["/proc", "Live system information"],
    ], [0.3, 0.7])
    d.table("Navigation and files", ["Command", "What it does"], [
        ["pwd, ls -la, cd", "Where am I, list files, change directory"],
        ["mkdir -p a/b/c, touch", "Create folders (with parents), create a file"],
        ["cp -r, mv", "Copy, move or rename"],
        ["rm, rm -r", "Delete. There is no recycle bin"],
        ["cat, less, head, tail", "Read files"],
        ["tail -f file", "Follow a log live"],
        ["man cmd, cmd --help", "Built-in help"],
    ], [0.38, 0.62], size=18)
    d.table("Searching", ["Command", "Use"], [
        ["grep \"text\" file", "Lines that contain the text"],
        ["grep -i / -n / -c / -v / -r", "Ignore case, line numbers, count, invert, recurse"],
        ["find /path -name \"*.log\"", "Find files by name"],
        ["find /path -type f -size +10M", "Find files larger than 10 MB"],
        ["wc -l file", "Count lines"],
    ], [0.45, 0.55], size=20)
    d.code("Pipes", """
grep ERROR app.log | wc -l           # how many errors?
cat app.log | sort | uniq -c         # count repeated lines
grep ERROR app.log | awk '{print $4}' | sort | uniq -c | sort -nr

# a pipe sends the output of one command into the next
""", size=20)
    d.picture("How a pipe works (animated)",
              gif_path("02-linux/class-03-files-and-commands", "pipe.gif"),
              "Press F5 (slideshow) to play. grep drops INFO lines, wc counts what is left.")
    d.table("Redirection", ["Symbol", "Meaning"], [
        [">", "Write output to a file (replaces it)"],
        [">>", "Append output to a file"],
        ["2>", "Write errors to a file"],
        ["2>&1", "Send errors to the same place as normal output"],
    ], [0.2, 0.8], size=22)
    d.code("Disk and size", """
df -h                       # free and used space per filesystem
du -sh <dir>                # size of a folder
du -sh /var/* 2>/dev/null | sort -h | tail -n 5   # five biggest in /var
""", "When a server runs out of disk, start here.", size=20)
    d.bullets("Where this is used in real projects", [
        "Reading /var/log to find why a service crashed",
        "grep and tail -f during an incident",
        "df -h and du when a server runs out of disk",
        "Shell steps in CI pipelines and Dockerfiles",
    ], size=24)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["rm -rf with a wrong path or variable", "Check with ls first"],
        ["> instead of >>", "> replaces the file"],
        ["Names with spaces, no quotes", "cd \"My Folder\""],
        ["cat on a huge file", "Use less, head, or tail"],
    ], [0.5, 0.5], size=22)
    d.code("POC: investigate an application log", """
mkdir -p ~/devops/linux-poc/{logs,config,backup} && cd ~/devops/linux-poc
bash generate-log.sh                      # makes logs/app.log (200 lines)
grep -c ERROR logs/app.log                # how many errors?
awk '{print $3}' logs/app.log | sort | uniq -c       # count per level
grep ERROR logs/app.log | awk '{print $4}' | sort | uniq -c | sort -nr
grep ERROR logs/app.log > logs/errors.log
tail -f logs/app.log                      # watch it live, Ctrl+C to stop
""", size=18)
    interview(d, [
        ["Absolute vs relative path?", "Absolute starts at /. Relative starts from where you are"],
        ["Disk is 95% full. How to find the cause?", "df -h, then du -sh /* | sort -h, drill down, find big files"],
        ["Watch a log live and show only errors?", "tail -f app.log | grep --line-buffered ERROR"],
    ])
    d.bullets("Recap", [
        "Everything hangs off /. Config in /etc, logs in /var/log",
        "ls, cd, cp, mv, rm, cat, grep, find cover most daily work",
        "Pipes chain commands. > replaces, >> appends",
        "Next class: permissions and users",
    ])
    return d.save(out("02-linux/class-03-files-and-commands/slides/class-03-files-and-commands.pptx"))


# --------------------------------------------------------------------- 04
def class04():
    d = Deck("Class 04: Permissions and users")
    d.title_slide("Linux: Permissions and Users", "Who can read, write, and run what",
                  "Class 04  |  Week 1 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "Read the output of ls -l",
        "Change permissions with chmod and ownership with chown",
        "Create users and groups, and use sudo",
        "Build a shared folder with least privilege (POC)",
    ])
    d.table("Users and groups", ["Command", "Use"], [
        ["whoami, id, groups", "Current user, IDs, groups"],
        ["sudo <cmd>", "Run one command as root"],
        ["sudo adduser alice", "Create a user"],
        ["sudo groupadd devops", "Create a group"],
        ["sudo usermod -aG devops alice", "Add a user to a group (keep the -a)"],
        ["sudo -u alice <cmd>", "Run a command as another user"],
    ], [0.45, 0.55], size=20)
    diagram_perm(d)
    d.table("What r, w, x mean", ["Letter", "On a file", "On a directory"], [
        ["r  (4)", "Read the contents", "List names"],
        ["w  (2)", "Change the contents", "Create or delete files inside"],
        ["x  (1)", "Run it as a program", "Enter it (cd)"],
    ], [0.18, 0.41, 0.41], size=22)
    d.table("Common modes", ["Mode", "Symbolic", "Typical use"], [
        ["755", "rwxr-xr-x", "Scripts and programs"],
        ["644", "rw-r--r--", "Normal files"],
        ["600", "rw-------", "Private files (SSH keys)"],
        ["700", "rwx------", "Private folders"],
        ["770", "rwxrwx---", "Shared by a group only"],
    ], [0.15, 0.3, 0.55], size=20)
    d.picture("Common modes (animated)",
              gif_path("02-linux/class-04-permissions-and-users", "chmod.gif"),
              "Press F5 (slideshow) to play. Green is allowed, gray is not.")
    d.code("chmod and chown", """
chmod 755 deploy.sh              # numeric
chmod u+x deploy.sh              # add execute for the owner
chmod g-w,o-rwx file             # remove group write and all for others
chmod -R 750 myfolder            # recursive
sudo chown alice:devops file     # owner and group
""", size=20)
    d.table("Special bits", ["Bit", "Effect"], [
        ["setuid", "Program runs as its owner (for example passwd)"],
        ["setgid on a directory", "New files inherit the directory's group"],
        ["sticky bit on a directory", "Only the file's owner can delete it (for example /tmp)"],
    ], [0.35, 0.65], size=22)
    d.bullets("Why this matters in DevOps", [
        "SSH refuses private keys with loose permissions (chmod 600)",
        "Scripts need the x bit to run",
        "Containers often run as non-root, so file ownership matters",
        "Web servers fail when they cannot read their files",
        "Least privilege: give only the access that is needed",
    ], size=24)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["chmod 777 to fix an error", "Find the real owner or group problem"],
        ["usermod -G without -a", "It replaces all groups. Use -aG"],
        ["sudo for everything", "Use sudo only where needed"],
        ["Group change not visible", "Log out and in again, or newgrp"],
    ], [0.45, 0.55], size=22)
    d.code("POC: shared team folder", """
sudo groupadd devops
sudo adduser --disabled-password --gecos "" alice     # also bob, carol
sudo usermod -aG devops alice; sudo usermod -aG devops bob
sudo mkdir -p /srv/team-project
sudo chown root:devops /srv/team-project && sudo chmod 770 /srv/team-project
sudo -u alice touch /srv/team-project/a.txt           # OK
sudo -u carol touch /srv/team-project/c.txt           # denied
sudo chmod g+s /srv/team-project                      # new files keep group
""", size=17)
    interview(d, [
        ["What does chmod 755 mean?", "Owner rwx, group r-x, others r-x. Common for scripts"],
        ["Script says Permission denied. Steps?", "Check x bit, owner, whole path (namei -l), noexec mount, shebang"],
        ["Web server cannot read a file. Fix?", "Give its user group read access. Do not use 777"],
    ])
    d.bullets("Recap", [
        "Permissions are rwx for owner, group, others. Read them from ls -l",
        "chmod changes permissions, chown changes ownership",
        "Prefer 750, 640, and 600 over 777",
        "Next class: Week 1 mini project, a server audit",
    ])
    return d.save(out("02-linux/class-04-permissions-and-users/slides/class-04-permissions-and-users.pptx"))


# --------------------------------------------------------------------- 05
def class05():
    d = Deck("Class 05: Week 1 mini project")
    d.title_slide("Week 1 Mini Project", "Audit a Linux system and write a report",
                  "Class 05  |  Week 1 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Revise Week 1",
        "Use only the commands you learned to run a basic server audit",
        "Write findings and safe recommendations",
    ])
    d.table("Week 1 revision", ["Class", "You should be able to"], [
        ["01", "Explain DevOps, the lifecycle, CI vs CD, 2027 roles"],
        ["02", "Open Ubuntu, run Docker, confirm your AWS identity"],
        ["03", "Navigate, search logs, pipes, redirects, check disk"],
        ["04", "Read and set permissions, manage users and groups"],
    ], [0.12, 0.88], size=22)
    d.bullets("Quick check (answer out loud)", [
        "What does grep ERROR app.log | wc -l do?",
        "What does chmod 750 mean?",
        "Which AWS identity must you never use for labs?",
        "What is the difference between > and >> ?",
    ])
    d.bullets("The project: audit-report.txt", [
        "1. System info: OS, kernel, hostname, uptime",
        "2. Disk: usage and the five biggest folders under /var",
        "3. Users: login accounts and the sudo group",
        "4. Permissions: world-writable files and loose key files",
        "5. Logs: ERROR count and top service by errors",
        "6. Findings and recommendations, written by you",
    ], size=24)
    diagram_audit(d)
    d.code("POC: building the report", """
echo "SERVER AUDIT - $(date '+%F %T')" > audit-report.txt
{ echo "== System =="; uname -r; hostname; uptime -p; } >> audit-report.txt
{ echo "== Disk ==";   df -h; } >> audit-report.txt
{ echo "== Users ==";  getent group sudo; } >> audit-report.txt
{ echo "== Perms ==";  find . -type f -perm -o+w; } >> audit-report.txt
{ echo "== Logs ==";   grep -c ERROR logs/app.log; } >> audit-report.txt
""", "Each section: > starts the file, >> appends.", size=18)
    d.picture("The report grows section by section (animated)",
              gif_path("02-linux/class-05-week1-mini-project", "report.gif"),
              "Press F5 (slideshow) to play. Each command fills one section.")
    d.bullets("What a good audit looks like", [
        "Every number comes from a command, and the command is shown",
        "Findings are specific: \"keys/test.pem is mode 644, should be 600\"",
        "Recommendations are safe: what to change and how to verify",
        "No chmod 777, no deleting things you do not understand",
    ], size=24)
    interview(d, [
        ["New unknown server. What do you check first?", "hostname, whoami, uptime, free, df, ps, ss, logs. Read only, change nothing"],
        ["A second user has UID 0. What now?", "Treat as an incident: preserve evidence, lock it, review how access was gained"],
        ["Teammate says chmod -R 777 /. Reply?", "Never. Find the specific user, group, and path and grant minimum access"],
    ])
    d.bullets("Recap and next week", [
        "Week 1 commands already cover a basic audit",
        "Week 2: processes, systemd, logs, then Bash scripting",
        "You will turn this manual audit into a script",
        "Update your skills tracker and review the Week 1 interview sheet",
    ])
    return d.save(out("02-linux/class-05-week1-mini-project/slides/class-05-week1-mini-project.pptx"))


if __name__ == "__main__":
    gifs.pipeline_gif(gif_path("01-foundations/class-01-devops-2027", "pipeline.gif"))
    gifs.pipe_gif(gif_path("02-linux/class-03-files-and-commands", "pipe.gif"))
    gifs.chmod_gif(gif_path("02-linux/class-04-permissions-and-users", "chmod.gif"))
    gifs.report_gif(gif_path("02-linux/class-05-week1-mini-project", "report.gif"))
    all_warnings = []
    for fn in (class01, class02, class03, class04, class05):
        w = fn()
        all_warnings += [f"{fn.__name__}: {x}" for x in w]
    print("Built 5 decks.")
    for line in all_warnings:
        print("WARN", line)
