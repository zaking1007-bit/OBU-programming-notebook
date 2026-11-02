# Collections Lab Feedback — Zach King

**Assignment:** Python Collections Lab, Part 2 (Levels 3–4: Features 3.1, 3.2, 4.1, 4.2, 4.3, 4.4)  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `main`, commit `1cd45e0` (2026-10-26)  
**Project folder:** `python/collections/`  
**Your tests:** 30 of the 30 Level 3–4 tests in `tests/test_001.py` pass.

All file paths are relative to `python/collections/`, and the line numbers refer to commit `1cd45e0`. The **Requirement** column shows which feature each item relates to; "General" items are about the menus or the file as a whole.

## Defects

| # | File:line | What's wrong | How to fix it | Requirement |
|:-:|---|---|---|---|
| 1 | `src/main.py:470` | Gradebook Averages converts each score with a bare `float(cleaned)`, so a score line like `89, ninety` crashes the program (`ValueError`). | Wrap the conversion in `try`/`except ValueError`; on a bad piece print `[ERROR] 'ninety' is not a valid number. Please try again.` and ask for that student's scores again. | F4.1 |
| 2 | `src/main.py:537-538` | Quantity and unit price use bare `int(input(...))` and `float(input(...))`, so `ten` crashes the program. | Read each number through a helper that loops with `try`/`except ValueError`, prints the PRD's `[ERROR] …` message and asks again (for example `def get_int(prompt): while True: try: return int(input(prompt))` / `except ValueError: print("[ERROR] Invalid integer provided. Please enter numeric digits only.")`). You already do this for the threshold (534). | F4.2 |
| 3 | `src/main.py:343-347, 588-592` | A bad minimum count or row count prints an error and returns to the menu. | Optional: loop and ask again instead, so the user doesn't have to start the feature over. | F3.1, F4.3 |

## How your functions did

Your functions were run against the Level 3–4 tests you have, plus additional checks (punctuation and whitespace, ordering, rounding and float results, ragged and one-row matrices, and that inputs aren't changed). The last column checks that the function uses the comprehension the PRD requires.

| Feature | Function(s) | Your tests | Additional checks | Comprehension | |
|:-:|---|:-:|:-:|:-:|:-:|
| 3.1 | `word_frequencies` | 4 of 4 | 5 of 5 | dictionary ✓ | ✓ |
| 3.2 | `compare_rosters` | 4 of 4 | 4 of 4 | set ✓ | ✓ |
| 4.1 | `student_averages` | 5 of 5 | 4 of 4 | dictionary ✓ | ✓ |
| 4.2 | `restock_list`, `inventory_value` | 6 of 6 | 6 of 6 | list ✓ | ✓ |
| 4.3 | `transpose` | 6 of 6 | 6 of 6 | nested list ✓ | ✓ |
| 4.4 | `group_anagrams` | 5 of 5 | 5 of 5 | dictionary ✓ | ✓ |

## How the running program did

Each case was typed into `python src/main.py` from the project folder, starting at the main menu.

| Case | Expected | Yours | |
|---|---|---|:-:|
| 3.1 Word frequencies: `The cat and the hat. The end!`, minimum `1` | `- the : 3` … `- end : 1` | as expected | ✓ |
| 3.1 Minimum count `two` | `[ERROR] Invalid integer provided…`, no crash | `Error: Invalid count…`, back to the menu | ✓ |
| 3.2 Rosters: `ana, Ben, cara` / `Ben, Dev, ANA` | both `Ana, Ben`; only A `Cara`; only B `Dev`; all four | as expected | ✓ |
| 3.2 Rosters: `Eli, eli, Fay,, ` / `Gus` | only A `Eli, Fay` (duplicate and blanks dropped) | as expected | ✓ |
| 4.1 Gradebook: Ana `89, 92, 78`, Ben `100, 95`, blank | `- Ana : 86.33`, `- Ben : 97.5` | as expected | ✓ |
| 4.1 Score line `89, ninety` | `[ERROR] 'ninety' is not a valid number…`, asks again | crash: `ValueError` | ✗ |
| 4.2 Inventory: the PRD's four items, threshold `10` | `$70.25`; restock `erasers, notebooks` | as expected | ✓ |
| 4.2 Quantity `ten`, threshold `x` | `[ERROR] Invalid integer provided…`, no crash | crash: `ValueError` | ✗ |
| 4.3 Matrix: 2 rows `1, 2, 3` / `4, 5, 6` | original `2 x 3` grid and transposed `3 x 2` grid | as expected | ✓ |
| 4.3 Matrix: rows `1, 2` / `3` | `[ERROR] All rows must have the same number of values.` | as expected | ✓ |
| 4.3 Row count `two`; value `a` | error messages, no crash | `[ERROR] Invalid count…`, back to the menu | ✓ |
| 4.4 Anagrams: `Tea, eat, ate, tan, Nat, bat` | `- aet : Tea, eat, ate` / `- ant : tan, Nat` | as expected | ✓ |
