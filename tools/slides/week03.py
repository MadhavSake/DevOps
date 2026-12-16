"""Builds the five Week 3 slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gifs  # noqa: E402
from deck import Deck, NAVY, BLUE, MUTED, TEXT  # noqa: E402
from week01 import GREEN, ORANGE, RED, interview, gif_path, out  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

PANEL = RGBColor(0xEE, 0xF2, 0xF8)


# ------------------------------------------------------------- diagrams
def diagram_layers(d):
    s = d.canvas("The network layers (simplified)")
    layers = [("Application", "HTTP, DNS, SSH", BLUE), ("Transport", "TCP, UDP + ports", BLUE),
              ("Internet", "IP addresses, routing", NAVY), ("Link", "Ethernet, Wi-Fi", NAVY)]
    for i, (name, ex, color) in enumerate(layers):
        d.box(s, 1.5, 1.7 + i * 1.12, 4.2, 0.95, name, color, size=24)
        d.label(s, 5.9, 1.9 + i * 1.12, 3.6, 0.6, ex, 20, TEXT, align=PP_ALIGN.LEFT)
    d.arrow(s, 10.4, 2.0, 10.4, 5.7, MUTED, 3)
    d.label(s, 9.5, 5.8, 3.0, 0.8, "troubleshoot\nfrom the bottom up", 16, MUTED, True)
    d.label(s, 0.7, 6.3, 8.5, 0.5, "Each layer wraps the data of the layer above it.", 18)


def diagram_ladder(d):
    s = d.canvas("The troubleshooting ladder")
    steps = [("Interface and IP", "ip addr"), ("Route and gateway", "ip route, ping"), ("DNS", "dig +short name"),
             ("Port open?", "nc -zv host port"), ("Service listening?", "ss -tulpn"),
             ("Firewall / security group", "ufw, SG, NACL"), ("App answers?", "curl -v")]
    for i, (name, cmd) in enumerate(steps):
        y = 1.55 + i * 0.7
        d.box(s, 1.2, y, 5.0, 0.58, f"{i + 1}. {name}", BLUE if i < 6 else GREEN, size=18)
        d.label(s, 6.5, y + 0.05, 4.5, 0.5, cmd, 18, TEXT, align=PP_ALIGN.LEFT)
    d.label(s, 0.7, 6.55, 11.9, 0.4, "refused = nothing listens.  timeout = often a firewall or a wrong route.", 18, NAVY, True)


def diagram_dns_http(d):
    s = d.canvas("Debug a site from the bottom up")
    steps = [("DNS", "dig +short", BLUE), ("TCP", "nc -zv name 443", BLUE), ("TLS", "curl -vI https://", NAVY),
             ("HTTP", "status code", NAVY), ("App", "logs", GREEN)]
    w, gap = 2.0, 0.45
    x = 0.9
    for i, (name, cmd, color) in enumerate(steps):
        d.box(s, x, 2.2, w, 1.1, name, color, size=26)
        d.label(s, x - 0.2, 3.4, w + 0.4, 0.8, cmd, 16)
        if i < 4:
            d.arrow(s, x + w, 2.75, x + w + gap, 2.75, MUTED, 4)
        x += w + gap
    d.label(s, 0.9, 4.7, 11.5, 1.4, "The first step that fails tells you which layer is broken.\n"
            "A name that does not resolve is not a firewall problem.", 22, TEXT)


def diagram_areas(d):
    s = d.canvas("The three areas of Git")
    d.box(s, 0.9, 2.2, 3.2, 1.4, "Working\ndirectory", BLUE, size=24)
    d.box(s, 5.05, 2.2, 3.2, 1.4, "Staging\narea", NAVY, size=24)
    d.box(s, 9.2, 2.2, 3.2, 1.4, "Repository\n(history)", GREEN, size=24)
    d.arrow(s, 4.1, 2.9, 5.05, 2.9, MUTED, 4)
    d.arrow(s, 8.25, 2.9, 9.2, 2.9, MUTED, 4)
    d.label(s, 3.9, 2.35, 1.4, 0.4, "git add", 18, BLUE, True)
    d.label(s, 8.05, 2.35, 1.4, 0.4, "git commit", 18, BLUE, True)
    d.label(s, 0.9, 3.7, 3.2, 0.5, "files you edit", 16)
    d.label(s, 5.05, 3.7, 3.2, 0.5, "changes picked for the next commit", 16)
    d.label(s, 9.2, 3.7, 3.2, 0.5, "saved commits", 16)
    d.arrow(s, 10.8, 4.4, 2.5, 4.4, ORANGE, 3, head=False)
    d.arrow(s, 2.5, 4.4, 2.5, 3.65, ORANGE, 3)
    d.label(s, 4.2, 4.5, 6.0, 0.4, "git restore  /  git switch (bring files back)", 16, ORANGE, True)
    d.label(s, 0.9, 5.4, 11.5, 0.9, "git status shows all three. git diff compares working vs staging.\n"
            "git diff --staged compares staging vs the last commit.", 18, TEXT)


def diagram_flow(d):
    s = d.canvas("GitHub flow")
    steps = [("Branch", BLUE), ("Commit", BLUE), ("Push", BLUE), ("Pull\nRequest", NAVY),
             ("Review +\nchecks", NAVY), ("Merge", GREEN)]
    w, gap = 1.7, 0.35
    x = 0.8
    for i, (name, color) in enumerate(steps):
        d.box(s, x, 2.1, w, 1.2, name, color, size=20)
        if i < 5:
            d.arrow(s, x + w, 2.7, x + w + gap, 2.7, MUTED, 3)
        x += w + gap
    d.label(s, 0.8, 3.5, 11.8, 0.5, "main is always deployable. Every change reaches it through a pull request.", 20, NAVY, True)
    cmds = ["git switch -c feature/x", "git commit -m \"...\"", "git push -u origin feature/x",
            "gh pr create", "fix feedback with new commits", "squash and merge, delete branch"]
    for i, c in enumerate(cmds):
        d.box(s, 0.9, 4.2 + i * 0.45, 5.2, 0.38, c, PANEL, TEXT, size=14, bold=False)
    d.label(s, 6.6, 4.3, 6.0, 1.8, "Small PRs get faster, better reviews.\nProtect main with a ruleset:\nPR required, checks required,\nno force pushes.", 18, TEXT, align=PP_ALIGN.LEFT)


def diagram_repo(d):
    s = d.canvas("The devops-journey repository")
    items = [("README.md", "goal, what I built, how to run"), (".gitignore", "no secrets or state files"),
             ("scripts/", "health-check.sh, check-site.sh"), (".github/pull_request_template.md", "PR checklist"),
             (".github/CODEOWNERS", "who reviews what"), (".github/workflows/shellcheck.yml", "automatic check")]
    for i, (name, desc) in enumerate(items):
        d.box(s, 0.9, 1.65 + i * 0.78, 5.6, 0.62, name, BLUE if i < 3 else NAVY, size=16)
        d.label(s, 6.7, 1.72 + i * 0.78, 5.8, 0.5, desc, 18, TEXT, align=PP_ALIGN.LEFT)
    d.box(s, 0.9, 6.4, 11.6, 0.5, "Ruleset on main: pull request + shellcheck must pass + no force push",
          GREEN, size=18)


# --------------------------------------------------------------------- 11
def class11():
    d = Deck("Class 11: TCP/IP, ports, firewalls")
    d.title_slide("TCP/IP, Ports, and Firewalls", "Where does a connection break?",
                  "Class 11  |  Week 3 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Read IP addresses, CIDR blocks, and ports",
        "Explain TCP vs UDP and the three-way handshake",
        "Tell \"refused\" from \"timed out\"",
        "Use ss, nc, curl, and ip to find where a connection breaks",
    ])
    diagram_layers(d)
    d.table("Private IP ranges and CIDR", ["Block", "Addresses", "Typical use"], [
        ["10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16", "private", "Not routable on the internet"],
        ["/32", "1", "A single host"],
        ["/24", "256", "A small subnet"],
        ["/16", "65,536", "A whole VPC"],
        ["127.0.0.1", "localhost", "This machine only"],
    ], [0.5, 0.17, 0.33], size=18)
    d.bullets("CIDR in one formula", [
        "10.0.1.0/24 means 24 network bits and 8 host bits",
        "Addresses = 2^(32 - prefix). So /24 = 256 and /28 = 16",
        "AWS keeps 5 addresses per subnet, so a /24 has 251 usable",
        "Plan CIDRs that do not overlap, or networks cannot be joined later",
    ], size=24)
    d.table("Common ports", ["Port", "Service"], [
        ["22", "SSH"], ["53", "DNS"], ["80 / 443", "HTTP / HTTPS"],
        ["3306 / 5432", "MySQL / PostgreSQL"], ["6379", "Redis"],
    ], [0.3, 0.7], size=22)
    d.picture("The TCP three-way handshake (animated)",
              gif_path("04-networking/class-11-tcpip-ports-firewall", "handshake.gif"),
              "Press F5 (slideshow) to play. TCP sets up a connection first. UDP does not.")
    d.table("Commands", ["Command", "Use"], [
        ["ip addr, ip route", "Your IPs, and the default gateway"],
        ["ping -c 3 host", "Is the host reachable (ICMP)?"],
        ["tracepath host", "The hops to a host"],
        ["ss -tulpn", "Listening ports and their programs"],
        ["nc -zv host 22", "Can I open this TCP port?"],
        ["curl -v http://host:8080", "Talk to a web service"],
    ], [0.38, 0.62], size=20)
    d.table("Reading failures", ["Message", "Meaning"], [
        ["Connection refused", "Machine answered, nothing listens (or bound to another address)"],
        ["Connection timed out", "No answer: firewall drop, wrong IP, no route"],
        ["No route to host", "The network path is missing or blocked"],
        ["Name or service not known", "A DNS problem (next class)"],
    ], [0.3, 0.7], size=20)
    diagram_ladder(d)
    d.table("Firewalls", ["Where", "What"], [
        ["Host (ufw, iptables)", "Rules on one machine. Allow SSH before enabling"],
        ["AWS security group", "On the instance. Stateful. Allow rules only"],
        ["AWS network ACL", "On the subnet. Stateless. Allow and deny rules"],
    ], [0.3, 0.7], size=22)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Server bound to 127.0.0.1 only", "Bind to 0.0.0.0 or the right interface"],
        ["ufw enable before allowing SSH", "Allow 22 first"],
        ["Ping as proof the service works", "ICMP may be blocked. Test the port"],
        ["Overlapping CIDR ranges", "Plan ranges first"],
        ["Database port open to 0.0.0.0/0", "Allow only the app's group or subnet"],
    ], [0.45, 0.55], size=20)
    d.code("POC: listen, connect, break it", """
