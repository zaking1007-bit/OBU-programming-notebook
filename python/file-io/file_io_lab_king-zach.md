# File I/O Lab Feedback — Zach King

**Assignment:** File Input/Output Lab, Part 1 (Levels 1–2: Features 1.1, 1.2, 2.1, 2.2)  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `file-io-002`, commit `d44afcb` (2026-11-11)  
**Project folder:** `python/file-io/`  
**Your tests:** 18 of the 18 Level 1–2 tests in `tests/test_001.py` pass.

This part of the lab is about the required functions (`inspect_file`, `csv_column_stats`, `load_list`, `save_list`, `add_item_to_file` and `convert_temperature_file`) and the tests in `tests/test_001.py`. The menus are optional, so they aren't reviewed here.

All file paths are relative to `python/file-io/`, and the line numbers refer to commit `d44afcb`. Your local `main` doesn't have this code yet; to see these lines run `git show d44afcb:python/file-io/src/main.py`.

## Defects

Every required Level 1–2 function passes all of your tests and the additional checks. Excellent work.

## How your functions did

Your functions were run against the Level 1–2 tests you have, plus additional checks (no trailing newline, ties, blank and short rows, whitespace, rounding, and that no output file is created when the input is missing). The `csv`/`json` column checks that the function uses the tool the PRD names. Items found only by the additional checks are listed above so you can fix them before Part 2 builds on these functions.

| Feature | Function(s) | Your tests | Additional checks | `csv`/`json` use | |
|:-:|---|:-:|:-:|:-:|:-:|
| 1.1 | `inspect_file` | 4 of 4 | 5 of 5 | — | ✓ |
| 1.2 | `csv_column_stats` | 6 of 6 | 8 of 8 | ✓ | ✓ |
| 2.1 | `load_list`, `save_list`, `add_item_to_file` | 6 of 6 | 7 of 7 | ✓ | ✓ |
| 2.2 | `convert_temperature_file` | 2 of 2 | 4 of 4 | ✓ | ✓ |

**File-handling rules** (every `open()` inside `with`, `encoding="utf-8"` everywhere, `newline=""` for CSV files, and no `os`/`pathlib`/`collections`/`lambda`): all met.
