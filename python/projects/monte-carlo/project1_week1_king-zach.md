# Project 1, Week 1 Feedback — Zach King

**Project:** J. Monte Carlo Probability Lab  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `monte-carlo-project`, commit `3b27787` (2026-11-10)  
**Project folder:** `python/projects/monte-carlo/`

Week 1 is the "Read" week: run the program, answer `WORKSHEET.md`, and write the first functions (`birthday_exact`, `has_shared_birthday`, `estimate_pi`) until their tests pass. Line numbers refer to the reviewed commit.

## Week-1 functions

Your `logic.py` was run against the provided `test_logic.py`.

| Function | Tests passing |
|---|:-:|
| `birthday_exact` | 4 of 4 ✓ |
| `has_shared_birthday` | 3 of 3 ✓ |
| `estimate_pi` | 5 of 5 ✓ |

All provided tests: 13 of 30 pass.

## Worksheet

Questions 2, 3, 5, 9 are answered well. The rest need another look:

| Q | | What to add or fix |
|:-:|---|---|
| 1 | Needs another look | Option 1 calls `estimate_pi` through `call_logic`, which catches the `NotImplementedError`, prints which function is missing and returns `None`; `pi_experiment` then stops and the menu comes back. |
| 4 | Partly there | Also answer `abc`: `int(text)` raises `ValueError`, which prints "Please type a whole number." and asks again. Give the line numbers. |
| 6 | Partly there | `average_distance` calls `random_walk(steps)` once per walk (`trials` times, not 4 per trial) and returns the average straight-line distance. |
| 7 | Partly there | The reason is area: the quarter circle covers π/4 of the square, so the fraction inside is about π/4. |
| 8 | Partly there | The three are right, but it is `birthday_sim` that calls `has_shared_birthday`; `birthday_exact` calls nothing. |
| 10 | Partly there | The seeded part is right. The other way is scripted tests: the `random` module is replaced with one that hands out chosen numbers, so the exact answer is known. |

## Code

- Clean and readable. Nothing to change.

## Other notes

- This work is on the `monte-carlo-project` branch, not `main`. Merge it into `main` (or keep going on the branch and merge when you finish).

## Next

- Week 2: `birthday_sim`, `dice_sums`, `monty_hall_once`, `monty_hall` and `random_walk` until all 30 tests pass, then `REFLECTION.md`.