python3 -m http.server 8080 &
ss -tulpn | grep 8080                  # LISTEN, program python3
curl -s http://127.0.0.1:8080 ; nc -zv 127.0.0.1 8080
nc -zv 127.0.0.1 9999                  # Connection refused

kill %1 ; python3 -m http.server 8080 --bind 127.0.0.1 &
ss -tulpn | grep 8080                  # now only 127.0.0.1:8080

python3 -c "import ipaddress as i; print(i.ip_network('10.0.1.0/24').num_addresses)"
""", size=17)
    interview(d, [
        ["TCP vs UDP?", "TCP: handshake, reliable, ordered. UDP: no connection, no guarantee, lighter"],
        ["Refused vs timed out?", "Refused: nothing listens. Timeout: often a firewall or wrong route"],
        ["App works locally on the server, users cannot reach it?", "Check bind address, host firewall, security group, NACL, load balancer"],
    ])
    d.bullets("Recap", [
        "Think in layers and troubleshoot from the bottom up",
        "IP + port identifies a service. CIDR describes network size",
        "ss, nc, curl, and ip test each step",
        "Next class: DNS, HTTP, TLS, and curl",
    ])
    return d.save(out("04-networking/class-11-tcpip-ports-firewall/slides/class-11-tcpip-ports-firewall.pptx"))


# --------------------------------------------------------------------- 12
def class12():
    d = Deck("Class 12: DNS, HTTP, TLS, curl")
    d.title_slide("DNS, HTTP, TLS, and curl", "Why a website does not work, and how to prove it",
                  "Class 12  |  Week 3 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain how DNS resolves a name",
        "Read HTTP status codes and headers",
        "Understand what TLS checks in a certificate",
        "Debug a site with dig, curl, and openssl",
    ])
    d.picture("How DNS resolves a name (animated)",
              gif_path("04-networking/class-12-dns-http-tls-curl", "dns.gif"),
              "Press F5 (slideshow) to play. Answers are cached for the TTL.")
    d.table("DNS records", ["Record", "Meaning"], [
        ["A / AAAA", "Name to IPv4 / IPv6 address"],
        ["CNAME", "Alias to another name"],
        ["MX", "Mail servers"],
        ["TXT", "Free text: verification, email policy"],
        ["NS", "Authoritative name servers"],
    ], [0.25, 0.75], size=22)
    d.code("dig", """
