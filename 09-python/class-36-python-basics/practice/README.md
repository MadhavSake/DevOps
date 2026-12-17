# Practice: Class 36

## 🟢 Easy

1. Print your name, the Python version, and today's date (`import sys`, `from datetime import date`).
2. Make a list of five server names and print only those that start with `web`.
3. Make a dict that maps three environments to their replica counts, and print each pair.
4. Write `is_even(n)` that returns True or False, and call it for 1 to 6.

## 🟡 Medium

5. Write `parse_cpu("85%")` that returns the number 85 as an int. Handle a value without `%`.
6. Read `sample.log` and print the first and last timestamp.
7. Count the lines per service (not only errors) with a `Counter`. Print the result sorted by count.
8. Write `error_rate(lines)` that returns errors divided by total lines, as a percentage with one decimal.
9. Build a dictionary from the log: for each service, a list of its distinct error messages.

## 🔴 Hard

10. Break-and-fix: the script crashes with `ValueError: not enough values to unpack` on a log with an empty line. Fix `parse_line` handling for blank lines and lines with fewer than five parts, and prove it with a test file.
11. Break-and-fix: you changed a list inside a `for` loop over the same list and items were skipped. Reproduce it and fix it with a new list.
12. Write `top_n(counter, n)` that returns the n biggest items, without using `most_common` (use `sorted` with a key).
13. Rewrite the Week 1 audit idea in Python: print the number of CPU cores (`os.cpu_count()`), the free disk percent (`shutil.disk_usage("/")`), and the load average (`os.getloadavg()` on Linux). Return exit code 1 if disk use is above 80 percent.

## Self-check

- I can read a file and build a dictionary of counts.
- I write small functions and call them from `main`.
- I choose Python over Bash when data is involved.

Solutions: [solutions/README.md](solutions/README.md)
