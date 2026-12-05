# Project 2, Week 2 Feedback — Zach King

**Project:** C. Word Guess  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `main`, commit `10620a6` (2026-12-01)  
**Project folder:** `python/projects/word-guess/`

Week 2 is the "Build" week (week 4 in the README): write the rest of the functions until all the provided tests pass. The week-1 functions and the worksheet were reviewed in your Week 1 feedback. Line numbers refer to the reviewed commit.

## Week-2 functions

Your `logic.py` was run against the provided `test_logic.py`.

| Function | Tests passing |
|---|:-:|
| `update_keyboard` | 5 of 5 ✓ |
| `record_game` | 6 of 6 ✓ |
| `win_percentage` | 4 of 4 ✓ |
| `save_stats` | 2 of 2 ✓ |
| `load_stats` | 1 of 1 ✓ |
| save_stats / load_stats | 1 of 1 ✓ |

Week-2 tests: 19 of 19 pass. All provided tests: 35 of 35.

## Code

- `update_keyboard`: the copy loop (`logic.py:154-155`) can be `new_keyboard = dict(keyboard)`, and `"gray"`, `"yellow"` and `"green"` (`:166-168`) should be `GRAY`, `YELLOW` and `GREEN` from the top of the file (from your Week 1 feedback).
- `record_game`: `if won is True:` (`logic.py:200`) can be `if won:`. The comment on `:203-204` still isn't right: `guesses - 1` is there because list positions start at 0.
- `data/stats.json` is the file the program writes when you play. Don't commit it.

## Next

- Week 5: one extension with at least three tests of your own in `test_extension.py`, then `REFLECTION.md`.