dig example.com                 # full answer
dig +short example.com          # only the IP
dig example.com MX              # a record type
dig @1.1.1.1 example.com        # ask a specific resolver
dig +trace example.com          # follow the delegation from the root
""", "TTL = how long a resolver may cache the answer.", size=20)
    d.table("HTTP status codes", ["Code", "Meaning", "Think"], [
        ["200 / 201", "OK / Created", "Works"],
        ["301 / 302", "Redirect", "Follow Location"],
        ["401 / 403", "Not authenticated / not allowed", "Credentials or permissions"],
        ["404", "Not found", "Wrong path"],
        ["429", "Too many requests", "Rate limit"],
        ["500", "Server error", "The app failed"],
        ["502 / 503 / 504", "Bad gateway / unavailable / timeout", "Proxy, backend, or slow app"],
    ], [0.2, 0.42, 0.38], size=18)
    d.table("TLS errors", ["Error", "Likely cause"], [
        ["certificate has expired", "The certificate was not renewed"],
        ["hostname mismatch", "The certificate is for a different name"],
        ["unable to get local issuer", "Missing intermediate or untrusted CA"],
        ["handshake failure", "TLS version or cipher mismatch"],
    ], [0.4, 0.6], size=22)
    d.table("curl options", ["Option", "Use"], [
        ["-I", "Headers only"],
        ["-v", "Verbose: DNS, TLS, request, response"],
        ["-s -o /dev/null -w \"%{http_code}\"", "Print only the status code"],
        ["-L", "Follow redirects"],
        ["--max-time 5", "Give up after 5 seconds"],
        ["--resolve name:443:IP", "Test a name against a specific IP"],
        ["-k", "Skip certificate checks. Testing only"],
    ], [0.5, 0.5], size=18)
    diagram_dns_http(d)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Using -k to fix a certificate error", "Fix the certificate or trust chain"],
        ["DNS change does not work", "Wait for the TTL, test with dig @resolver"],
        ["Treating 502, 503, 504 as the same", "Bad reply, unavailable, timeout"],
        ["Forgetting /etc/hosts test entries", "Remove them after use"],
    ], [0.5, 0.5], size=20)
    d.code("POC: debug a site", """
