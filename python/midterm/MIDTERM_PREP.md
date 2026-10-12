# CIS 1703 Midterm: How to Prepare

The midterm starts in class on **Tuesday, October 13**. This guide explains how the exam works, what to review, and what to set up **tonight** so you don't lose exam time on setup problems.

---

## How the exam works

You'll write **8 Python functions**, each one a new problem that builds on a feature you already built in the **String Operations Lab** or the **Arithmetic Operations Lab**. The problems alternate between the two labs, and there is one problem for each lab level (1.1, 1.2, 2.1, 2.2, 3.1, 3.2, 4.1, 4.2).

| Part | Where | Time | Problems | Points |
|---|---|---|---|---|
| **1** | In class | 75 minutes | 4 problems from lab Levels 1–2 | 40 (10 each) |
| **2** | Take-home | Due **5:00 PM, Wednesday, October 14** | 4 problems from lab Levels 3–4 | 60 (15 each) |

- **Part 1** problems are close to what you built in the labs.
- **Part 2** problems are new, but they use the same skills as the lab features they build on.
- Every problem is a **pure function**: it takes parameters and **returns** a value. There is **no menu**, and you won't use `input()` or `print()` at all.
- Each problem comes with a written specification and examples, and it is graded by automated `pytest` tests.

---

## What to review

The best preparation is to **re-solve your lab features from scratch**, without looking at your old code. Write each one as a function that returns its result instead of printing it, and make the output match the lab's examples exactly.

Make sure you're comfortable with these skills:

**Strings**
- Cleaning and changing case: `.strip()`, `.lower()`, `.upper()`, `.capitalize()`, `.title()`
- Indexing and slicing: `text[0]`, `text[-1]`, `text[start:end:step]`, `len()`
- Searching and counting: `.find()`, `.count()`, `in`, `.startswith()`, `.replace()`
- Testing characters: `.isalpha()`, `.isdigit()`, `.isalnum()`, `.isupper()`, `.isspace()`
- Splitting text into words with `.split()`, and building a new string in a loop with `+=`
- f-strings, including multi-line results with `\n`

**Arithmetic**
- All the operators: `+`, `-`, `*`, `/`, `//`, `%`, `**`, and operator precedence
- What `//` and `%` do with negative numbers
- Even/odd and divisibility tests with `%`
- Rounding: `round()`, `math.ceil()`, `math.floor()`, `math.sqrt()`, and formatting with `:.2f`
- `abs()`, `max()`, and `min()`

**Logic and loops**
- `if` / `elif` / `else`, including conditions joined with `and` and `or`
- `for` loops over a string, over a list of words, and over `range()`
- `while` loops that run until a condition is met
- Validating input **before** using it, and returning an error message string when it's bad
- Keeping a running count, a running total, or the largest value seen so far

---

## Set up tonight

Do these three things **before class**, so a setup problem doesn't eat into your 75 minutes.

1. **Commit and push everything** in your course repository. Run `git status`. It should say `nothing to commit, working tree clean`. Your exam arrives with `git pull`, and uncommitted or unpushed work can cause a merge conflict on exam day.
2. **Check your `cis-1703` environment.** Activate it and run `pytest` in one of your labs. The tests should run. **Write down the activation command you used**, because you'll need it in class:

   | Terminal | Command |
   |---|---|
   | macOS or Linux | `source <path to cis-1703>/bin/activate` |
   | Windows PowerShell | `<path to cis-1703>\Scripts\Activate.ps1` |
   | Windows Command Prompt | `<path to cis-1703>\Scripts\activate.bat` |
   | Conda (only if you use Conda) | `conda activate cis-1703` |

   When the environment is active, your prompt starts with `(cis-1703)`. If PowerShell says `running scripts is disabled on this system`, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, and activate again.
3. **Check that you can push to GitHub.** Make a small change in one of your labs, then:

   ```sh
   git add <the file you changed>
   git commit -m "Setup check"
   git push origin main
   ```

   If Git asks you to sign in and the push fails, get it fixed **before** class. A push that fails at the end of class means a late Part 1.

---

## On exam day

**Starting the exam.** Your exam will be pushed to your repository, in the `python/midterm` folder. At the start of class:

```sh
cd <your repository folder>
git pull origin main
cd python/midterm
```

Then activate your environment and run the tests. Every test fails at first with `NotImplementedError`. That's expected, because you haven't written the functions yet. The exam's README has the full instructions.

**Submitting.** You submit by pushing to the `main` branch. From the `python/midterm` folder:

```sh
pytest                              # check that your file runs
git add src/main.py
git commit -m "Midterm Part 1"      # "Midterm Part 2" for the take-home
git push origin main
```

- **Part 1** is graded from the last commit you push **before class ends**.
- **Part 2** is graded from the last commit you push **before 5:00 PM on Wednesday, October 14**.
- The **push** time is what counts, not the commit time. Push before you leave class.

---

## Resources

**Allowed (both parts):** the exam's specification and README, your own lab code, the [Python documentation](https://docs.python.org/3/), web searches, the course's **BoodleBox coach**, and the course **support videos**.

**Not allowed:** submitting code written by someone else, or getting help from another person.

The BoodleBox coach and the support videos are set up to explain concepts and error messages and to help you find bugs. They will **not** write code for you: every line you submit must be your own.

The BoodleBox coach and the support videos are also good tools for preparing tonight.

---

## How the exam is graded

- **Each problem is scored by its tests:** points × (tests passed ÷ tests for that problem). You'll be able to run the tests yourself, so you'll know your score before you submit.
- **A problem scores 0** if its function calls `input()` or `print()`, or if it returns answers matched to the test inputs instead of computing them.
- **A syntax error fails every test**, so every problem scores 0. Always run `pytest` one last time before you push.
- **Earn-back for Part 1:** you can keep fixing the Part 1 problems at home. Fixes in your final push earn back **half** of the Part 1 points you missed. A worse final version never lowers your Part 1 score.

---

## Tips

- **Exact output matters.** `"Total: 5"` and `"total: 5"` are different strings. Watch spaces, capital letters, punctuation, and `\n`.
- **Read the examples first.** Every problem has examples, and the tests use the same calls plus a few more.
- **Check edge cases:** empty strings, zero, and negative numbers.
- **A `return` inside a loop** stops the function at the first item. Make sure that's what you want.
- **Don't get stuck.** Every problem in a part is worth the same. Move on and come back.
- **Get some sleep.** You'll have until 5:00 PM Wednesday for Part 2.
