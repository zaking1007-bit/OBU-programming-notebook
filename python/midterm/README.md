# CIS 1703 - Midterm Exam (Form A): Strings & Arithmetic

You'll write 8 pure functions that build on the **String Operations Lab** and the **Arithmetic Operations Lab**. The full specification for every problem, with examples, is in [PRD.md](PRD.md).

The exam has two parts:

| Part | Where | Time | Problems | Points | What it checks |
|---|---|---|---|---|---|
| **1** | In class | 75 minutes | 1–4 | 40 | Lab Levels 1–2: problems close to what you built in the labs |
| **2** | Take-home | Due 5:00 PM, Wednesday, October 14 | 5–8 | 60 | Lab Levels 3–4: new problems that use the same skills |

The problems alternate between the two labs. Odd-numbered problems build on the String Operations Lab, and even-numbered problems build on the Arithmetic Operations Lab.

## Start the exam (first few minutes of class)

Your instructor has pushed your exam to your GitHub repository, in the `python/midterm` folder.

**1. Pull the exam and go to its folder:**

```sh
cd <your repository folder>
git pull origin main
cd python/midterm
```

`git pull` should finish with `Fast-forward` and list the new files in `python/midterm`. If it reports a merge conflict, or opens an editor asking for a merge message, raise your hand.

**2. Activate your `cis-1703` environment.** Use the path to wherever you created it:

| Terminal | Command |
|---|---|
| macOS or Linux | `source <path to cis-1703>/bin/activate` |
| Windows PowerShell | `<path to cis-1703>\Scripts\Activate.ps1` |
| Windows Command Prompt | `<path to cis-1703>\Scripts\activate.bat` |
| Conda (only if you use Conda) | `conda activate cis-1703` |

For example, if `cis-1703` is in your repository folder, the macOS command from `python/midterm` is `source ../../cis-1703/bin/activate`. If it is in your home folder, it is `source ~/cis-1703/bin/activate`. When the environment is active, your prompt starts with `(cis-1703)`.

**3. Check that the tests run:**

```sh
pytest tests/test_part1.py
```

`pytest` should show **20 failed**, each with `NotImplementedError`. That means everything is working: the tests run, and the functions just haven't been written yet.

| If you see | Do this |
|---|---|
| `pytest: command not found` or `No module named pytest` | Make sure your prompt shows `(cis-1703)`. If it does, run `python -m pip install -r requirements.txt`, then try again. |
| `no tests ran`, or tests from other folders | You're in the wrong folder. `cd` into `python/midterm` and try again. |
| PowerShell says `running scripts is disabled on this system` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, then activate again. |
| You don't have a `cis-1703` environment | See [Setting up an environment](#setting-up-an-environment) at the end of this README. |
| Anything else (for example, an import error) | Raise your hand. |

## Files

All paths in this README are inside `python/midterm`.

