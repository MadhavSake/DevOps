# POC 08: Three small scripts

**Goal:** Write, run, and test three scripts that use variables, arguments, conditions, and exit codes.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL). Cost: free.

Reference versions are in this folder. Type the scripts yourself first, then compare.

## Setup

```bash
mkdir -p ~/devops/bash-poc && cd ~/devops/bash-poc
```

## Script 1: greet.sh (arguments and defaults)

Create `greet.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

name="${1:-friend}"
echo "Hello, $name. Today is $(date +%F)."
echo "You gave $# argument(s)."
```

Run:

```bash
chmod +x greet.sh
./greet.sh
./greet.sh Madhav
./greet.sh "Madhav Sake"
```

Expected: `Hello, friend...`, then `Hello, Madhav...`, then the full name with both words.

## Script 2: check-file.sh (conditions and exit codes)

Reference: [check-file.sh](check-file.sh). It takes a path, prints whether it is a file, a directory, or missing, and returns 0, 0, or 1.

```bash
chmod +x check-file.sh
./check-file.sh /etc/hosts;   echo "exit code: $?"
./check-file.sh /etc;         echo "exit code: $?"
./check-file.sh /nope;        echo "exit code: $?"
./check-file.sh;              echo "exit code: $?"
```

Expected exit codes: `0`, `0`, `1`, `2` (the last one is the usage error).

## Script 3: disk-check.sh (numbers and a threshold)

Reference: [disk-check.sh](disk-check.sh). It reads the usage percentage of `/` and compares it with a limit you can pass as the first argument.

```bash
chmod +x disk-check.sh
./disk-check.sh            # default limit 80
./disk-check.sh 1          # limit 1 percent: should warn and exit 1
echo $?
```

## Use `&&` and `||`

```bash
./check-file.sh /etc/hosts && echo "found it"
./check-file.sh /nope || echo "not found, continuing anyway"
```

## Check your scripts

```bash
sudo apt install -y shellcheck
shellcheck *.sh
```

Fix anything shellcheck reports.

## Verify

- `./greet.sh "Madhav Sake"` prints one name, not two arguments.
- The exit codes of `check-file.sh` are 0, 0, 1, 2.
- `./disk-check.sh 1` exits with 1.
- `shellcheck` reports nothing.

## Cleanup

```bash
rm -r ~/devops/bash-poc
```
