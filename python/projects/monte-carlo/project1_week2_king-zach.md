# Project 1, Week 2 Feedback — Zach King

**Project:** J. Monte Carlo Probability Lab  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `monte-carlo-project`, commit `a6226ec` (2026-11-13); also merged into `main`  
**Project folder:** `python/projects/monte-carlo/`

Week 2 is the "Build" week: write the rest of the functions until every provided test passes, and write `REFLECTION.md`. An extension is optional, for bonus credit. Line numbers refer to the reviewed commit.

## Tests

Your `logic.py` was run against the provided `test_logic.py`.

| Function | Tests passing |
|---|:-:|
| `estimate_pi` | 5 of 5 ✓ |
| `has_shared_birthday` | 3 of 3 ✓ |
| `birthday_sim` | 3 of 3 ✓ |
| `birthday_exact` | 4 of 4 ✓ |
| `monty_hall_once` | 3 of 3 ✓ |
| `monty_hall` | 3 of 3 ✓ |
| `random_walk` | 4 of 4 ✓ |
| `dice_sums` | 4 of 4 ✓ |

All provided tests: 30 of 30 pass.

## Reflection

Every prompt is answered with specific detail about your own work. Well done.

## Code

- Every line has a comment that repeats what the code says (`x = 0  # Start the walk at the horizontal coordinate 0.`). Comment the *why* or the tricky part, not every line; good names do the rest.
- The provided comment `# north, east, south, west` was deleted from `DIRECTIONS` (`logic.py:23`), and trailing spaces were added to the provided `average_distance` and `average_pi_error` (`:221-236`). Leave provided code as it is.

## Other notes

- Word Guess (your second project) is already under way on `word-guess-project`.

## Next

- Week 3 starts your second project, **Word Guess**: run it, do its worksheet, and write the first functions.