| File | What it is |
|---|---|
| `src/main.py` | **Your code goes here.** Every function is a stub that raises `NotImplementedError`. |
| `PRD.md` | The specification: what each function takes, returns, and must do, with examples |
| `tests/test_part1.py` | Tests for Problems 1–4 (don't edit) |
| `tests/test_part2.py` | Tests for Problems 5–8 (don't edit) |

## How to submit

You submit by pushing your work to the **`main`** branch of your repository on GitHub. From the `python/midterm` folder:

```sh
pytest                              # 1. check that your file runs
git add src/main.py                 # 2. stage your code
git commit -m "Midterm Part 1"      # 3. save a snapshot ("Midterm Part 2" for the take-home)
git push origin main                # 4. send it to GitHub
```

Then check that it arrived:

```sh
git status        # should say: Your branch is up to date with 'origin/main'.
```

Also open your repository on GitHub and check that `python/midterm/src/main.py` shows your latest code.

| Submission | What is graded |
|---|---|
| **Part 1** | The last commit you push to `main` **before class ends** |
| **Final** (Part 2, and earn-back for Part 1) | The last commit you push to `main` **before 5:00 PM on Wednesday, October 14** |

- **Push early and often.** Each push is a backup, and only your last push before each deadline is graded.
- **The push time is what counts**, not the time you committed. A commit you made in class but pushed after class is late for Part 1.
- **Only add `src/main.py`.** Don't commit changes to `tests/`; your code is graded with the original tests anyway.
- **`nothing to commit`** means your changes are already committed. Just run `git push origin main`.
- **Push rejected** (`Updates were rejected because the remote contains work that you do not have locally`): run `git pull origin main`, then `git push origin main` again. If it still fails, raise your hand in class, or contact your instructor before the deadline with the error message.

---

# Part 1: In class (75 minutes, 40 points)

| Problem | Function(s) | Builds On | Points | Tests |
|---|---|---|---|---|
| 1 | `format_name_tag` | Strings Lab 1.1 | 10 | `pytest -k format_name_tag` |
| 2 | `inspect_integer` | Arithmetic Lab 1.2 | 10 | `pytest -k inspect_integer` |
| 3 | `search_report` | Strings Lab 2.1 | 10 | `pytest -k search_report` |
| 4 | `miles_to_kilometers`, `kilometers_to_miles` | Arithmetic Lab 2.2 | 10 | `pytest -k miles` |

Each problem is worth the same, so don't get stuck on one. A reasonable pace is about 15 minutes per problem, which leaves time to check your work. Finished early? Start Part 2.

**Allowed:** this README, [PRD.md](PRD.md), the docstrings in `main.py`, your own String and Arithmetic lab code, the [Python documentation](https://docs.python.org/3/), web searches, the course's **BoodleBox coach**, and the course **support videos**.

**Not allowed:** submitting code written by someone else, or getting help from another person.

The BoodleBox coach and the support videos are set up to explain concepts and error messages and to help you find bugs. They will **not** write code for you: every line you submit must be your own.

**Before you leave:** commit and push with the message `Midterm Part 1` (see [How to submit](#how-to-submit)). Part 1 is graded from the last commit you push before class ends. You can keep fixing Problems 1–4 at home, and fixes in your final submission earn back **half** of the Part 1 points you missed (see [Earn-back for Part 1](#earn-back-for-part-1)).

---

# Part 2: Take-home (60 points, due 5:00 PM on Wednesday, October 14)

| Problem | Function(s) | Builds On | Points | Tests |
|---|---|---|---|---|
| 5 | `is_anagram` | Strings Lab 3.1 | 15 | `pytest -k is_anagram` |
| 6 | `split_bill` | Arithmetic Lab 3.2 | 15 | `pytest -k split_bill` |
| 7 | `encode_multitap`, `decode_multitap` | Strings Lab 4.1 | 15 | `pytest -k multitap` |
| 8 | `triangle_report` | Arithmetic Lab 4.2 | 15 | `pytest -k triangle_report` |

These are new problems, not copies of the lab features. Each one uses skills from the lab feature it builds on, plus something the lab didn't ask for. Read each problem's **Detailed Logic** in the PRD carefully, and do the checks in the order it lists them.

**Allowed and not allowed:** the same as Part 1.

**Submit:** commit and push with the message `Midterm Part 2` (see [How to submit](#how-to-submit)) by **5:00 PM on Wednesday, October 14**. Your last push before the deadline is graded. `src/main.py` holds Problems 1–8, so this is also your earn-back submission for Part 1.

---

# Grading rubric

## How each problem is scored

Each problem is scored by its tests:

> problem score = problem points × (tests passed ÷ tests for that problem)

| Problem | Points | Tests | Each test is worth |
|---|---|---|---|
| 1 | 10 | 4 | 2.5 |
| 2 | 10 | 5 | 2 |
| 3 | 10 | 5 | 2 |
| 4 | 10 | 6 | about 1.67 |
| 5 | 15 | 7 | about 2.14 |
| 6 | 15 | 5 | 3 |
| 7 | 15 | 13 | about 1.15 |
| 8 | 15 | 8 | 1.875 |
| **Total** | **100** | **53** | |

Your total is rounded to one decimal place. Run `pytest -v` to see exactly which tests pass, so you know your score before you submit.

## Rules that set a problem to zero

| Rule | Effect |
|---|---|
| The function calls `input()` or `print()` | That problem scores **0**, even if its tests pass. |
| The function returns answers matched to the test inputs (for example, `if text == "hi": return "44 444"`) instead of computing them | That problem scores **0**. |
| `main.py` has a syntax error, or crashes when it is imported | **Every** test fails, so **every** problem scores 0. Run `pytest` one last time before you push. |
| The tests in `tests/` were changed | No effect on your score: your code is always graded with the original tests. |

## Earn-back for Part 1

Problems 1–4 are scored twice: once from your Part 1 submission (your last push before class ends) and once from your final submission (your last push before 5:00 PM on Wednesday, October 14). Each problem is scored on its own:

> problem score = in-class points + ½ × (final points − in-class points)

Example: Problem 3 is worth 10. If your Part 1 submission passes none of its tests and your final file passes all of them, Problem 3 scores 0 + ½ × 10 = **5**. A final file that does worse on a problem never lowers that problem's score, and no problem scores more than its value.

Problems 5–8 are scored only from your final submission.

---

## Tips

- **Read the examples.** Every problem in the PRD has Pure Function Examples. The tests use the same calls, plus a few more cases.
- **Exact output matters.** `"Sign: Positive"` and `"Sign: positive"` are different strings. Watch spaces, capital letters, punctuation, and `\n`.
- **Run one problem at a time** with `pytest -k <name>`, and use `pytest -v` to see each test's name.
- **Check edge cases.** Empty strings, zero, and negative numbers show up in the tests.
- **Returning too early:** a `return` inside a loop stops at the first item.
- **Stuck?** Move on to the next problem and come back. Every problem is worth the same within a part.

---

## Setting up an environment

You should already have a `cis-1703` environment. You only need this section if you don't. These commands create it in your home folder, outside your repository, so it can't be committed by accident. Run them from the `python/midterm` folder, so `requirements.txt` is found.

On macOS or Linux:

```sh
python3 -m venv ~/cis-1703
source ~/cis-1703/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
py -m venv $HOME\cis-1703
& "$HOME\cis-1703\Scripts\Activate.ps1"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows Command Prompt:

```bat
py -m venv %USERPROFILE%\cis-1703
%USERPROFILE%\cis-1703\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If you use Conda instead:

```sh
conda env create -f environment.yml
conda activate cis-1703
```

Activate the environment each time you open a new terminal. Run `deactivate` when you are finished.