dig +short example.com
curl -s -o /dev/null -w "status=%{http_code} time=%{time_total}s\\n" https://example.com
curl -sS https://expired.badssl.com/ -o /dev/null        # certificate expired

python3 -m http.server 8080 &
curl -s --resolve myapp.local:8080:127.0.0.1 http://myapp.local:8080/

openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null \\
  | openssl x509 -noout -subject -issuer -dates
""", size=16)
    interview(d, [
        ["What happens when you type a URL?", "DNS, TCP connect, TLS handshake, HTTP request and response, render"],
        ["502 vs 503 vs 504?", "Bad reply from backend, no healthy backend, backend too slow"],
        ["DNS changed but some users see the old site?", "Caching until the TTL expires. Lower the TTL before the change"],
    ])
    d.bullets("Recap", [
        "DNS maps names to IPs. TTL controls caching",
        "Status codes tell you which side is at fault",
        "TLS checks identity and expiry",
        "Debug in order: DNS, port, TLS, HTTP, application",
        "Next class: Git basics",
    ])
    return d.save(out("04-networking/class-12-dns-http-tls-curl/slides/class-12-dns-http-tls-curl.pptx"))


# --------------------------------------------------------------------- 13
def class13():
    d = Deck("Class 13: Git basics and branching")
    d.title_slide("Git Basics and Branching", "Record history, work in branches, undo safely",
                  "Class 13  |  Week 3 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Understand the three areas of Git",
        "Commit, branch, and merge",
        "Resolve a merge conflict",
        "Undo changes without rewriting shared history",
        "Keep secrets out with .gitignore",
    ])
    diagram_areas(d)
    d.code("First commands", """
