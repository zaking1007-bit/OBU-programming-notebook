# Collections Lab Feedback — Zach King

**Assignment:** Python Collections Lab, Part 1 (Levels 1–2: Features 1.1, 1.2, 2.1, 2.2)  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `main`, commit `1cd45e0` (2026-10-26)  
**Project folder:** `python/collections/`  
**Your tests:** 24 of the 24 Level 1–2 tests in `tests/test_001.py` pass.

All file paths are relative to `python/collections/`, and the line numbers refer to commit `1cd45e0`. The **Requirement** column shows which feature each item relates to; "General" items are about the menus or the file as a whole.

## Defects

Every Level 1–2 function passes all checks, and the running program matches the PRD sessions, including every bad-input case. Excellent work.

## How your functions did

Your functions were run against the Level 1–2 tests you have, plus additional checks of edge cases (single values, negative and empty inputs, rounding, and that each function returns a **new** list).

| Feature | Function(s) | Your tests | Additional checks | |
|:-:|---|:-:|:-:|:-:|
| 1.1 | `list_stats` | 4 of 4 | 4 of 4 | ✓ |
| 1.2 | `format_record` | 3 of 3 | 3 of 3 | ✓ |
| 2.1 | `add_item`, `remove_item` | 7 of 7 | 5 of 5 | ✓ |
| 2.2 | `rotate_list`, `chunk_list` | 10 of 10 | 9 of 9 | ✓ |

## How the running program did

Each case was typed into `python src/main.py` from the project folder, starting at the main menu.

| Case | Expected | Yours | |
|---|---|---|:-:|
| 1.1 Statistics: `4, 8, 15, 16, 23, 42` | `Count: 6` … `Average: 18.0` | as expected | ✓ |
| 1.1 Statistics: `4, 8, fifteen` | `[ERROR] 'fifteen' is not a valid number…`, no crash | `[ERROR] 'fifteen' is not a valid number…` | ✓ |
| 1.1 Statistics: `4,, 8, ` (empty pieces) | empty pieces ignored: `Count: 2` | as expected | ✓ |
| 1.2 Record: `Ada Lovelace`, `1001`, `3.9` | `GPA: 3.90` | as expected | ✓ |
| 1.2 Record: student ID `abc` | `[ERROR] Invalid integer provided…`, no crash | as expected | ✓ |
| 1.2 Record: GPA `x` | an error message, no crash | as expected | ✓ |
| 2.1 Shopping list: add `Milk`, add `eggs`, add ` MILK `, remove `milk`, done | `[INFO] 'milk' is already on the list.`; final list `eggs` | as expected | ✓ |
| 2.2 Rotator & Chunker: `a, b, c, d, e, f, g`, k `2`, size `3` | `f, g, a, b, c, d, e`; chunks `a, b, c` / `d, e, f` / `g` | as expected | ✓ |
| 2.2 Rotation amount `two` | `[ERROR] Invalid integer provided…`, no crash | as expected | ✓ |
| 2.2 Chunk size `three` | `[ERROR] Invalid integer provided…`, no crash | as expected | ✓ |
