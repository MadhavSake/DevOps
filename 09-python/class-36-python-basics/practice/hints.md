# Hints: Class 36

- **Task 1:** `sys.version`, `date.today()`.
- **Task 2:** `[s for s in servers if s.startswith("web")]`.
- **Task 5:** `int(text.strip().rstrip("%"))`.
- **Task 6:** Read all lines into a list, then use `lines[0]` and `lines[-1]`.
- **Task 7:** `Counter(line.split()[3] for line in lines)`.
- **Task 8:** `100 * errors / total`, formatted with `f"{rate:.1f}%"`.
- **Task 9:** `defaultdict(set)` or a dict of sets.
- **Task 10:** Check `if not line.strip(): continue` and the number of parts.
- **Task 11:** Loop over `list(items)` or build `kept = [...]`.
- **Task 12:** `sorted(counter.items(), key=lambda kv: kv[1], reverse=True)[:n]`.
- **Task 13:** `shutil.disk_usage("/")` returns total, used, and free in bytes.
