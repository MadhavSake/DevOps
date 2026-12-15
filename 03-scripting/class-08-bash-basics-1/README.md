# Class 08: Bash Basics 1

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 03 and 04

A Bash script is a text file of commands. DevOps uses scripts everywhere: CI steps, Dockerfiles, server setup, and automation. This class covers the building blocks.

## 1. Your first script

```bash
#!/usr/bin/env bash
echo "Hello, $(whoami)"
```

- The first line (**shebang**) tells Linux which program runs the file.
- Make it executable and run it:

```bash
chmod +x hello.sh
./hello.sh
bash hello.sh        # also works, without the x bit
```

## 2. Variables and quoting

```bash
name="web-1"             # no spaces around =
echo "Server: $name"     # double quotes expand variables
echo 'Server: $name'     # single quotes print the text as is
today=$(date +%F)        # command substitution
echo "${name}_backup_$today"
```

Always quote variables: `"$file"`. Without quotes, a name with a space breaks into two words.

## 3. Arguments, input, and environment

| Syntax | Meaning |
|--------|---------|
| `$1`, `$2` | First and second argument |
| `$#` | Number of arguments |
| `"$@"` | All arguments, each kept as one word |
| `$0` | Script name |
| `${VAR:-default}` | Value of `VAR`, or `default` if unset |
| `read -r answer` | Read a line from the keyboard |
| `export VAR=value` | Make a variable visible to child processes |

## 4. Exit codes

Every command returns a number. **0 = success, anything else = failure.**

```bash
ls /etc/hosts
echo $?          # 0
ls /nope
echo $?          # 2
exit 3           # your script can return a code too
```

CI systems and cron use the exit code to decide if a step passed.

## 5. Conditions

```bash
if [ -f "$file" ]; then
  echo "exists"
elif [ -d "$file" ]; then
  echo "it is a directory"
else
  echo "missing"
fi
```

| Test | True when |
|------|-----------|
| `-f file`, `-d dir` | File or directory exists |
| `-r`, `-w`, `-x` | Readable, writable, executable |
| `-z "$s"`, `-n "$s"` | String empty, string not empty |
| `"$a" = "$b"` | Strings equal |
| `$n -gt 5`, `-lt`, `-eq`, `-ne`, `-ge`, `-le` | Number comparisons |

Spaces inside `[ ]` matter: `[ -f "$file" ]`, not `[-f "$file"]`.

## 6. Combining commands

```bash
mkdir backup && echo "created"       # run the second only if the first succeeds
cd /missing || echo "cannot cd"      # run the second only if the first fails
cmd1; cmd2                           # run both, whatever happens
```

## 7. Safe scripts

Start scripts with:

```bash
set -euo pipefail
```

| Option | Effect |
|--------|--------|
| `-e` | Stop on the first failing command |
| `-u` | Treat unset variables as an error |
| `-o pipefail` | A pipe fails if any command in it fails |

Use `shellcheck` (`sudo apt install shellcheck`) to find mistakes before you run.

## Real projects

- CI steps are shell commands. A non-zero exit code fails the pipeline.
- Dockerfile `RUN` lines and entrypoint scripts are Bash
- Server bootstrap (EC2 user data) is a Bash script
- Cleanup, backup, and health-check scripts

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Spaces around `=` in `name = "x"` | `name="x"` |
| Unquoted `$var` | `"$var"` |
| `[$a -eq 1]` without spaces | `[ "$a" -eq 1 ]` |
| Forgetting the `x` bit | `chmod +x script.sh` |
| Windows line endings (`\r`) | Save with LF endings. `dos2unix script.sh` fixes it |
| `rm -rf "$DIR"/*` with `$DIR` empty | `set -u`, and `"${DIR:?}"` |

## Recap

- Shebang, `chmod +x`, then run. Use `set -euo pipefail`.
- Quote variables. Use `$(...)` for command output.
- Exit code 0 means success. `if [ ... ]` tests files, strings, and numbers.
- `&&` runs on success, `||` on failure.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
