# Project 2, Week 1 Feedback — Zach King

**Project:** C. Word Guess  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `word-guess-project`, commit `5a2dcb9` (2026-11-23)  
**Project folder:** `python/projects/word-guess/`

Week 1 is the "Read" week (week 3 in the README): run the program, answer `WORKSHEET.md`, and write the first functions (`load_words`, `is_valid_guess`, `score_guess`) until their tests pass. Line numbers refer to the reviewed commit.

## Week-1 functions

Your `logic.py` was run against the provided `test_logic.py`.

| Function | Tests passing |
|---|:-:|
| `load_words` | 3 of 3 ✓ |
| `is_valid_guess` | 4 of 4 ✓ |
| `score_guess` | 9 of 9 ✓ |

All provided tests: 35 of 35 pass.

## Worksheet

Questions 3, 4, 5, 8, 9, 10 are answered well. The rest need another look:

| Q | | What to add or fix |
|:-:|---|---|
| 1 | Partly there | It prints a note that `load_words()` isn't written yet and that the game needs it, then stops: without the word lists there is no secret word and nothing to check guesses against. |
| 2 | Partly there | `NotImplementedError` is right, but there are 35 tests. |
| 6 | Partly there | It is `call_logic` that catches the error and returns the old keyboard. Also answer the last part: it adds the name to the `missing` set, so the note is printed only the first time. |
| 7 | Partly there | Give the result: gray, gray, gray, green, green. The answer has one `e`, and the green at the end uses it, so another `e` is gray, not yellow. |

## Code

- `is_valid_guess` (`logic.py:79-82`): `if ...: return True else: return False` can be `return ...` directly.
- `update_keyboard` (`logic.py:164-166`) types `"gray"`, `"yellow"` and `"green"`; use `GRAY`, `YELLOW` and `GREEN` from the top of the file.
- The comment on `logic.py:201-202` isn't right: `guesses - 1` is there because list positions start at 0.

## Other notes

- This work is on the `word-guess-project` branch, not `main`. Merge it into `main` when you finish.
- All 35 provided tests pass, and `REFLECTION.md` is started. You are ahead of schedule.
- `__pycache__` files and `data/stats.json` are committed. They are made when the program runs and should not be in the repository.

## Next

- All 35 provided tests pass. Next: one extension with at least three tests of your own in `test_extension.py`, then the last `REFLECTION.md` prompt.
