# Project 1, Week 2 Feedback — Zach King

**Project:** J. Monte Carlo Probability Lab  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `monte-carlo-project`, commit `a6226ec` (2026-11-13); also merged into `main`  
**Project folder:** `python/projects/monte-carlo/`

This review covers your whole first project, Week 1 and Week 2 together: every provided test (the Week 1 and the Week 2 functions), the code-reading worksheet, `REFLECTION.md` and your code. An extension is optional, for bonus credit. Line numbers refer to the reviewed commit. It replaces the Week 2 feedback of 11/17.

## Tests

Your `logic.py` was run against the provided `test_logic.py`.

| Function | Week | Tests passing |
|---|:-:|:-:|
| `estimate_pi` | 1 | 5 of 5 ✓ |
| `has_shared_birthday` | 1 | 3 of 3 ✓ |
| `birthday_exact` | 1 | 4 of 4 ✓ |
| `birthday_sim` | 2 | 3 of 3 ✓ |
| `monty_hall_once` | 2 | 3 of 3 ✓ |
| `monty_hall` | 2 | 3 of 3 ✓ |
| `random_walk` | 2 | 4 of 4 ✓ |
| `dice_sums` | 2 | 4 of 4 ✓ |

All provided tests: 30 of 30 pass.

## Worksheet

Thanks for revising it. These questions still need another look:

| Q | | What to add or fix |
|:-:|---|---|
| 4 | Partly there | The revision answers `abc` but dropped the Enter case: an empty answer returns the default. Give the lines for both. |
| 6 | Partly there | `average_distance` calls `random_walk(steps)` once per walk (`trials` times, not 4 per trial) and returns the average straight-line distance. |

## Reflection

Every prompt is answered with specific detail about your own work. Well done.

## Code

- Every line has a comment that repeats what the code says (`x = 0  # Start the walk at the horizontal coordinate 0.`). Comment the *why* or the tricky part, not every line; good names do the rest.
- The provided comment `# north, east, south, west` was deleted from `DIRECTIONS` (`logic.py:23`), and trailing spaces were added to the provided `average_distance` and `average_pi_error` (`:221-236`). Leave provided code as it is.

## Other notes

- Word Guess (your second project) is already under way on `word-guess-project`.

## Next

- Finish `WORKSHEET.md` (see Worksheet above).
- Week 3 starts your second project, **Word Guess**: run it, do its worksheet, and write the first functions.
