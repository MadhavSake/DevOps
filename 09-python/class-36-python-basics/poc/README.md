# POC 36: Run the tour and summarize a log

**Goal:** Run two small scripts, change them, and write your own small function.
**Time:** 30 min
**Track:** Local only (Python 3.10 or newer). No AWS and no cost.

Files: [tour.py](tour.py), [log_summary.py](log_summary.py), [sample.log](sample.log).

## Part A: set up

```bash
cd 09-python/class-36-python-basics/poc
python3 --version
python3 tour.py
```

Expected: lines about `web-1`, a parsed log line, a dict printout, `OK`, `WARN`, `WARN` for 42, 80, and 91, and a list of squares.

Change three things in `tour.py` (a name, a limit, a number) and run it again to see the effect.

## Part B: summarize the log

```bash
python3 log_summary.py
python3 log_summary.py sample.log --max-errors 5; echo "exit code: $?"
python3 log_summary.py sample.log --max-errors 20; echo "exit code: $?"
```

Expected: INFO 15, ERROR 7, WARN 3, errors per service (payment 5, orders 1, search 1), the top error messages, and exit code 1 for `--max-errors 5` (7 is above 5) and 0 for `--max-errors 20`.

Compare with the Bash version from Week 1:

```bash
grep -c ERROR sample.log
awk '{print $3}' sample.log | sort | uniq -c
```

Same numbers, different tool.

## Part C: read the code

Open `log_summary.py` and answer on paper:

1. What does `parse_line` return for a line with too few parts, and why?
2. Why is `Counter` used instead of a plain dict?
3. Where does the script set the exit code?
4. Why is the code inside `main` and not at the top level? (Hint: tests and imports in Class 37.)

## Part D: write your own

Create `slow_requests.py` that reads `sample.log` and prints all `WARN` lines with the service name in upper case, numbered from 1. Start from this skeleton:

```python
with open("sample.log", encoding="utf-8") as handle:
    count = 0
    for line in handle:
        ...
```

Then extend it: take the file name from `sys.argv`, and print a count at the end.

## Part E: the same task in the shell

Write a one-line Bash command that does Part D. Which one was faster to write, and which one is easier to extend with a second rule?

## Verify

- `tour.py` and `log_summary.py` run on your machine.
- The exit codes match the limits you set.
- You can explain the dict and Counter pattern in your own words.

## Cleanup

Nothing to clean up. Keep your `slow_requests.py`.
