# Interview questions: Class 36 (Python basics)

## 🟢 Basic

<details>
<summary>1. What is the difference between a list, a tuple, a set, and a dictionary?</summary>

A list is ordered and changeable. A tuple is ordered and fixed. A set holds unique items with no order. A dictionary maps keys to values.
</details>

<details>
<summary>2. Why would you use Python instead of Bash for a script?</summary>

When the script needs real data structures, error handling, tests, structured data (JSON, YAML), or an SDK such as boto3. Bash is better for short command glue.
</details>

<details>
<summary>3. What is an f-string?</summary>

A string with an `f` prefix that evaluates expressions inside `{}`, for example `f"{name} has {count} Pods"`.
</details>

<details>
<summary>4. How do you read a file safely?</summary>

Use `with open(path, encoding="utf-8") as f:` so the file closes automatically, and handle `FileNotFoundError` and `PermissionError` where needed.
</details>

## 🟡 Practical

<details>
<summary>5. How would you count how many times each error occurs in a log?</summary>

Loop over the lines, parse the level, and use `collections.Counter` (or a dict with `.get(key, 0) + 1`). Use `most_common(n)` for the top items.
</details>

<details>
<summary>6. What does `if __name__ == "__main__":` do?</summary>

It runs the code only when the file is run as a script, not when it is imported. It lets the same file be used by tests or other modules.
</details>

<details>
<summary>7. What are mutable default arguments and why are they a trap?</summary>

`def add(item, items=[])` creates the list once and reuses it on every call, so values pile up. Use `items=None` and create a new list inside the function.
</details>

## 🔴 Scenario

<details>
<summary>8. Your log parser crashes on one bad line in a 5 GB file. What do you do?</summary>

Handle bad lines in the parser (return `None` and count them, or log a warning), process the file line by line (do not load it all), and add a test for the bad input. Report how many lines were skipped, so a bad format does not hide silently.

**Interviewer looks for:** robust parsing and visibility of skipped data.
</details>

<details>
<summary>9. Write a function that returns the top 3 most frequent words in a text.</summary>

```python
from collections import Counter
def top3(text):
    return Counter(text.lower().split()).most_common(3)
```
Mention edge cases: punctuation, empty input, ties.
</details>

<details>
<summary>10. How do you make a script usable from CI?</summary>

Return a non-zero exit code on failure (`sys.exit(1)`), print clear messages, take input from arguments or environment variables instead of prompts, and avoid hardcoded paths.

**Interviewer looks for:** exit codes and non-interactive behavior.
</details>
