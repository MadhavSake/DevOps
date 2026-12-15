# Class 03: Linux Files and Commands

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 02](../../01-foundations/class-02-lab-setup/README.md) (Ubuntu in WSL working)

Servers, containers, and Kubernetes nodes all run Linux. This class teaches you to move around, read files, search, and chain commands.

## 1. The Linux filesystem

Everything starts at `/` (root). There are no drive letters.

| Path | What lives there |
|------|------------------|
| `/home/<user>` | Your files (`~` is a shortcut for it) |
| `/etc` | System and service configuration files |
| `/var/log` | Log files |
| `/tmp` | Temporary files, cleared on reboot |
| `/usr`, `/bin` | Programs |
| `/opt` | Optional third-party software |
| `/proc` | Live system information (processes, CPU) |

Absolute path: starts with `/` (for example `/etc/hosts`). Relative path: starts from where you are (for example `../logs`).

## 2. Navigation and files

| Command | What it does |
|---------|--------------|
| `pwd` | Print current directory |
| `ls`, `ls -l`, `ls -la` | List files (long format, include hidden) |
| `cd <dir>`, `cd ..`, `cd ~`, `cd -` | Change directory |
| `mkdir -p a/b/c` | Create directories (and parents) |
| `touch file` | Create an empty file or update its time |
| `cp src dst`, `cp -r dir1 dir2` | Copy |
| `mv src dst` | Move or rename |
| `rm file`, `rm -r dir` | Delete. There is no recycle bin. |
| `cat`, `less`, `head -n 5`, `tail -n 5` | Read files |
| `tail -f file` | Follow a file as it grows (live logs) |
| `man <cmd>`, `<cmd> --help` | Built-in help |

Use the Tab key to autocomplete and the Up arrow to repeat commands.

## 3. Searching

| Command | Use |
|---------|-----|
| `grep "text" file` | Lines that contain the text |
| `grep -i`, `-n`, `-c`, `-v`, `-r` | Ignore case, show line numbers, count, invert, search folders |
| `find /path -name "*.log"` | Find files by name |
| `find /path -type f -size +10M` | Find files larger than 10 MB |
| `wc -l file` | Count lines |

## 4. Pipes and redirection

A pipe `|` sends the output of one command into the next.

```bash
grep ERROR app.log | wc -l          # how many ERROR lines
cat app.log | sort | uniq -c        # count repeated lines
```

| Symbol | Meaning |
|--------|---------|
| `>` | Write output to a file (replaces the file) |
| `>>` | Append output to a file |
| `2>` | Write error output to a file |
| `2>&1` | Send errors to the same place as normal output |

## 5. Disk and size

| Command | Use |
|---------|-----|
| `df -h` | Free and used space per filesystem |
| `du -sh <dir>` | Size of a folder |
| `du -sh * \| sort -h` | Folders sorted by size |

## Real projects

- Reading `/var/log` to find why a service crashed
- `grep` and `tail -f` during an incident
- `df -h` and `du` when a server runs out of disk
- Pipes in shell steps of CI pipelines and Dockerfiles

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `rm -rf` with a wrong path or variable | Double-check with `ls` first. Never run it as root unless needed. |
| `>` instead of `>>` | `>` replaces the file |
| Forgetting quotes around names with spaces | `cd "My Folder"` |
| Reading a huge file with `cat` | Use `less`, `head`, or `tail` |

## Recap

- Everything hangs off `/`. Config is in `/etc`, logs are in `/var/log`.
- `ls`, `cd`, `cp`, `mv`, `rm`, `cat`, `grep`, `find` cover most daily work.
- Pipes chain commands. `>` replaces, `>>` appends.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
