# Practice: Class 03

Use the log from the POC (run `generate-log.sh` again if you deleted it).

## 🟢 Easy

1. Print the working directory, then list all files including hidden ones, in long format.
2. Create `~/practice/a/b/c` with one command.
3. Copy `app.log` to `app-copy.log`, rename the copy to `app-old.log`, then delete it.
4. Show the first 10 and last 10 lines of `app.log`.

## 🟡 Medium

5. Count how many lines contain `WARN` or `ERROR` (hint: `grep -E "WARN|ERROR"`).
6. Which service has the most `ERROR` lines? Print the service name and count.
7. List the five largest files and folders under `/var` (some permission errors are normal). Send errors to `/dev/null`.
8. Find all `*.log` files under `/var/log` modified in the last 24 hours.

## 🔴 Hard

9. Write one pipeline that prints the top 3 most common messages in the ERROR lines.
10. Break-and-fix: run `grep ERROR /var/log/nonexistent.log > out.txt 2> err.txt`. Explain what ended up in each file. Then rewrite the command to put both in one file.
11. Mini challenge: you are given a disk that is 95 percent full. Write the exact commands you would run, in order, to find what is using the space.

## Self-check

- I can explain absolute vs relative paths.
- I can combine `grep`, `sort`, `uniq`, and `wc` in a pipeline.
- I can explain `>`, `>>`, and `2>`.

Solutions: [solutions/README.md](solutions/README.md)
