# J. Monte Carlo Probability Lab

Some probability questions are hard to work out on paper but easy to *simulate*: run the
experiment thousands of times and count what happens. In this project you'll estimate π by
throwing random darts, find out how likely it is that two people in a room share a birthday,
settle the famous Monty Hall puzzle, follow a randomly stumbling walker, and watch dice totals
form a bell curve. Then you'll compare your results with the exact answers.

The menu, the questions, the printed tables and the charts are already written in `main.py`.
**Your job is the experiments:** eight functions in `logic.py`. Every one of them is tested, and
each menu option starts working as soon as the functions it needs are written.

## 1. Setup

This project needs nothing beyond Python itself.

1. **Check pytest.** The tests use pytest. If this prints a version number, you're set; if not,
   install it with `python3 -m pip install pytest` (Mac) or `py -m pip install pytest` (Windows).

   | Mac | Windows |
   |---|---|
   | `python3 -m pytest --version` | `py -m pytest --version` |

2. **Charts (optional).** If the `matplotlib` package is installed, the program offers to draw a
   chart after each experiment. Without it, you still get every table and a text chart. To add
   it: `python3 -m pip install matplotlib` (Mac) or `py -m pip install matplotlib` (Windows).

## 2. The files

```
your project folder
  main.py            the menu, questions, tables and charts (read it, don't change it)
  logic.py           YOUR work: eight functions marked TODO
  test_logic.py      tests for your functions; run them as you go (don't change this file)
  test_extension.py  your own tests for your extension go here
  data/              a board-game layout for one of the extensions
  README.md          this file
  WORKSHEET.md       the code-reading worksheet; write your answers in it
  REFLECTION.md      your reflection
```

## 3. Running things

Open a terminal in this folder (in VS Code: **Terminal → New Terminal**).

| What | Mac | Windows |
|---|---|---|
| Run all the tests | `python3 -m pytest` | `py -m pytest` |
| Run some of the tests | `python3 -m pytest -k birthday` | `py -m pytest -k birthday` |
| Run the program | `python3 main.py` | `py main.py` |

`python3 -m pytest` runs the provided tests in `test_logic.py` and your own tests in
`test_extension.py`. To run only the provided ones, use `python3 -m pytest test_logic.py`.

A failing test shows what was expected and what your function returned. Until you've written a
function, its tests fail with `NotImplementedError`. If pytest isn't installed,
`python3 test_logic.py` (Mac) or `py test_logic.py` (Windows) runs the same tests without it.

If you choose a menu option before its functions are written, the program tells you which
function is missing and goes back to the menu.

## 4. How the program fits together

Each menu option is a function in `main.py` that asks a question or two, calls your functions in
`logic.py`, and prints the results:

```mermaid
flowchart LR
    M["main.py menu"] --> P1["1 Estimate pi"] --> EP["estimate_pi"]
    M --> P2["2 How fast does it improve?"] --> APE["average_pi_error (provided)"] --> EP
    M --> P3["3 Birthday problem"] --> BS["birthday_sim"] --> HSB["has_shared_birthday"]
    P3 --> BE["birthday_exact"]
    M --> P4["4 Monty Hall"] --> MH["monty_hall"] --> MHO["monty_hall_once"]
    M --> P5["5 Random walks"] --> AD["average_distance (provided)"] --> RW["random_walk"]
    M --> P6["6 Dice totals"] --> DS["dice_sums"]
```

`average_distance` and `average_pi_error` are already written, at the bottom of `logic.py`. Read
them: they show how a bigger experiment is built from your smaller functions.

## 5. How the tests handle randomness

Random results are different every run, so a test can't just say "the answer must be 3.14159".
The tests use two tricks:

* **Scripted tests** replace the `random` module with a stand-in that hands out numbers the test
  chose, in order. Then the right answer is known exactly. This only works if your code calls the
  random function each docstring names, with the arguments it names (for example
  `random.randint(1, 365)`), as many times as it describes. If it doesn't, the test tells you
  what it expected, such as
  `your code called random.randint(0, 364), but the docstring says random.randint(1, 365)`.
