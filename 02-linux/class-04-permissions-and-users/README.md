# Class 04: Linux Permissions and Users

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 03](../class-03-files-and-commands/README.md)

"Permission denied" is one of the most common errors in DevOps work. This class explains how Linux decides who can read, write, and run what.

## 1. Users and groups

- Every process and file belongs to a **user** and a **group**.
- A user can be in many groups.
- `root` (user ID 0) can do everything. Daily work should use a normal user plus `sudo`.

| Command | Use |
|---------|-----|
| `whoami`, `id` | Current user, user ID, groups |
| `groups [user]` | Groups of a user |
| `sudo <cmd>` | Run one command as root |
| `sudo adduser alice` | Create a user (Ubuntu, interactive) |
| `sudo groupadd devops` | Create a group |
| `sudo usermod -aG devops alice` | Add a user to a group (`-a` appends, do not forget it) |
| `sudo -u alice <cmd>` | Run a command as another user |

Where it is stored: `/etc/passwd` (users), `/etc/group` (groups), `/etc/shadow` (password hashes, root only).

## 2. Reading permissions

```
$ ls -l
-rwxr-xr--  1 alice devops  120 Jan 15 10:00 deploy.sh
drwxr-x---  2 alice devops 4096 Jan 15 10:00 secrets
```

Breakdown of `-rwxr-xr--`:

```
-    rwx     r-x     r--
type owner   group   others
```

- First character: `-` file, `d` directory, `l` link.
- Then three sets: **owner**, **group**, **others**.

| Letter | On a file | On a directory |
|--------|-----------|----------------|
| `r` read | read the contents | list names |
| `w` write | change the contents | create or delete files inside |
| `x` execute | run it as a program | enter it (`cd`) |

## 3. Changing permissions

Numeric values: `r=4`, `w=2`, `x=1`. Add them per set.

| Mode | Meaning | Typical use |
|------|---------|-------------|
| `755` | `rwxr-xr-x` | Scripts and programs |
| `644` | `rw-r--r--` | Normal files |
| `600` | `rw-------` | Private files (SSH keys) |
| `700` | `rwx------` | Private folders |
| `770` | `rwxrwx---` | Shared by a group only |

```bash
chmod 755 deploy.sh          # numeric
chmod u+x deploy.sh          # symbolic: add execute for the owner
chmod g-w,o-rwx file         # remove group write and all access for others
chmod -R 750 myfolder        # recursive
sudo chown alice:devops file # change owner and group
sudo chown -R alice: dir     # recursive owner change
```

## 4. Special bits (brief)

| Bit | Effect |
|-----|--------|
| setuid | Program runs as its owner (for example `passwd`) |
| setgid on a directory | New files inherit the directory's group. Useful for shared folders. |
| sticky bit on a directory | Only the file's owner can delete it (for example `/tmp`) |

Details are in the practice section.

## 5. Why this matters in DevOps

- SSH refuses private keys with loose permissions (`chmod 600 key.pem`).
- Scripts need `x` to run.
- Containers often run as non-root users, so file ownership in images matters.
- Web servers fail when they cannot read their files.
- Least privilege: give only the access that is needed.

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `chmod 777` to "fix" an error | Find the real owner or group problem instead. 777 lets anyone modify the file. |
| `usermod -G` without `-a` | It replaces all groups. Use `-aG`. |
| Running everything with `sudo` | Use `sudo` only for what needs it |
| Group change not visible | Log out and back in, or use `newgrp` |
| `x` missing on a directory | You can list but cannot enter it |

## Recap

- Permissions are `rwx` for owner, group, and others. Read them from `ls -l`.
- `chmod` changes permissions, `chown` changes ownership.
- Prefer `750`, `640`, and `600` over `777`.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
