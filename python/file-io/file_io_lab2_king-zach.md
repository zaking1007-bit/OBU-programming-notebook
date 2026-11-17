# File I/O Lab Feedback (Part 2) — Zach King

**Assignment:** File Input/Output Lab, Part 2 (Levels 3–4: Features 3.1, 3.2, 4.1–4.4)  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `file-io-002`, commit `d44afcb` (2026-11-11)  
**Project folder:** `python/file-io/`  
**Your tests:** 18 of the 18 Level 3–4 tests in `tests/test_001.py` pass.

This part of the lab is about the required Level 3–4 functions (`load_gradebook`, `save_averages`, `word_frequency_file`, `save_inventory`, `load_inventory`, `records_csv_to_json`, `planet_report` and `compare_roster_files`) and their tests in `tests/test_001.py`. The menus are optional, so they aren't reviewed here.

All file paths are relative to `python/file-io/`, and the line numbers refer to commit `d44afcb`. That commit is on your `file-io-002` branch, not `main`; view it with `git show d44afcb:python/file-io/src/main.py`, and merge the branch into `main` when you're ready.

## Defects

No defects found: every Level 3–4 function passes its tests, the additional checks and the file-handling rules. Two things worth trying next:

- Run the program and walk through each Level 3–4 menu with a mistyped file name and `two` at the minimum-count prompt, to check the `[ERROR]` and `[INFO]` messages in PRD Section 5.
- Try `planet_report` on a file where two planets have the same distance. The PRD keeps the **first** one as both fastest and slowest when every period ties.

## How your functions did

Your functions were run against the Level 3–4 tests you have, plus additional checks: blank rows and trailing commas, names with spaces, extra punctuation, short and long rows, `0` and negative distances, ties, duplicate and blank roster names, and that no output file is created when an input is missing. The **Required tools** column checks that the function uses the `csv`/`json` tool and the comprehension the PRD names.

| Feature | Function(s) | Your tests | Additional checks | Required tools | |
|:-:|---|:-:|:-:|:-:|:-:|
| 3.1 | `load_gradebook`, `save_averages` | 4 of 4 | 6 of 6 | 3 of 3 | ✓ |
| 3.2 | `word_frequency_file` | 3 of 3 | 5 of 5 | 2 of 2 | ✓ |
| 4.1 | `save_inventory`, `load_inventory` | 4 of 4 | 4 of 4 | 3 of 3 | ✓ |
| 4.2 | `records_csv_to_json` | 2 of 2 | 5 of 5 | 2 of 2 | ✓ |
| 4.3 | `planet_report` | 3 of 3 | 6 of 6 | 2 of 2 | ✓ |
| 4.4 | `compare_roster_files` | 2 of 2 | 4 of 4 | 3 of 3 | ✓ |

**File-handling rules** (every `open()` inside `with`, `encoding="utf-8"` everywhere, `newline=""` for CSV files, and no `os`/`pathlib`/`collections`/`lambda`): all met.