* **Seeded tests** use the real `random` module with a fixed *seed*, so every run gets the same
  numbers, and they accept any answer close to the true one.

Use the `random` that's already imported at the top of `logic.py`: write `random.randint(...)`,
not `from random import randint`. The scripted tests can't reach a function imported that way,
so `test_uses_the_random_module` checks for it and tells you which line to change.

## 6. Suggested order

The functions go from easiest to hardest. The first two use no randomness at all.

| Order | Functions | What you'll see in the program |
|---|---|---|
| 1 | `birthday_exact` | Option 3 shows the exact answers |
| 2 | `has_shared_birthday` | (used by `birthday_sim`, next) |
| 3 | `estimate_pi` | Options 1 and 2 work |
| 4 | `birthday_sim` | Option 3 adds the simulated answers |
| 5 | `dice_sums` | Option 6 works |
| 6 | `monty_hall_once`, `monty_hall` | Option 4 works |
| 7 | `random_walk` | Option 5 works |

**If this is your first project (2 weeks):**

| Week | What you do |
|---|---|
| 1 | Run the program, do the worksheet, and write `birthday_exact`, `has_shared_birthday` and `estimate_pi`. |
| 2 | Write the other five until all the provided tests pass, and write your reflection. An extension is optional, for bonus credit. |

**If this is your second project (3 weeks):**

| Week | What you do |
|---|---|
| 3 | Run the program, do the worksheet, and write `birthday_exact`, `has_shared_birthday`, `estimate_pi` and `birthday_sim`. |
| 4 | Write the other four until all the provided tests pass. |
| 5 | Add one extension with at least three tests of your own, and write your reflection. |

Each function's docstring in `logic.py` says what goes in, what comes out, and gives a worked
example. Read it twice before you start writing.

## 7. The tricky parts

* **Return a fraction, not a count.** `birthday_sim` and `monty_hall` return the *fraction* of
  trials, such as `0.507`, so divide by the number of trials at the end.
* **Start fresh every trial.** In `birthday_sim`, each trial is a new room, so make a new empty
  list of birthdays inside the loop, not before it.
* **Use your own functions.** `birthday_sim` must use `has_shared_birthday`, and `monty_hall` must
  use `monty_hall_once`. Tests check both.
* **Every total counts.** `dice_sums` must include every possible total, even ones that never
  came up (with a count of 0). Start by making all the keys, then count.
* **More trials help, but slowly.** Menu option 2 shows that 100 times more darts makes your
  estimate only about 10 times more accurate. The error shrinks like 1 / √(number of trials).
  That's the most important idea in the whole project.

## 8. Extensions

Required if this is your second project; optional bonus credit if it's your first. Choose
**one**, write it as new functions in `logic.py` with docstrings, and put **at least three tests**
for them in `test_extension.py`. Use scripted or seeded tests like the provided ones. You may add
a menu option to `main.py` to run your extension.

| Extension | What it involves |
|---|---|
| **Buffon's needle** | Drop needles at random on a floor of parallel lines and count how many cross a line. The fraction gives another estimate of π. Compare how fast it improves with the darts method. |
| **Area under a curve** | Estimate the area under y = x² from x = 0 to 1 by throwing darts at the unit square and counting the ones below the curve. The exact answer is 1/3. Then try a curve you can't integrate by hand. |
| **Board game** | `data/chutes_and_ladders.json` describes the classic Chutes and Ladders board. Simulate thousands of games to find the average number of turns a game takes, and the shortest game you see. Read the file with the `json` module, and handle the rule for overshooting square 100. |
| **Monty Hall with more doors** | With n doors, the host opens n − 2 goat doors. How often does switching win now? Compare with the exact answer, (n − 1) / n. |

Then write your reflection in `REFLECTION.md`: what was hard, and one bug you found and how you
fixed it.
