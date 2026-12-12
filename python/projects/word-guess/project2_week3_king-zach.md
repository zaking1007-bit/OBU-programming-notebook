# Project 2, Week 3 Feedback — Zach King

**Project:** C. Word Guess  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `main`, commit `10620a6` (2026-12-01)  
**Project folder:** `python/projects/word-guess/`

Week 3 is the "Extend" week (week 5 in the README): one extension, at least three tests of your own in `test_extension.py`, and the reflection. This looks at the whole project. Line numbers refer to the reviewed commit.

## Tests

All 35 provided tests pass, and all 3 of your own.

## Extension

- Word of the day: `word_of_the_day` (`logic.py:258`) counts days from `START_DATE` and wraps around the list, with a docstring. The date is passed in, so it's testable. Complete.

## Your tests

- Three passing tests: the start date, the next day, and the wrap-around. Small, hand-checkable lists, as they should be.

## Reflection

- All four answers are specific, including the `list(stats)` mix-up.

## Code

- The Week 2 notes still apply: the copy loop (use `dict(keyboard)`), colour strings instead of `GREEN`/`YELLOW`/`GRAY`, `won is True`, and the `guesses - 1` comment.