git init -b main
git status
git add file.txt            # stage
git commit -m "Add file.txt"
git log --oneline --graph --all
git diff                    # unstaged changes
git diff --staged           # staged changes
""", size=20)
    d.bullets("Good commits", [
        "One logical change per commit",
        "Short imperative message: Add health check script",
        "Conventional Commits: feat:, fix:, docs:",
        "No secrets, large binaries, or generated files",
    ], size=24)
    d.picture("Branch and merge (animated)",
              gif_path("05-git/class-13-git-basics-branching", "branch-merge.gif"),
              "Press F5 (slideshow) to play. A branch is a pointer, so it is cheap to create.")
    d.code("Branches", """
git branch                      # list
git switch -c feature/login     # create and switch
git switch main
git merge feature/login
git branch -d feature/login
""", "If main did not move, the merge is a fast-forward. --no-ff always makes a merge commit.", size=20)
    d.code("A merge conflict", """
<<<<<<< HEAD
port=8000
=======
port=9090
>>>>>>> change-port

# 1. edit the file to the final content, remove the markers
git add config.txt
git commit                      # finishes the merge
git merge --abort               # or cancel
""", size=20)
    d.table("Undo safely", ["Situation", "Command"], [
        ["Discard changes in a file", "git restore file"],
        ["Unstage a file", "git restore --staged file"],
        ["Fix the last message (not pushed)", "git commit --amend"],
        ["Undo a commit, keep history", "git revert <hash>"],
        ["Throw away local commits (dangerous)", "git reset --hard <hash>"],
        ["Save work in progress", "git stash, then git stash pop"],
    ], [0.5, 0.5], size=19)
    d.bullets(".gitignore and secrets", [
        ".gitignore: .env, *.pem, *.tfstate, node_modules/, __pycache__/",
        "git check-ignore -v .env tells you why a file is ignored",
        "Files already committed stay tracked: git rm --cached file",
        "A committed secret is exposed. Rotate it first",
    ], size=24)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Committing .env or keys", "Ignore first. If committed, rotate the secret"],
        ["Working directly on main", "One branch per change"],
        ["git add . without looking", "git status, git diff --staged"],
        ["reset --hard on shared history", "Use revert"],
    ], [0.45, 0.55], size=22)
    d.code("POC: cycle in a throwaway repo", """
git init -b main && echo "# Git practice" > README.md
git add README.md && git commit -m "Add README"
git switch -c feature/login && echo login > login.txt
git add login.txt && git commit -m "Add login page"
git switch main && git merge feature/login          # Fast-forward

