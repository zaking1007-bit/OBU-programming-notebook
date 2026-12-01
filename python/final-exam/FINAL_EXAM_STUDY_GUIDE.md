# CIS 1703 Introduction to Programming: Final Exam Study Guide

## Contents

1. [The exam](#1-the-exam)
2. [How to study](#2-how-to-study)
3. [Part 1 topics](#3-part-1-topics)
   - [3.1 Arithmetic](#31-arithmetic)
   - [3.2 Strings](#32-strings)
   - [3.3 Collections](#33-collections)
   - [3.4 File input and output](#34-file-input-and-output)
   - [3.5 The `join()` method](#35-the-join-method)
   - [3.6 List comprehensions](#36-list-comprehensions)
   - [3.7 Ideas that run through everything](#37-ideas-that-run-through-everything)
4. [Part 2: explaining your project code](#4-part-2-explaining-your-project-code)
   - [4.1 What a good explanation includes](#41-what-a-good-explanation-includes)
   - [4.2 Worked example](#42-worked-example)
   - [4.3 Getting ready with your own code](#43-getting-ready-with-your-own-code)
   - [4.4 Answering a "what if" question](#44-answering-a-what-if-question)
5. [Practice for Part 1](#5-practice-for-part-1)
6. [Practice for Part 2](#6-practice-for-part-2)
7. [Answers](#7-answers)
8. [Revision history](#8-revision-history)

---

## 1. The exam

- **Format:** pencil and paper, **2 hours**. No computer.
- **Notes:** you may bring **one sheet of notes, front and back**.
- **No code writing.** You read code, trace it, and explain it in words. You may have to write down what code returns, prints, or puts in a file, but you won't write Python.

| Part | Points | What you do | What it covers |
|---|---|---|---|
| **1. Concepts** | **60** | Answer conceptual questions, show that you can use an idea (work out a result, trace a loop, show what a file contains), and explain short pieces of code | `arithmetic/`, `strings/`, `collections/`, `file-io/`, `join/`, `list-comprehension/` |
| **2. Reading and explaining code** | **40** | Two problems on code from **your own projects**, one easier and one harder. For each, explain the code and answer a "what if" question | **Either** of your two projects |

Don't let Part 1 use up the clock. Part 2 is worth 40 points, so leave yourself **at least 50 minutes** for it. Read through the whole exam first, then decide how to split your time.

### How Part 1 is divided

| Topic | Questions | Points |
|---|---|---|
| [3.1 Arithmetic](#31-arithmetic) | 3 | 13 |
| [3.2 Strings](#32-strings) | 3 | 10 |
| [3.3 Collections](#33-collections) | 2 | 7 |
| [3.4 File input and output](#34-file-input-and-output) | 3 | 9 |
| [3.5 The `join()` method](#35-the-join-method) | 2 | 6 |
| [3.6 List comprehensions](#36-list-comprehensions) | 1, with several parts | 6 |
| Putting ideas together: explain a function, find a bug | 2 | 9 |
| **Total** | **16** | **60** |

The last two questions mix topics, so collections, files and `join()` also show up there.

### How Part 2 works

Part 2 has **two problems**. Each one shows you a function from one of your own projects. Your own **list of eight functions** to study is in [`PART2_FUNCTIONS.md`](PART2_FUNCTIONS.md), next to this guide: four easier ones for Problem 1 and four harder ones for Problem 2.

| Problem | Points | The code | What you do |
|---|---|---|---|
| **1. Easier** | **15** | A shorter function | Explain it, and answer a "what if" question |
| **2. Harder** | **25** | A longer function, or one that uses several ideas at once | Explain it, and answer a "what if" question |

A **"what if" question** asks how the code would have to change to do something slightly different, such as use a different limit, handle a tie another way, or count instead of add. You answer in words: say which line changes, how it changes, and what the code would then give. You don't write Python. See [section 4](#4-part-2-explaining-your-project-code) for how to get ready.

### The kinds of questions in Part 1

Some Part 1 questions come straight from this guide. Most use the same ideas with different values or code.

| Kind | Example | What a good answer does |
|---|---|---|
| **Concept** | "What is the difference between `/` and `//`?" | Says what each one does, gives an example, and says *why* it matters |
| **Demonstration** | "What does `-9 // 4` give?" or "Fill in this trace table" | Shows the steps, not only the final result |
| **Code explanation** | "Explain what this function does, and why the first `if` is there" | Says the purpose, then how it works, then the reason for the line asked about |

If you're stuck, write what you know. A correct partial explanation is better than a blank.

### How results are written

- Strings are written **with quotes**, so spaces are visible: `'Ana'` and `' Ana'` are different. Single and double quotes mean the same thing.
- `\n` inside a string is one newline character.
- `2` and `2.0` are different answers when a question asks for a type: one is an `int`, the other is a `float`.
- If code stops with an error, name the error: `ValueError`, `IndexError`, `KeyError`, `TypeError`, `ZeroDivisionError`, `FileNotFoundError`, and so on.

---

## 2. How to study

1. **Work on paper.** On the exam you can't run anything. Predict the result first, *then* check it in Python. If you were wrong, find out why before moving on.
2. **Reread your own lab code** for the Arithmetic, Strings, Collections and File I/O labs. For each function, say out loud what goes in, what comes out, and why each line is there.
3. **Redo the "Experiment" and "Check yourself" questions** in the File I/O, `join()` and list comprehensions tutorials, and the numbered questions at the end of each one.
4. **Go back over the oral exam question pool.** Its arithmetic and strings questions (explain it, trace it, find the bug) are the same kinds of questions as Part 1.
5. **Explain the functions on your Part 2 list out loud** to a classmate, one at a time, using [section 4](#4-part-2-explaining-your-project-code). Ask each other "Why?" and "What if that line weren't there?"
6. **Do sections 5 and 6 on paper**, then check yourself with section 7.

### Your sheet of notes

Making the sheet is good studying, because deciding what fits makes you decide what matters. Good candidates:

- operator precedence, and what `//` and `%` do with negative numbers
- the string methods you mix up, with one tiny example of each
- a table of list, tuple, dictionary and set: brackets, ordered or not, can it change, what it's for
- the file modes, and what `csv.reader`, `csv.DictReader` and `json.load` give you
- filter (`if` at the end) versus choose (`if`/`else` at the front) in a comprehension
- which error goes with which mistake
- for every function on your **Part 2 list**: its name, what goes in, what comes out, and who calls it
- your own list of mistakes you made while practicing

---

## 3. Part 1 topics

Use these as checklists. You should be able to explain every line in your own words and give a small example.

### 3.1 Arithmetic

**You should be able to:**

- Say what `+`, `-`, `*`, `/`, `//`, `%` and `**` do, and the type of the result. `/` **always** gives a float (`8 / 4` is `2.0`).
- Apply **operator precedence**: parentheses, then `**`, then a leading minus sign, then `*` `/` `//` `%` from left to right, then `+` `-`. So `-2 ** 2` is `-4`.
- Use `//` and `%` together: `17 // 5` is `3` and `17 % 5` is `2`, because 17 = 3 × 5 + 2.
- Work out `//` and `%` with negative numbers. `//` rounds **down** (toward the smaller number), so `-7 // 2` is `-4`, and `-7 % 2` is `1`.
- Use `%` to test for even, odd and divisible.
- Tell `int` from `float`, and convert with `int()`, `float()` and `str()`.
- Explain why `input()` needs converting before arithmetic, and what `int("3.5")` and `float("abc")` do (`ValueError`).
- Tell apart `round(x, n)`, `math.floor(x)`, `math.ceil(x)` and `f"{x:.2f}"`. The last one makes a **string**; `round()` makes a **number**.
- Read fractional exponents: `x ** (1 / 2)` is a square root and `x ** (1 / 3)` a cube root. The parentheses matter.
- Explain **why a check for zero comes before the division**, and name the error you'd get otherwise.

**Common mistakes:**

- Thinking `-9 // 4` is `-2`. It rounds down, to `-3`.
- Thinking `a + b + c / 3` is an average. Only `c` is divided.
- Writing `8 ** 1 / 3` for a cube root. That's `(8 ** 1) / 3`.

**Review:** `arithmetic/`: the PRD, especially Features 1.2, 2.1, 3.1 and 3.2, and your `src/main.py`.

### 3.2 Strings

**You should be able to:**

- Index from both ends (`text[0]`, `text[-1]`), and say what happens with an index that is too big (`IndexError`).
- Slice with `text[start:end:step]`. The `end` position is **not** included, a slice that runs past the end is **not** an error, and `text[::-1]` reverses.
- Say what each of these **returns**: `.strip()`, `.lower()`, `.upper()`, `.capitalize()`, `.title()`, `.find()`, `.count()`, `.replace()`, `.split()`, `.startswith()`, `.endswith()`.
- Use `.isalpha()`, `.isdigit()`, `.isalnum()` and `.isspace()`, and explain why all four are `False` for `""` and why `"-5".isdigit()` is `False`.
- Tell apart `in` (`True`/`False`), `.find()` (a position, or `-1`) and `.count()` (how many, without overlaps).
- Explain that strings are **immutable**: a method returns a *new* string and leaves the old one alone, so you must store the result.
- Read f-strings, including `\n` and `:.2f`.
- Trace a loop that **builds a string** one character at a time, and explain how `result = ch + result` differs from `result = result + ch`.

**Common mistakes:**

- Writing `name.strip()` on a line by itself. The result is thrown away.
- Including the character at the `end` position of a slice.
- Counting overlaps: `"banana".count("ana")` is `1`.
- Putting `return` inside a loop, so that only the first character is looked at.

**Review:** `strings/`: the PRD, Features 1.1 to 2.2 and 3.2, and your `src/main.py`.

### 3.3 Collections

| | List `[1, 2]` | Tuple `(1, 2)` | Dictionary `{"a": 1}` | Set `{1, 2}` |
|---|---|---|---|---|
| **Order** | keeps order | keeps order | keeps the order keys were added | no order |
| **Can it change?** | yes | **no** | yes | yes |
| **Duplicates?** | yes | yes | keys no, values yes | **no** |
| **Get an item** | `x[0]` | `x[0]` | `x["a"]` | can't index it |
| **Empty one** | `[]` | `()` | `{}` | `set()` |
| **Good for** | a sequence that grows or changes | a small fixed record | looking something up by name; counting | "have I seen this?"; keeping each item only once |

**You should be able to:**

- Choose the right collection for a job and say why.
- Use `len()`, `sum()`, `min()`, `max()` and `sorted()` on a list, and explain why an **empty list** needs its own check (`sum([]) / len([])` is a `ZeroDivisionError`).
- Explain the difference between **changing a list** and **returning a new list**, and why `.copy()` (or `[:]`) matters.
- Explain why `b = a` does *not* copy a list.
- Loop over a dictionary with `.items()`. Explain that `in` on a dictionary looks at the **keys**.
- Read **nested** collections: `gradebook["Ana"][0]`, `matrix[1][2]`.

**Common mistakes:**

- `items = items.append(x)`. `.append()` changes the list and returns `None`.
- `<=` where the rule says *less than* (an item exactly at the restock threshold isn't restocked).
- Thinking `{}` is an empty set. It's an empty dictionary.

**Review:** `collections/`: the PRD, Features 1.1, 2.1, 4.1 and 4.2, and your `src/main.py`.

### 3.4 File input and output

| Mode | Meaning | If the file exists | If it doesn't |
|---|---|---|---|
| `"r"` | read | reads from the start | `FileNotFoundError` |
| `"w"` | write | **erases it**, then writes | creates it |
| `"a"` | append | keeps it and adds at the end | creates it |

**You should be able to:**

- Explain why programs use files, and what a **relative path** such as `data/scores.csv` is relative to.
- Explain every piece of `with open(path, "r", encoding="utf-8") as f:`, and what `with` does when the block ends.
- Tell apart `f.read()` (one string), `for line in f:` (one line at a time, each usually ending in `\n`) and `.splitlines()` (a list of lines without the `\n`).
- Explain why `f.write()` needs its own `"\n"`, and show exactly what a file contains after some `"w"` and `"a"` writes.
- Explain `try` / `except FileNotFoundError`, and why a bare `except:` is worse.
- **CSV:** explain rows, columns and headers; say what `csv.reader` gives (lists, header included) and what `csv.DictReader` gives (dictionaries, header used up); say what `csv.writer` and `csv.DictWriter` take.
- Explain why every value read from a CSV file is a **string**, and why CSV files are opened with `newline=""`.
- Explain what bad data does: a value that isn't a number (`ValueError`), an empty value, a row that is too short (`DictReader` gives `None`). Tell the policies apart: **stop and report the line**, or **skip the row and count it**.
- **JSON:** explain `json.dump` and `json.load`, and show how Python values change: `True` becomes `true`, `None` becomes `null`, a **tuple comes back as a list**, and a **set can't be saved** (`TypeError`).
- Choose CSV or JSON for a job and say why.
- Explain why a program should read its input **before** opening its output, and why the two files must be different.

**Common mistakes:**

- Adding CSV values without converting: `"4.25" + "4.75"` is `"4.254.75"`.
- Using `"w"` to add a line to a file. Everything already there is lost.
- Forgetting that a blank line in a file is `"\n"`, not `""`.

**Review:** `file-io/`: the slides, the tutorial (*The Campus Coffee Cart*), the lab PRD, and your code for both.

### 3.5 The `join()` method

**You should be able to:**

- Say which part is the **separator** and which part is the list in `", ".join(items)`.
- Explain the **trailing separator problem** with a `+=` loop, and why `join()` doesn't have it.
- Work out `join()` with any separator: `", "`, `"\n"`, or `""`.
- Join the letters of a string: `"-".join("cat")` is `"c-a-t"`.
- Explain what happens with one item and with no items.
- Explain the `TypeError` when the items are numbers, and the fix (convert each with `str()`).
- Use `split()` and `join()` together: clean up spaces, or reverse the order of the words.
- Explain how `split()` and `split(" ")` differ.

**Common mistakes:**

- `words.join(" ")`. That's backwards: `AttributeError`.
- Thinking `"\n".join(items)` puts a newline after the last item.
- Reversing the letters of a sentence instead of the words.

**Review:** `join/`: the slides and the tutorial.

### 3.6 List comprehensions

**You should be able to:**

- Name the **expression**, the **loop** and the **filter** in `[x * 2 for x in nums if x > 0]`.
- Work out the result of a comprehension, and recognize the loop that does the same thing.
- Explain in words what a comprehension builds, reading **from the `for` outward**.
- Tell **filter** from **choose**:

  | Where | Form | Meaning | Length of the result |
  |---|---|---|---|
  | End | `[x for x in items if test]` | keep or drop each item | can be shorter |
  | Front | `[a if test else b for x in items]` | pick `a` or `b` for each item | always the same |

**Common mistakes:**

- Putting an `else` on an `if` at the end. That's a `SyntaxError`.

**Review:** `list-comprehension/`: the slides and the tutorial.

### 3.7 Ideas that run through everything

- **Pure functions.** Our labs keep the logic (takes parameters, **returns** a value) separate from the menus (`input()` and `print()`). Be able to say why: a function that returns its answer can be tested, and can be used again somewhere else.
- **`return` versus `print`.** `print` shows something on the screen; `return` hands a value back to whoever called the function. A function that never reaches a `return` gives back `None`.
- **Check first, then compute.** Empty string, empty list, zero, missing file, bad number.
- **Loop patterns.** Counting, adding up a total, building a string or list, and keeping the **best so far**. With `>` the *first* of two tied items is kept; with `>=` the *last* one is.
- **`try` / `except`** catches the error you expect, so that the program can respond instead of crashing.

---

## 4. Part 2: explaining your project code

In Part 2 you read code from your own projects and explain it. There are **two problems**: an easier one and a harder one. Each asks you to **explain the code** and to answer a **"what if" question** about a small change to it.

**Your own list of eight functions** from your two projects is in [`PART2_FUNCTIONS.md`](PART2_FUNCTIONS.md): four easier ones for Problem 1 and four harder ones for Problem 2. Each problem uses one function from your list, as you wrote it in your own `logic.py`, so study those eight first. Be ready, too, to say how `main.py` or your other functions use them.

You have already practiced this: the code-reading worksheet, the reflection and the oral exam all asked for explanations. Start with the project you remember least.

### 4.1 What a good explanation includes

| Step | Question it answers | Example |
|---|---|---|
| **Purpose** | What is this code for, in one sentence? | "It adds up how many miles each hiker has walked." |
| **In and out** | What goes in, what comes out, and what types are they? | "It takes a list of dictionaries, one per hike, and returns a dictionary from each hiker's name to a float." |
| **How** | What does it do, step by step? | "It loops over the hikes. For each one it looks up the hiker's total so far, or 0 if there isn't one, and adds the miles." |
| **Why** | Why is it written this way? What would break if a line were gone? | "Without the 0, the first hike for each person would be a `KeyError`." |
| **Example** | Can you trace a small case? | "For two hikes by Ana, 3.5 and 5 miles, the total goes 3.5, then 8.5." |
| **Fit** | Who calls it, and what happens to the result? | "The report function calls it and passes the result to `club_summary`." |

**Explain the meaning, don't read the symbols.** Compare these explanations of `totals[name] = totals.get(name, 0) + hike["miles"]`:

- **Weak:** "It sets totals of name equal to totals dot get name comma zero plus hike miles."
- **Better:** "It adds this hike's miles to the hiker's total."
- **Strong:** "It adds this hike's miles to the hiker's running total. `.get(name, 0)` gives the total so far, or 0 the first time we see this hiker, so the first hike doesn't cause a `KeyError`."

### 4.2 Worked example

This example isn't from any of the projects, but it's organized like them. A hiking club keeps its hikes in a CSV file:

```text
hiker,trail,miles
ana,Lake Loop,3.5
Ben,Bluff Trail,5
 ANA ,Bluff Trail,5
Cara,Lake Loop,
Ben,River Walk,2.5
```

```python
import csv

def load_hikes(filename):
    hikes = []
    with open(filename, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            miles = row["miles"]
            if miles is None or miles.strip() == "":
                continue
            hikes.append({"hiker": row["hiker"].strip().title(),
                          "trail": row["trail"].strip(),
                          "miles": float(miles)})
    return hikes
```

**Question.** Explain what `load_hikes` does. Why are `.strip().title()` and `float()` needed? What does the `if` protect against?

**A strong answer:**

> *Purpose.* `load_hikes` reads the club's CSV file and returns the hikes as a list of dictionaries, one for each hike that has a distance.
>
> *How.* It starts with an empty list and opens the file in a `with` block, so the file gets closed even if something goes wrong. `csv.DictReader` uses the header line for the column names and gives each later row as a dictionary, so `row["miles"]` is that row's distance. For each row with a distance, it builds a new dictionary with the cleaned-up name, the trail and the distance, and appends it to the list.
>
> *Why.* `.strip().title()` makes `"ana"` and `" ANA "` both `"Ana"`. Otherwise the same person would later be counted as two hikers. `float()` is needed because everything in a CSV file comes back as a string, and adding strings would stick them together instead of adding the numbers.
>
> *The `if`.* Cara's row has no distance, so `miles` is `""`, and `float("")` would stop the program with a `ValueError`. A row that's too short gives `None`, and `None.strip()` would be an error too, so `None` is checked first. `continue` skips the rest of the loop for that row and goes on to the next one.
>
> *Example.* For this file the result has four hikes: Ana 3.5, Ben 5.0, Ana 5.0 and Ben 2.5. Cara's row is skipped.

### 4.3 Getting ready with your own code

**For every function on your list,** answer these on paper, without looking at anything but the code:

1. What is it for, in one sentence?
2. What goes in and what comes out? Give the type of each and a small example.
3. Which function calls it, and which of your functions does it call?
4. Trace it by hand with a small input. Write down each variable each time it changes.
5. Pick its hardest line. What does it do, and what would go wrong without it?
6. What are the special cases (empty, zero, missing, tied, repeated), and which lines handle them?
7. What does it return if it finds nothing?
8. Why did you use this kind of collection (list, tuple, dictionary, set)?
9. How did the tests check it? Did one of them catch a mistake you made, and what was it?
10. Make up a small change (a different limit, ties handled the other way, counting instead of adding, one more condition). Which line would change, how, and what would the function give then?

**For each project as a whole:**

- Draw how the functions fit together: which one runs first, and what each one hands to the next.
- Describe your main data: for example, "a list of dictionaries with these keys," with one made-up entry.
- Explain the idea behind the project in a few sentences, as if to someone who has never seen it. This includes the rules, formula or method it uses, and why that method works.
- Reread your `WORKSHEET.md` and `REFLECTION.md` answers.

**If either project uses any of these,** be ready to say what it does and why you need it:

| In your code | Be ready to explain |
|---|---|
| A dictionary or list of dictionaries | what the keys mean, and how to get one value out |
| A list inside another collection | how to reach one item, and whether changing a copy also changes the original |
| A nested loop | what the outer loop and the inner loop each stand for, and how many times the inner part runs for a small example |
| A `while` loop | what makes it stop, and why it always will |
| `break`, `continue` or an early `return` | where control goes next |
| A helper function | why it's separate, and who calls it |
| `try` / `except` | which line can fail, which error it raises, and what happens then |
| `random` | what's random, and how the tests can still check it |
| `sorted()` or `.sort()` with `key=` | what the key is for one item, the order that comes out, and what happens with ties |
| `%` or `//` | why, with a worked example |
| A formula (`math`, `**`, `round()`) | what each variable stands for, and why it's rounded where it is |
| A file (`csv`, `json`, text) | what the file looks like, what you get after reading it, and what happens if it's missing |
| A comprehension or `join()` | what it builds, in words |
| A constant in CAPITALS | what it controls, and why it has a name |

**If you can't explain a line in either project, that's the line to study first.**

### 4.4 Answering a "what if" question

A "what if" question checks that you understand the code well enough to change it. You answer in words, not in Python. A strong answer does three things:

1. **Where:** names the line (or lines) that would change. Quoting a few words of the line is fine.
2. **How:** says exactly what changes on that line, for example "`>` becomes `>=`" or "add 1 instead of the hike's miles."
3. **What then:** says what the code would give now, for a small example, and whether anything else would have to change too.

**Example.** *What if `miles_by_hiker` from [section 6](#6-practice-for-part-2) should count each hiker's hikes instead of adding up their miles?*

> *Where:* the line `totals[name] = totals.get(name, 0) + hike["miles"]`. *How:* add `1` instead of `hike["miles"]`; nothing else changes, because `.get(name, 0)` still starts each new hiker at 0. *What then:* for the four hikes in section 6 it would give `{'Ana': 2, 'Ben': 2}` instead of the miles.

Weak answers say only "change the loop" or "make it count," without the line, the change or the result.

**Kinds of "what if" to practice on your own code:**

| What if... | Usually changes |
|---|---|
| the limit or rule were different (more than instead of at least, 10 instead of 5) | a comparison or a constant |
| ties were handled the other way | `>` versus `>=`, or the sort key |
| it counted instead of adding, or kept the largest instead of the smallest | what is added, or which way a comparison goes |
| bad or missing data were skipped instead of stopping the program (or the other way round) | a `try` / `except`, a `continue` or an early `return` |
| the result should be sorted, or shown differently | a `sorted()` call, an f-string or a `join()` separator |
| it needed one more condition | an `if`, or the filter in a comprehension |

---

## 5. Practice for Part 1

Work these on paper before you look at section 7. Where a question asks how to fix something, describe the fix in words.

### Arithmetic

**A1.** In your own words, what's the difference between `/`, `//` and `%`? Give the result and the type of `23 / 5`, `23 // 5` and `23 % 5`.

**A2.** Work out each result. Show your steps where there's more than one operator.

| | Expression | | Expression |
|---|---|---|---|
| (a) | `8 / 4` | (e) | `20 - 3 * 2 ** 3` |
| (b) | `7 // 2.0` | (f) | `(20 - 3) * 2 ** 2` |
| (c) | `-9 // 4` | (g) | `10 % 4 * 3` |
| (d) | `-9 % 4` | (h) | `-3 ** 2` |

**A3.** Work out each result, and say whether it's an `int`, a `float` or a `str`.

(a) `round(6.789, 1)` (b) `round(6.789)` (c) `math.floor(-2.3)` (d) `math.ceil(-2.3)` (e) `f"{5:.2f}"` (f) `int("12") + float("0.5")`

**A4.** A student wants the cube root of 8 and writes `8 ** 1 / 3`. What does it give, and why? Describe the fix.

**A5.** Explain this code.

```python
def split_minutes(total):
    if total < 0:
        return "Error: Minutes cannot be negative."
    hours = total // 60
    minutes = total % 60
    return f"{hours}h {minutes}m"
```

(a) What is the function for? (b) What does `split_minutes(135)` return? (c) What would `split_minutes(-30)` return if the `if` were missing? Is that a sensible answer?

### Strings

**S1.** For `s = "Final Exam"`, work out: (a) `s[0]` (b) `s[-1]` (c) `len(s)` (d) `s[6:]` (e) `s[:5]` (f) `s[::2]` (g) `s[::-1]` (h) `s[6:20]` (i) `s[20]`

**S2.** For `w = "mississippi"`, work out: (a) `w.count("ss")` (b) `w.count("issi")` (c) `w.find("ss")` (d) `w.find("z")` (e) `"sip" in w` (f) `w.replace("ss", "SS")`. What is `w` after (f), and why?

**S3.** What does this print, and why? In words, how would you fix it so that it prints `'Ada'`?

```python
name = "  ada  "
name.strip()
name.title()
print(repr(name))
```

**S4.** Fill in the table with `True` or `False`.

| | `.isalpha()` | `.isdigit()` | `.isalnum()` | `.isspace()` |
|---|---|---|---|---|
| `"abc"` | | | | |
| `"42"` | | | | |
| `"a1"` | | | | |
| `" "` | | | | |
| `""` | | | | |
| `"-5"` | | | | |

**S5.** A validator says that text looks like an email address if it contains `"@"`, contains `"."`, and doesn't start or end with either one. Give a string that passes but isn't a real email address, and explain why it passes.

**S6.** What's the difference between these two loops? What is `result` at the end of each?

```python
result = ""                      # loop 1
for ch in "abc":
    result = result + ch

result = ""                      # loop 2
for ch in "abc":
    result = ch + result
```

### Collections

**C1.** Which collection (list, tuple, dictionary or set) would you use for each one, and why?
(a) every quiz score in the order taken, with more to come (b) one student's name, ID and GPA as a fixed record (c) how many times each word appears in a story (d) which different students came to at least one study session

**C2.** What does this print? Explain why `a` and `b` match but `c` doesn't.

```python
a = [1, 2]
b = a
c = a.copy()
b.append(3)
print(a, b, c)
```

**C3.** `add_item(["milk"], "eggs")` should return `["milk", "eggs"]`. What does this version return? Explain the bug.

```python
def add_item(items, item):
    new_items = items.copy()
    return new_items.append(item)
```

**C4.** For `gradebook = {"Ana": [89, 92, 78], "Ben": [100, 95]}`, work out: (a) `gradebook["Ana"][1]` (b) `len(gradebook)` (c) `len(gradebook["Ben"])` (d) `"Ben" in gradebook` (e) `95 in gradebook` (f) `gradebook["Cara"]`

### File input and output

**F1.** What happens with each of the modes `"r"`, `"w"` and `"a"` if the file already exists? If it doesn't?

**F2.** Show exactly what `log.txt` contains after block 1, after block 2, and after block 3.

```python
with open("log.txt", "w", encoding="utf-8") as f:    # block 1
    f.write("one")
    f.write("two\n")

with open("log.txt", "a", encoding="utf-8") as f:    # block 2
    f.write("three\n")

with open("log.txt", "w", encoding="utf-8") as f:    # block 3
    f.write("four\n")
```

**F3.** A file contains the text `"red\n\n blue \ngreen"`. (a) What are the four strings that `for line in f:` gives? (b) What list does this build? (c) Why does it check `line.strip() != ""` instead of `line != ""`?

```python
colors = []
for line in f:
    if line.strip() != "":
        colors.append(line.strip())
```

**F4.** Why do we (a) use `with`, (b) pass `encoding="utf-8"`, and (c) pass `newline=""` for CSV files?

**F5.** Why is `except FileNotFoundError:` better than `except:` by itself? Give an example of a mistake that a bare `except:` would hide.

**F6.** `stock.csv` contains:

```text
item,qty
pens,12
paper,5
```

(a) What list does `list(csv.reader(f))` give? (b) What does `csv.DictReader` give for the *first* data row? (c) With that row, what is `row["qty"] + row["qty"]`, and why?

**F7.** Use this function.

```python
def total_qty(path):
    total = 0
    skipped = 0
    try:
        with open(path, "r", newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["qty"] is None:
                    skipped += 1
                    continue
                try:
                    total += int(row["qty"])
                except ValueError:
                    skipped += 1
    except FileNotFoundError:
        return None
    return (total, skipped)
```

The file has the header `item,qty` and the rows `pens,12`, `paper,lots`, `tape` and `clips,30`. (a) What does the function return? Say what happens to each row. (b) What does it return if the file doesn't exist? (c) What does `continue` do? (d) This function skips bad rows. What's the other policy we used in the lab, and when might it be better?

**F8.** This dictionary is saved with `json.dump` and loaded again with `json.load`. (a) Write what the JSON file contains. (b) What's different in the loaded dictionary? (c) What would happen if one of the values were a set?

```python
{"spot": (3, 4), "done": False, "note": None, "scores": [1, 2.5]}
```

**F9.** Would you use CSV or JSON for each one? Why? (a) a table of 500 temperature readings that you'll also open in a spreadsheet (b) a saved game with the player's name, inventory list and settings

**F10.** A student's converter opens its output file first, and *then* tries to open its input file. What goes wrong if the input file is missing? What goes wrong if the user types the same name for both?

**F11.** For `lines = ["cat", "horse", "mouse", "ox"]`, what are `best_line` and `best_length` at the end? What would change if `>` were `>=`?

```python
best_line = ""
best_length = 0
for line in lines:
    if len(line) > best_length:
        best_line = line
        best_length = len(line)
```

### The `join()` method

**J1.** Work out each result: (a) `"-".join(["a", "b", "c"])` (b) `"".join(["sun", "flower"])` (c) `", ".join("hi")` (d) `" ".join(["Hello"])` (e) `", ".join([])` (f) `" + ".join(["1", "2", "3"])`

**J2.** How many `\n` characters are in `"\n".join(["eggs", "milk", "bread"])`? Where are they?

**J3.** What is `result` at the end of this loop? What is wrong with it, and why doesn't `" ".join(words)` have this problem?

```python
words = ["Python", "is", "fun"]
result = ""
for word in words:
    result += word + " "
```

**J4.** Each of these stops with an error. Say why, and describe the fix: (a) `["a", "b"].join(" ")` (b) `"-".join([1, 2])`

**J5.** For `text = " one  two "` (one space at each end, two in the middle), work out: (a) `text.split()` (b) `text.split(" ")` (c) `" ".join(text.split())` (d) `" ".join(text.split(" "))`

**J6.** Work out `"one two"[::-1]` and `" ".join("one two".split()[::-1])`. Explain the difference.

### List comprehensions

**L1.** In `[w.upper() for w in words if len(w) > 3]`, name the expression, the loop and the filter. Then say in one sentence what list it builds.

**L2.** Work out each result.

(a) `[n * n for n in range(1, 6) if n % 2 == 1]`
(b) `[w[0] for w in ["ant", "bee", "cat"]]`
(c) `["even" if n % 2 == 0 else "odd" for n in [4, 7, 10]]`
(d) `[n for n in [3, 8] if n > 10]`

**L3.** One of these is a `SyntaxError`. Which one, and why? What does the other one give?

```python
[n for n in [4, 12] if n > 10 else 0]
[n if n > 10 else 0 for n in [4, 12]]
```

**L4.** Which loop builds the same list as `[n * 2 for n in nums if n > 0]`? For each of the other two, say what it builds instead. Use `nums = [3, -1, 5]`.

```python
result = []                      # loop A
for n in nums:
    if n > 0:
        result.append(n)

result = []                      # loop B
for n in nums:
    if n > 0:
        result.append(n * 2)

result = []                      # loop C
for n in nums:
    result.append(n * 2)
    if n > 0:
        break
```

### Putting ideas together

**M1.** Explain what this function does. What does it return for `"Ana: 90, 85; Ben: 70; Cara: 100, 95"`?

```python
def names_only(text):
    names = [part.split(":")[0].strip() for part in text.split(";")]
    return ", ".join(sorted(names))
```

**M2.** This function should return the average of the scores, but it has a bug. What does `average([90, 80, 100])` return? Explain why, and describe the fix. What happens with `[]`?

```python
def average(scores):
    total = 0
    for score in scores:
        total += score
        return total / len(scores)
```

**M3.** What's the difference between these two functions? What does `x` hold in each case after `x = show(3)` and `x = give(3)`? Which one could a test check easily, and why?

```python
def show(n):
    print(n * 2)

def give(n):
    return n * 2
```

---

## 6. Practice for Part 2

These use the hiking club from [section 4.2](#42-worked-example). Explain them the way you'd explain your own code: purpose, in and out, how, why, and an example. Then do section 4.3 with both of your real projects, because **that's what the exam asks about**.

The hikes returned by `load_hikes` are:

```python
[{"hiker": "Ana", "trail": "Lake Loop", "miles": 3.5},
 {"hiker": "Ben", "trail": "Bluff Trail", "miles": 5.0},
 {"hiker": "Ana", "trail": "Bluff Trail", "miles": 5.0},
 {"hiker": "Ben", "trail": "River Walk", "miles": 2.5}]
```

**P1.** Explain `miles_by_hiker`. Trace it for the four hikes above, showing `totals` after each pass.

```python
def miles_by_hiker(hikes):
    totals = {}
    for hike in hikes:
        name = hike["hiker"]
        totals[name] = totals.get(name, 0) + hike["miles"]
    return totals
```

**P2.** Explain `goal_day`. What does it return for `goal_day([2, 3, 1.5, 4], 6)` and for `goal_day([2, 3], 20)`? Why is `return None` lined up with the `for`, and what would go wrong if it were indented to line up with the `if`?

```python
def goal_day(miles, goal):
    total = 0
    for day, distance in enumerate(miles, start=1):
        total += distance
        if total >= goal:
            return day
    return None
```

**P3.** Explain `club_summary`, including the comprehension, `:.1f` and `join()`. What does it return for `club_summary({"Ben": 7.5, "Ana": 8.5}, 8)`? For a goal of 5? Why is there an `if`?

```python
def club_summary(totals, goal):
    lines = [f"{name}: {totals[name]:.1f} miles"
             for name in sorted(totals) if totals[name] >= goal]
    if len(lines) == 0:
        return "Nobody has reached the goal yet."
    return "\n".join(lines)
```

**P4.** Explain `load_goals`. Which line can fail? What does the caller get if the file is missing, and why is that more useful than a crash?

```python
def load_goals(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
```

**P5.** Explain how the pieces fit together. List the functions in the order they're called, and say what each one hands to the next. Why is this better than one long function?

```python
def club_report(filename, goal):
    hikes = load_hikes(filename)
    totals = miles_by_hiker(hikes)
    return club_summary(totals, goal)
```

**P6.** *(If either of your projects sorts with `key=`.)* Explain what this does with `totals = {"Ben": 7.5, "Ana": 8.5, "Cy": 8.5}`. What is the key for each pair? Why the minus sign? What happens with the tie?

```python
def rank_key(pair):
    name, miles = pair
    return (-miles, name)

ranking = sorted(totals.items(), key=rank_key)
```

**P7.** Here's a student's explanation of `goal_day`. What's missing or unclear? Improve it.

> "It makes total 0 and then loops and adds distance to total and if total is greater than or equal to goal it returns day. Otherwise it returns None."

**P8.** *"What if" questions.* For each one, say which line changes, how, and what the code gives then.
(a) `club_summary` should list only hikers with **more than** the goal, not at least the goal. What does `club_summary({"Ben": 7.5, "Ana": 8.5}, 8.5)` give before and after the change?
(b) `goal_day` should return the **total distance** on the day the goal is reached, instead of the day number. What would `goal_day([2, 3, 1.5, 4], 6)` give?
(c) `load_hikes` should keep a row with no distance as a hike of **0 miles**, instead of skipping it. What would Cara's hike look like, and how many hikes would there be?

---

## 7. Answers

### Arithmetic

**A1.** `/` divides and always gives a float, `//` divides and rounds down to a whole number, and `%` gives what's left over. `23 / 5` is `4.6` (float), `23 // 5` is `4` (int), `23 % 5` is `3` (int). They fit together: 23 = 4 × 5 + 3.

**A2.**
(a) `2.0`: `/` always gives a float.
(b) `3.0`: rounds down, but a float is involved, so the result is a float.
(c) `-3`: −9 / 4 is −2.25, and rounding **down** gives −3.
(d) `3`: because −9 = (−3) × 4 + 3.

**A3.** (a) `6.8`, float (b) `7`, int (c) `-3`, int (d) `-2`, int (e) `'5.00'`, str (f) `12.5`, float

**A4.** `2.6666666666666665` (about 2.67). `**` comes before `/`, so Python computes `(8 ** 1) / 3`, which is 8 / 3. Put parentheses around `1 / 3`, so the fraction is worked out first and used as the exponent. The result is then `2.0`.

**A5.** (a) It turns a number of minutes into hours and minutes, written as text, and returns an error message for a negative number. (b) `'2h 15m'`: 135 // 60 is 2, and 135 % 60 is 15. (c) `'-1h 30m'`, because `-30 // 60` rounds down to −1 and `-30 % 60` is 30. It isn't sensible: nobody would read "−1 hours and 30 minutes" as "30 minutes ago."

### Strings

**S1.** (a) `'F'` (b) `'m'` (c) `10`, because the space counts (d) `'Exam'` (e) `'Final'` (f) `'FnlEa'` (g) `'maxE laniF'` (h) `'Exam'`: a slice may run past the end (i) `IndexError`: a single index may not

**S2.** (a) `2` (b) `1`: the two `issi`s overlap, and `.count()` doesn't count overlaps (c) `2` (d) `-1` (e) `True` (f) `'miSSiSSippi'`. `w` is still `'mississippi'`, because strings are immutable. `.replace()` returned a new string, and nothing stored it.

**S3.** It prints `'  ada  '`. `.strip()` and `.title()` each return a *new* string, and both were thrown away. Fix: store the result back in `name` each time, or do both in one line and store that.

**S4.**

| | `.isalpha()` | `.isdigit()` | `.isalnum()` | `.isspace()` |
|---|---|---|---|---|
| `"abc"` | True | False | True | False |
| `"42"` | False | True | True | False |
| `"a1"` | False | False | True | False |
| `" "` | False | False | False | True |
| `""` | False | False | False | False |
| `"-5"` | False | False | False | False |

**S5.** One example is `"a.b@c"`: it has an `@` and a `.`, and it starts and ends with letters, but there's no dot *after* the `@`. The check only asks whether the characters are there, not whether they're in the right places. (`"x@@y.z"` and `"hi. me @ you"` pass too.)

**S6.** Loop 1 adds each character at the **end**: `'abc'`. Loop 2 adds each one at the **front**, so the text comes out reversed: `'cba'`.

### Collections

**C1.** (a) List: ordered, and it can grow. (b) Tuple: a small record with a fixed shape that shouldn't change. (c) Dictionary: each word is a key and its count is the value. (d) Set: each student appears once, however many sessions they came to.

**C2.** `[1, 2, 3] [1, 2, 3] [1, 2]`. `b = a` gives the *same* list a second name, so appending through `b` shows up in `a`. `c` is a separate copy made before the append.

**C3.** It returns `None`. `.append()` changes `new_items` and returns `None`, and the function returns *that*. Fix: append on one line, then return `new_items` on the next.

**C4.** (a) `92` (b) `2`: two keys (c) `2`: two scores (d) `True` (e) `False`: `in` looks at the keys, and 95 is inside a value (f) `KeyError`

### File input and output

**F1.** See the table in [section 3.4](#34-file-input-and-output). `"w"` is the dangerous one: it erases an existing file.

**F2.** After block 1:

```text
onetwo
```

After block 2:

```text
onetwo
three
```

After block 3:

```text
four
```

`f.write()` doesn't add a newline, so `one` and `two` run together. Append keeps what's there. `"w"` erases it.

**F3.** (a) `'red\n'`, `'\n'`, `' blue \n'` and `'green'`. The last line has no `\n`. (b) `['red', 'blue', 'green']` (c) A blank line is `'\n'`, which isn't `''`. After `.strip()` it is.

**F4.** (a) `with` closes the file when the block ends, even if there's an error, so you can't forget to close it. Closing normally finishes any writes made before that point. It can't add anything the program never got to: if an error stops the block halfway, the file may be incomplete. (b) So the program reads and writes characters the same way on every computer. (c) The `csv` module handles line endings itself. Without `newline=""`, writing on Windows can put a blank line between rows, and reading can change line breaks inside quoted values.

**F5.** It catches only the problem you expect. A bare `except:` also catches your own bugs. For example, a misspelled variable name (`NameError`) would look exactly like a missing file, and you'd never see the real error.

**F6.** (a) `[['item', 'qty'], ['pens', '12'], ['paper', '5']]` (b) `{'item': 'pens', 'qty': '12'}` (c) `'1212'`: CSV values are strings, and `+` sticks strings together. Convert with `int()` first.

**F7.** (a) `(42, 2)`. `pens` adds 12. `paper` is skipped, because `int("lots")` is a `ValueError`. `tape` is skipped, because its row is too short and `DictReader` gives `None`. `clips` adds 30. (b) `None` (c) It skips the rest of the loop body and goes on to the next row. (d) Stop and return an error that names the line. That's better when a wrong total would be worse than no total, or when the user can fix the file.

**F8.** (a)

```text
{"spot": [3, 4], "done": false, "note": null, "scores": [1, 2.5]}
```

(With `indent=2` it would be spread over several lines.) (b) `spot` is now the list `[3, 4]` instead of a tuple. Everything else is the same: `false` becomes `False` and `null` becomes `None` again. (c) `TypeError`: JSON has no sets.

**F9.** (a) CSV: it's a flat table, every row has the same columns, and spreadsheets open it. (b) JSON: it's nested (a list and settings inside a dictionary), and numbers and `True`/`False` keep their types.

**F10.** If the input is missing, there's now an empty output file that looks like a result. (If an output file with that name already existed, it has been erased.) If the names are the same, opening the output with `"w"` erases the input before it can be read.

**F11.** `best_line` is `'horse'` and `best_length` is `5`. Mouse is also 5 long, but 5 > 5 is `False`, so the first one is kept. With `>=`, mouse would replace it, and `best_line` would be `'mouse'`.

### The `join()` method

**J1.** (a) `'a-b-c'` (b) `'sunflower'` (c) `'h, i'` (d) `'Hello'` (e) `''` (f) `'1 + 2 + 3'`

**J2.** Two: one after `eggs` and one after `milk`. There's none after `bread`, because the separator goes only *between* items.

**J3.** `'Python is fun '`, with an extra space at the end. The loop adds a space after *every* word, including the last one. `join()` puts the separator only between items.

**J4.** (a) `AttributeError`: lists have no `join`. The separator goes before the dot and the list goes in the parentheses. (b) `TypeError`: `join()` takes only strings. Convert each number with `str()` first.

**J5.** (a) `['one', 'two']` (b) `['', 'one', '', 'two', '']` (c) `'one two'` (d) `' one  two '`: the empty strings bring the extra spaces back.

**J6.** `'owt eno'` and `'two one'`. The first slice reverses the **characters** of the string. The second reverses the **list of words** that `split()` made, and the words themselves don't change.

### List comprehensions

**L1.** Expression: `w.upper()`. Loop: `for w in words`. Filter: `if len(w) > 3`. It builds a list of the words longer than 3 letters, in uppercase.

**L2.**
(a) `[1, 9, 25]`
(b) `['a', 'b', 'c']`
(c) `['even', 'odd', 'even']`
(d) `[]`

**L3.** The first. An `if` at the end is a filter, which keeps or drops items, so it can't have an `else`. The second gives `[0, 12]`.

**L4.** Loop B, which builds `[6, 10]`. Loop A filters but doesn't double: `[3, 5]`. Loop C doubles without filtering, and stops after the first positive number: `[6]`.

### Putting ideas together

**M1.** It splits the text at each `;`, keeps what comes before the `:` in each part, removes the spaces around it, sorts the names, and joins them with a comma and a space. It returns `'Ana, Ben, Cara'`.

**M2.** `30.0`. The `return` is inside the loop, so the function stops after the first score: 90 / 3. Move the `return` out of the loop, lined up with the `for`. With `[]`, the loop never runs, so this version returns `None`. Once the `return` is fixed, `[]` would be a `ZeroDivisionError`, so the function also needs a check for an empty list.

**M3.** `show` prints the answer and returns nothing, so `x` is `None` (and 6 appears on the screen). `give` returns the answer, so `x` is `6`. A test can check `give` easily, because it compares the returned value with the expected one.

### Part 2 practice

**P1.** *Purpose:* it adds up the miles for each hiker. *In and out:* a list of hike dictionaries goes in, and a dictionary from name to total miles comes out. *How:* it loops over the hikes, gets the hiker's total so far (0 if there isn't one yet), adds this hike's miles, and stores the new total. *Why:* `.get(name, 0)` avoids a `KeyError` the first time a name appears. *Trace:* `{'Ana': 3.5}`; `{'Ana': 3.5, 'Ben': 5.0}`; `{'Ana': 8.5, 'Ben': 5.0}`; `{'Ana': 8.5, 'Ben': 7.5}`.

**P2.** *Purpose:* it finds the first day on which the total distance reaches the goal. *In and out:* a list of daily distances and a goal go in; a day number, or `None`, comes out. *How:* `enumerate(..., start=1)` numbers the days from 1. `total` adds up the distances, and as soon as it reaches the goal, the function returns that day and the loop ends early. *Examples:* the first call gives totals of 2, 5 and 6.5, so it returns `3`. The second never gets past 5, so it returns `None`. *Why `None` is after the loop:* only when every day has been checked do we know that the goal was never reached. Indented to line up with the `if`, it would return `None` after day 1 unless day 1 alone reached the goal.

**P3.** *Purpose:* it makes a text report of the hikers who reached the goal. *In and out:* a dictionary of totals and a goal go in, and a string comes out. *How:* the comprehension goes through the names in alphabetical order (`sorted(totals)` sorts the keys), keeps those whose total is at least the goal, and builds one line of text for each. `:.1f` shows one decimal place. `"\n".join(lines)` puts each on its own line with no newline after the last. *Examples:* for a goal of 8, `'Ana: 8.5 miles'`. For a goal of 5, `'Ana: 8.5 miles\nBen: 7.5 miles'`: Ana comes first even though Ben was first in the dictionary. *Why the `if`:* joining an empty list gives `''`, which would look like nothing happened, so it returns a message instead.

**P4.** *Purpose:* it loads the saved goals from a JSON file. *In and out:* a file name goes in, and the saved data comes out. *How:* it opens the file and `json.load` turns the JSON text back into Python data. *What can fail:* `open()` raises `FileNotFoundError` if there's no such file. The `except` catches it, and the caller gets `{}`. *Why:* a file that's never been saved just means that there aren't any goals yet, so the program can carry on with an empty dictionary. It catches only that error, so other problems, such as a damaged file, still show up.

**P5.** `club_report` calls `load_hikes`, which hands back a list of dictionaries. It passes that list to `miles_by_hiker`, which hands back a dictionary of totals. It passes the totals and the goal to `club_summary`, which hands back a string, and `club_report` returns it. Each function does one job, so each one can be read, tested and reused separately. If the file's format changed, only `load_hikes` would have to change.

**P6.** `totals.items()` gives pairs like `('Ben', 7.5)`. The key for each is `(-7.5, 'Ben')`, `(-8.5, 'Ana')` and `(-8.5, 'Cy')`. Sorting goes from small to large, so the minus sign puts the *largest* total first. Ana and Cy tie on the first part, so Python compares the second part, the name, in alphabetical order. The result is `[('Ana', 8.5), ('Cy', 8.5), ('Ben', 7.5)]`.

**P7.** It reads the symbols aloud without saying what the function is *for*. It doesn't say what `miles`, `day` or `goal` mean, why the day numbers start at 1, or that the `return` ends the loop early. "Otherwise it returns None" is misleading, because that happens only after *every* day has been checked. A better version is in P2.

**P8.** (a) *Where:* the `if totals[name] >= goal` at the end of the comprehension. *How:* `>=` becomes `>`. *What then:* before the change it gives `'Ana: 8.5 miles'`, because 8.5 >= 8.5. After it, nobody has more than 8.5, so `lines` is empty and it returns `'Nobody has reached the goal yet.'`
(b) *Where:* the line `return day`. *How:* return `total` instead of `day`. *What then:* the totals go 2, 5, 6.5, so it returns `6.5`. `enumerate` and `day` aren't needed any more, but leaving them in does no harm.
(c) *Where:* the `if` that checks for a missing distance, and its `continue`. *How:* instead of skipping the row, use `0` as the distance. (Setting `miles` to `"0"` there, instead of `continue`, works, because `float("0")` is `0.0`.) *What then:* Cara's hike is `{'hiker': 'Cara', 'trail': 'Lake Loop', 'miles': 0.0}`, and there are five hikes instead of four.

---

## 8. Revision history

| Date | Changes |
|---|---|
| 2026-11-30 | First version. |
| 2026-12-01 | **Exam format:** Part 1 is worth 60 points and Part 2 is worth 40. Added "How Part 1 is divided" (questions and points for each topic) and "How Part 2 works" to section 1. |
| | **Part 2:** two problems, an easier one (15 points) and a harder one (25 points). Each asks you to explain a function and answer a "what if" question. Each comes from your own list of eight functions in `PART2_FUNCTIONS.md`, instead of from any function in your projects, and extensions are no longer included. |
| | **New material:** section 4.4 on answering "what if" questions, question 10 in the section 4.3 checklist, and practice question P8 with answers. |
| | Section 2 (how to study and the sheet of notes) and section 4 now refer to your list of eight functions. |

