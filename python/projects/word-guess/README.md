# C. Word Guess

Rebuild a word game you probably already know. The player has 6 tries to guess a secret
5-letter word. After each guess, every letter is colored:

* **green:** right letter, right spot
* **yellow:** the letter is in the word, but in a different spot
* **gray:** the letter isn't in the word

The game loop, the colored board, the on-screen keyboard and the statistics screen are already
written in `main.py`. **Your job is the rules:** eight functions in `logic.py`, from reading the
word list to working out the colors to keeping score across games. Every one of them is tested.

## 1. Setup

This project needs nothing beyond Python itself.

**Check pytest.** The tests use pytest. If this prints a version number, you're set; if not,
install it with `python3 -m pip install pytest` (Mac) or `py -m pip install pytest` (Windows).

| Mac | Windows |
|---|---|
| `python3 -m pytest --version` | `py -m pytest --version` |

## 2. The files

```
your project folder
  main.py            the game loop, board, keyboard and stats screen (read it, don't change it)
  logic.py           YOUR work: eight functions marked TODO
  test_logic.py      tests for your functions; run them as you go (don't change this file)
  test_extension.py  your own tests for your extension go here
  data/              the word lists (and, once you've played, your saved statistics)
  README.md          this file
  WORKSHEET.md       the code-reading worksheet; write your answers in it
  REFLECTION.md      your reflection
```

## 3. Running things

Open a terminal in this folder (in VS Code: **Terminal → New Terminal**).

| What | Mac | Windows |
|---|---|---|
| Run the provided tests | `python3 -m pytest test_logic.py` | `py -m pytest test_logic.py` |
| Run some of the tests | `python3 -m pytest -k score_guess` | `py -m pytest -k score_guess` |
| Run all tests, yours too | `python3 -m pytest` | `py -m pytest` |
| Play | `python3 main.py` | `py main.py` |
| Play without colors | `python3 main.py --plain` | `py main.py --plain` |

A failing test shows what was expected and what your function returned. Until you've written a
function, its tests fail with `NotImplementedError`. If pytest isn't installed,
`python3 test_logic.py` (Mac) or `py test_logic.py` (Windows) runs the provided tests without it.

**Plain mode** shows `[A]` for green, `(A)` for yellow and a lowercase `a` for gray. Use it if the
colors don't show up in your terminal, or if they're hard to tell apart.

**You can play before you've finished.** The game needs `load_words` and `score_guess` to run at
all. While any other function isn't written yet, the game skips that part (the keyboard, the
statistics, and so on) and tells you which function it's waiting for.

## 4. How the game uses your functions

```mermaid
flowchart TD
    S["Start: load_words (both word lists), load_stats"] --> P["Pick a secret word at random"]
    P --> I["Ask for a guess"]
    I --> V{"is_valid_guess?"}
    V -- no --> I
    V -- yes --> C["score_guess: work out the colors"]
    C --> K["update_keyboard: color the keyboard"]
    K --> W{"Guessed it, or<br/>out of guesses?"}
    W -- no --> I
    W -- yes --> R["record_game, save_stats, win_percentage: update and show the statistics"]
    R --> P
```

A **score** is a list of five colors, one per letter of the guess, such as
`["yellow", "green", "green", "gray", "green"]` for the guess "crane" when the answer is "trace".

The **statistics** are a dict saved in `data/stats.json`:

```python
{"played": 7, "wins": 5, "current_streak": 2, "max_streak": 3,
 "guess_counts": [0, 1, 2, 1, 1, 0]}   # wins on the 1st guess, 2nd guess, ... 6th guess
```

## 5. Suggested order

| Order | Functions | What you'll see in the game |
|---|---|---|
| 1 | `load_words` | The game starts |
| 2 | `is_valid_guess` | Made-up words are rejected |
| 3 | `score_guess` | You can play! Get the simple cases first; the repeated-letter tests can come after |
| 4 | `update_keyboard` | The keyboard shows which letters you've used |
| 5 | `record_game`, `win_percentage` | (needed for the statistics) |
| 6 | `save_stats`, `load_stats` | Statistics are shown and kept between games |

**If this is your first project (2 weeks):**

| Week | What you do |
|---|---|
| 1 | Do the worksheet, and write `load_words`, `is_valid_guess` and `score_guess`. By the end of the week you can play. |
| 2 | Finish the repeated-letter cases in `score_guess`, write the other five functions until all the provided tests pass, and write your reflection. An extension is optional, for bonus credit. |

**If this is your second project (3 weeks):**

| Week | What you do |
|---|---|
| 3 | Do the worksheet, and write `load_words`, `is_valid_guess` and `score_guess`. |
| 4 | Write the other five functions until all the provided tests pass. |
| 5 | Add one extension with at least three tests of your own, and write your reflection. |

Each function's docstring in `logic.py` says what goes in, what comes out, and gives a worked
example. Read it twice before you start writing.

## 6. The tricky parts

* **Repeated letters.** If the answer has one "e" and your guess has two, only one of them can be
  colored, and a green always wins over a yellow, even a yellow further left. The simple approach
  ("if the letter is anywhere in the answer, it's yellow") gets this wrong. Work in two passes, as
  the `score_guess` docstring describes: greens first, then yellows from what's left. The tests
  include exactly these cases; `geese` against `those` and `sassy` against `brass` are good ones
  to work through on paper first.
* **Copying a dict that has a list inside.** `dict(stats)` makes a new dict, but its
  `"guess_counts"` is still the *same* list as before, so changing it changes the original too.
  Copy that list separately with `list(...)`. A test checks this.
* **Dividing by zero.** Before anyone has played, `played` is 0, so the win percentage needs a
  special case.
* **The first time.** `data/stats.json` doesn't exist until the first game is saved, so
  `load_stats` has to handle a missing file. Look up `FileNotFoundError`.

## 7. Extensions

Required if this is your second project; optional bonus credit if it's your first. Choose **one**,
write it as new functions in `logic.py` with docstrings, and put **at least three tests** for them
in `test_extension.py`. You may change `main.py` to use your extension.

| Extension | What it involves |
|---|---|
| **Possible words helper** | `still_possible(words, rows)`: given the guesses and scores so far, which answers are still possible? A word fits if scoring each past guess against it gives the same colors the player saw, so `score_guess` does most of the work. Add a "hint" command that shows how many words are left. |
| **Hard mode** | Every guess must use what you've learned: green letters stay in their spots, and yellow letters must appear somewhere. Write a function that checks a guess against the earlier rows and explains what's wrong. |
| **Word of the day** | Everyone gets the same word on the same day. Pick it from the date: count the days since a fixed starting date and use that to index into the answer list. Pass the date in as a parameter, so your tests can choose it. |
| **Share card** | After a game, print a grid of colored squares (🟩🟨⬛) showing how the game went, without giving away the letters, like the one people post online. |

Then write your reflection in `REFLECTION.md`: what was hard, and one bug you found and how you
fixed it.