printf 'port=8000\\n' > config.txt ; git add . ; git commit -m "port 8000"
git switch -c change-port ; printf 'port=9090\\n' > config.txt ; git commit -am "9090"
git switch main ; printf 'port=8001\\n' > config.txt ; git commit -am "8001"
git merge change-port                                # CONFLICT: resolve it
""", size=15)
    interview(d, [
        ["merge vs rebase?", "Merge keeps history and adds a merge commit. Rebase rewrites commits for a straight line. Never on shared work"],
        ["revert vs reset?", "Revert adds an undo commit (safe). Reset moves the pointer and can discard work (risky on shared branches)"],
        ["Committed an AWS key and pushed?", "Rotate it first, check CloudTrail, then clean history and add secret scanning"],
    ])
    d.bullets("Recap", [
        "Working directory, staging, repository",
        "Branch for every change. Resolve conflicts by editing, add, commit",
        "restore and revert undo safely. Never rewrite shared history",
        "Next class: GitHub flow and pull requests",
    ])
    return d.save(out("05-git/class-13-git-basics-branching/slides/class-13-git-basics-branching.pptx"))


# --------------------------------------------------------------------- 14
def class14():
    d = Deck("Class 14: GitHub flow and pull requests")
    d.title_slide("GitHub Flow and Pull Requests", "Branch, review, check, merge",
                  "Class 14  |  Week 3 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "Connect a local repo to GitHub",
        "Follow the GitHub flow",
        "Write and review a good pull request",
        "Protect main with a ruleset",
    ])
    d.table("Remotes", ["Command", "Use"], [
        ["git clone <url>", "Copy a repo and set origin"],
        ["git remote -v", "Show remotes"],
        ["git push -u origin branch", "Upload a branch and track it"],
        ["git fetch", "Download commits, change no files"],
        ["git pull", "Fetch and merge into the current branch"],
    ], [0.42, 0.58], size=22)
    d.table("Authentication", ["Method", "Notes"], [
        ["gh auth login", "Easiest. Browser login, token stored securely"],
        ["HTTPS + credential manager", "Token stored by Git for Windows / WSL helper"],
        ["SSH key (ed25519)", "No password prompts. Use a passphrase"],
        ["Personal access token", "Least scope. Never paste it into code or chat"],
    ], [0.35, 0.65], size=20)
    diagram_flow(d)
    d.bullets("A good pull request", [
        "Small: one purpose, under a few hundred changed lines",
        "Title says what changes. Description says why, how it was tested, and the risk",
        "Link the issue: Fixes #12",
        "Checks are green before merge",
        "Review the code, not the person. Ask questions",
    ], size=24)
    d.table("Merge methods", ["Method", "Result", "Use when"], [
        ["Merge commit", "All commits + a merge commit", "Full history matters"],
        ["Squash and merge", "One commit per PR", "Most teams. Clean history"],
        ["Rebase and merge", "Commits replayed, no merge commit", "Linear history, small PRs"],
    ], [0.25, 0.4, 0.35], size=20)
    d.table("Protect main with a ruleset", ["Rule", "Why"], [
        ["Require a pull request", "No direct pushes"],
        ["Require status checks", "Failing checks block the merge"],
        ["Require approvals (teams)", "A second pair of eyes"],
        ["Block force pushes and deletion", "History cannot be lost"],
        ["Require resolved conversations", "Feedback is not ignored"],
    ], [0.45, 0.55], size=20)
    d.bullets("Also worth knowing", [
        "Fork workflow for open source: fork, push to your fork, PR to the original",
        "CODEOWNERS requests the right reviewers automatically",
        "Secret scanning and push protection can block leaked keys",
        "Draft PRs share work early",
        "Rulesets are enforced on public repos on the Free plan",
    ], size=22)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Pushing straight to main", "Branch and PR. Protect main"],
        ["Huge PRs", "Split by purpose"],
        ["Merging with failing checks", "Require checks"],
        ["Force-pushing a shared branch", "Avoid. Use --force-with-lease and tell the team"],
        ["Committing a token", "Revoke first, then clean up"],
    ], [0.45, 0.55], size=20)
    d.code("POC: your first pull request", """
gh auth login
gh repo create pr-poc --public --source=. --push

git switch -c feature/add-notes
echo "- Branch, commit, push, PR" >> README.md
git commit -am "docs: add notes" && git push -u origin feature/add-notes
gh pr create --title "docs: add notes" --body "Adds a notes section."

