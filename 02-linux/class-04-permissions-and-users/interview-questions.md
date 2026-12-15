# Interview questions: Class 04 (Permissions and users)

## 🟢 Basic

<details>
<summary>1. What does `chmod 755 file` mean?</summary>

Owner: read, write, execute (7). Group: read, execute (5). Others: read, execute (5). Common for scripts and programs.
</details>

<details>
<summary>2. What is the difference between `chmod` and `chown`?</summary>

`chmod` changes what actions are allowed (the mode). `chown` changes who owns the file (user and group).
</details>

<details>
<summary>3. What is `sudo`?</summary>

It runs a command with the privileges of another user, usually root, if the policy in `/etc/sudoers` allows it. It lets you avoid logging in as root.
</details>

<details>
<summary>4. What are `/etc/passwd` and `/etc/shadow`?</summary>

`/etc/passwd` lists user accounts (name, user ID, home, shell) and is readable by everyone. `/etc/shadow` stores password hashes and is readable only by root.
</details>

## 🟡 Practical

<details>
<summary>5. What does the execute bit mean on a directory?</summary>

It allows you to enter the directory and access items by name. Without it, you cannot `cd` into it or open files inside, even if you can read the directory listing.
</details>

<details>
<summary>6. What are setuid, setgid, and the sticky bit?</summary>

setuid: an executable runs with its owner's privileges. setgid on a directory: new files inherit the directory's group. Sticky bit on a directory: only a file's owner can delete or rename it (used on `/tmp`).
</details>

<details>
<summary>7. How do you add a user to a group safely?</summary>

`sudo usermod -aG <group> <user>`. The `-a` appends. Without it, existing supplementary groups are replaced. The user must log in again for the change to apply.
</details>

## 🔴 Scenario

<details>
<summary>8. A script fails with "Permission denied". How do you troubleshoot?</summary>

Check `ls -l` for the execute bit and the owner. Check the directory permissions on the whole path with `namei -l <path>`. Check whether the filesystem is mounted `noexec`. Check the shebang line and that the interpreter exists. Fix with the least change, usually `chmod u+x` or running it with the interpreter.

**Interviewer looks for:** that you check the whole path, not only the file.
</details>

<details>
<summary>9. SSH says "UNPROTECTED PRIVATE KEY FILE". What is wrong and how do you fix it?</summary>

The private key is readable by other users, so SSH refuses to use it. Set `chmod 600 key.pem` and make sure you own it.
</details>

<details>
<summary>10. A web server cannot read `/var/www/site/index.html`. What do you do?</summary>

Check which user the server runs as (for example `www-data`). Check permissions on the file and every parent directory (`namei -l`). Fix by giving that user group read access (change group or add it to the right group) instead of using `777`. Check SELinux or AppArmor if the basics are fine.

**Interviewer looks for:** least privilege, not `chmod 777`.
</details>
