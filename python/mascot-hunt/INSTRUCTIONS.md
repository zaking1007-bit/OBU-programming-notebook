# The Missing Mascot (Version A)

It's homecoming week on Bison Hill, and **Shaz**, the OBU Bison mascot costume, has disappeared! Your job is to follow the trail through **six clues** and find where Shaz is hidden. You will use **lists, tuples, dictionaries, and sets** to solve the clues.

This is an **individual** activity. You can ask the instructor for help, but your code should be your own.

## What's in this folder

| File | What it is |
|---|---|
| `INSTRUCTIONS.md` | This file. |
| `hunt.py` | **You work here.** It has all the case data and Clue 1. |
| `hunt_helper.py` | Checks your answers and unlocks the next clue. **Don't change this file.** You don't need to open it either (the clues inside are scrambled). |

## Getting started

1. Open the `version_a` folder in VS Code.
2. Open `hunt.py`. At the top is the **case data**: several lists, tuples, dictionaries, and sets. **Do not change the case data.**
3. Scroll down to **Clue 1** and read it.
4. Run the file from the terminal (make sure you are in this folder):
   ```bash
   python hunt.py
   ```
   Nothing will print yet. That's fine.

## Solving a clue

1. Under the clue, write Python code that **computes** the answer from the case data. Store the answer in a variable and `print()` it so you can see it.
2. Check your answer by adding a line like this one, then run the file again:
   ```python
   unlock(1, building)
   ```
   - The first number is the clue number (1–6).
   - The second is your answer. The clue tells you whether it should be a string (`str`) or a whole number (`int`).
3. **If your answer is right,** the next clue is printed in the terminal. **Copy the clue into `hunt.py` as a comment** under that clue's heading so you don't lose it. (Put `#` at the start of each line, or select the lines and press **Ctrl+/** on Windows or **Cmd+/** on a Mac.)
4. **If your answer is wrong,** you will see `not quite right`. Read the clue again, `print()` the values your code is using, and try again. Every clue has a trap for common mistakes, so read carefully!

Each `unlock(...)` line stays in your file, so running the file again reprints the clues you have already solved. That's normal.

You'll need the answer to each clue to solve the next one, so keep your answers in variables (for example `building`, `room`, `owner`).

## Rules

- **Your code must compute every answer.** Don't count by hand or type an answer you figured out by reading the data. Your instructor may look at your code.
- **You can use:** lists, tuples, dictionaries, sets, `for` and `while` loops, `if` statements, comprehensions, and built-in functions like `len()`, `sum()`, `max()`, `sorted()`, and `.split()`.
- **Don't use:** the `collections` module (`Counter`, `defaultdict`, ...), `lambda`, or classes.
- **Don't change** the case data or `hunt_helper.py`.

## Finishing

When you solve Clue 6, the program tells you how to finish. Add this line, using your name **exactly as it appears on Canvas** and your Clue 6 answer:

```python
finish("First Last", hideout)
```

It prints a **completion code** like `SHAZ-A-XXXXXX`. Submit:

1. your completion code, and
2. your `hunt.py` file

to the Canvas assignment.

## Stuck?

- `print()` the value and the `type()` of every variable you're using. Most mistakes show up right away.
- Make sure you're using **your** answer from the clue before (for example, the locker chain in Clue 3 starts at your Clue 2 room).
- Ask your instructor for a hint.