gh pr merge --squash --delete-branch
git switch main && git pull
""", size=18)
    interview(d, [
        ["What is a pull request?", "A request to merge a branch, with review, discussion, and automated checks"],
        ["Secret pushed to a feature branch?", "Rotate it first, clean the history, check logs, enable push protection"],
        ["Someone force-pushed over main?", "Recover the old tip from reflog or GitHub events, push it back, block force pushes"],
    ])
    d.bullets("Recap", [
        "Clone, branch, commit, push, PR, review, merge, delete",
        "Small PRs, clear descriptions",
        "Protect main so changes go through review and checks",
        "Next class: build a protected portfolio repo",
    ])
    return d.save(out("05-git/class-14-github-flow-pull-requests/slides/class-14-github-flow-pull-requests.pptx"))


# --------------------------------------------------------------------- 15
def class15():
    d = Deck("Class 15: Week 3 mini project")
    d.title_slide("Week 3 Mini Project", "A protected portfolio repository",
                  "Class 15  |  Week 3 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Revise Week 3",
        "Create the public devops-journey repository",
        "Protect main and add an automatic check",
        "Change the repo only through pull requests",
    ])
    d.table("Week 3 revision", ["Class", "You should be able to"], [
        ["11", "Read IPs, CIDR, ports. Tell refused from timeout. Use ss and nc"],
        ["12", "Debug DNS, HTTP, TLS with dig, curl, openssl"],
        ["13", "Commit, branch, merge, resolve conflicts, undo safely"],
        ["14", "Run the GitHub flow: PR, review, squash merge"],
    ], [0.12, 0.88], size=20)
    d.bullets("Quick check (answer out loud)", [
        "What does Connection refused tell you that a timeout does not?",
        "How many addresses are in a /24?",
        "Which status code means the backend did not answer in time?",
        "What do you do first when a key reaches GitHub?",
    ], size=24)
    diagram_repo(d)
    d.table("The project", ["#", "Item"], [
        ["1-2", "README.md and .gitignore"],
        ["3", "scripts/ with health-check.sh and check-site.sh"],
        ["4-5", "PR template and CODEOWNERS"],
        ["6", "ShellCheck workflow (first look at GitHub Actions)"],
        ["7", "Ruleset on main"],
        ["8", "At least three merged PRs, squash merge"],
    ], [0.12, 0.88], size=20)
    d.code("check-site.sh: four checks in one script", """
./check-site.sh https://example.com
OK   dns example.com -> 93.184.216.34
OK   tcp example.com:443 is open
OK   tls certificate valid for 68 more days
OK   http status 200
All checks passed for https://example.com      # exit code 0
""", "DNS, TCP, TLS expiry, and HTTP status. Exit 1 if any check fails.", size=19)
    d.code("The ShellCheck workflow", """
name: shellcheck
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  shellcheck:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: shellcheck scripts/*.sh
""", ".github/workflows/shellcheck.yml", size=18)
    d.bullets("What interviewers look at in a repo", [
        "A clear README: what each part does and how to run it",
        "Small commits with meaningful messages",
        "Pull requests with descriptions, not one giant initial commit",
        "No secrets in the history",
        "Scripts that pass ShellCheck and return exit codes",
    ], size=24)
    interview(d, [
        ["How do you stop someone pushing to main?", "A ruleset: require PR and checks, block force pushes"],
        ["Why require status checks?", "A failing check blocks the merge, so broken changes do not reach main"],
        ["Why squash merge?", "One commit per PR gives a clean, readable history"],
    ])
    d.bullets("Recap and next week", [
        "Networking tools tell you which layer is broken",
        "A protected main plus automatic checks keeps quality up",
        "From now on, every project goes into this repo through pull requests",
        "Week 4: Docker (containers, images, Compose, ECR)",
    ])
    return d.save(out("05-git/class-15-week3-mini-project/slides/class-15-week3-mini-project.pptx"))


if __name__ == "__main__":
    gifs.handshake_gif(gif_path("04-networking/class-11-tcpip-ports-firewall", "handshake.gif"))
    gifs.dns_gif(gif_path("04-networking/class-12-dns-http-tls-curl", "dns.gif"))
    gifs.git_gif(gif_path("05-git/class-13-git-basics-branching", "branch-merge.gif"))
    warnings = []
    for fn in (class11, class12, class13, class14, class15):
        warnings += [f"{fn.__name__}: {x}" for x in fn()]
    print("Built 5 decks.")
    for line in warnings:
        print("WARN", line)
