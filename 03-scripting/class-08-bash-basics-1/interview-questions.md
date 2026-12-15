# Interview questions: Class 08 (Bash basics 1)

## 🟢 Basic

<details>
<summary>1. What is a shebang?</summary>

The first line of a script (`#!/usr/bin/env bash`). It tells the system which interpreter runs the file.
</details>

<details>
<summary>2. What is an exit code, and what does 0 mean?</summary>

A number a command returns when it finishes. 0 means success. Any other value means failure. `$?` holds the last exit code. CI tools and cron use it to decide whether a step passed.
</details>

<details>
<summary>3. What is the difference between single and double quotes?</summary>

Double quotes expand variables and command substitution. Single quotes keep the text exactly as written.
</details>

<details>
<summary>4. What do `&&` and `||` do?</summary>

`a && b` runs `b` only if `a` succeeds. `a || b` runs `b` only if `a` fails.
</details>

## 🟡 Practical

<details>
<summary>5. What does `set -euo pipefail` do?</summary>

`-e` stops the script on the first failing command, `-u` treats unset variables as errors, and `pipefail` makes a pipeline fail if any command in it fails. Together they stop scripts from continuing after errors.
</details>

<details>
<summary>6. Why should you quote variables like `"$file"`?</summary>

Without quotes, the shell splits the value on spaces and expands wildcards. A filename with a space becomes two arguments, which can delete or read the wrong files.
</details>

<details>
<summary>7. How do you pass arguments and set a default value?</summary>

Use `$1`, `$2`, `$#`, `"$@"`, and `${1:-default}`. Use `${1:?message}` to fail with a message when the argument is missing.
</details>

## 🔴 Scenario

<details>
<summary>8. A script worked on your laptop but fails on the server with `bad interpreter: No such file or directory`. Why?</summary>

The file likely has Windows line endings (`\r\n`), so the shebang becomes `bash\r`. Convert it with `dos2unix script.sh` or `sed -i 's/\r$//' script.sh`, and keep LF endings in Git. Also check that the interpreter path exists.

**Interviewer looks for:** knowing the CRLF problem, which is common for Windows users.
</details>

<details>
<summary>9. Your CI step runs a script that fails halfway but the pipeline shows green. What do you check?</summary>

Whether the script uses `set -e` or checks exit codes, whether a pipe hides the failure (use `pipefail`), whether the last command returns 0 even if earlier ones failed, and whether the CI step ignores errors (for example `|| true`).

**Interviewer looks for:** understanding that the final exit code decides pass or fail.
</details>

<details>
<summary>10. What is dangerous about `rm -rf $DIR/*` and how do you make it safe?</summary>

If `$DIR` is empty it becomes `rm -rf /*`, and if it has spaces it splits into several paths. Quote it and fail if empty: `rm -rf "${DIR:?}"/*`, use `set -u`, and test with `echo` first.
</details>
