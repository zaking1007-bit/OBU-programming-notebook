# The `join()` Method Tutorial

You already know how to build a string with a loop and `+=`. In this in-class tutorial you will
learn `join()`, the string method Python programmers use to glue a list of strings together, and
see why it is the clearer, less error-prone tool for that job: there is no separator bookkeeping
for you to get wrong.

Every part works the same way: `tutorial.py` gives you a **loop version** of a task that already
works. You write the **same task with `join()`**, then run the program to see the two versions
side by side. Once, in Part 3, you go the other way and turn a `join()` back into a loop.

## Files

| File | What it is | Do you edit it? |
|---|---|---|
| `tutorial.py` | The tasks. Complete the numbered TODOs. | **Yes** |
| `tests/test_tutorial.py` | Self-check tests for every TODO | No |

## How to work

1. Open a terminal **in this folder** (the one that contains `tutorial.py`).
2. Use the same environment as your labs. If you need a new one,
   `python -m pip install -r requirements.txt` installs pytest.
3. After each TODO:
   - run `python tutorial.py` to compare the loop version with yours, and
   - run `pytest -k part1` (or `part2`, `part3`, ...) to check that part.
4. Try the experiments in an interactive Python session: type `python` in the terminal, and
   `exit()` to leave.

The tests check two things for every task: that your answer is correct, and that it uses the
technique the part is practicing. So a `join()` TODO solved with a loop will still fail.

---

## Part 1: Why `join()`? The trailing-separator problem

Read `sentence_loop` in `tutorial.py`. Its job is simple: put a space between words. But look at
how much code it needs to avoid an extra space before the first word or after the last one,
including a `first` variable whose only job is to remember whether this is the first word.

**Experiment:** predict the result, then run it.

```python
result = ""
for word in ["Python", "is", "fun"]:
    result += word + " "
print(repr(result))
```

That trailing space is the classic bug. `join()` avoids it completely, because it puts the
separator only **between** items:

```python
" ".join(["Python", "is", "fun"])      # 'Python is fun'
```

Read it as "use `" "` to join these." The **separator** is the string *before* the dot, and the
list of strings goes *inside* the parentheses. It feels backwards at first; everyone thinks so.

- [ ] **TODO 1.1**: `sentence(words)` does the same job as `sentence_loop`, with `join()`.

**Check yourself:** What does `" ".join(["Hello"])` return? And `" ".join([])`? Why does neither
case need the special handling that `sentence_loop` has?

---

## Part 2: Any separator you like

The separator can be any string: a comma and a space, a dash, a whole word, or even the empty
string `""`, which puts nothing between the pieces.

```python
" | ".join(["home", "about", "contact"])   # 'home | about | contact'
"".join(["ab", "cd"])                       # 'abcd'
```

`join()` accepts any sequence of strings, not just a list. A **string** is a sequence of
one-character strings, so you can join its letters directly:

```python
"*".join("abc")      # 'a*b*c'
```

**Experiment:** what do `", ".join("hi")` and `"".join(["h", "i"])` return? Predict first.

- [ ] **TODO 2.1**: `comma_list(items)` separates items with `", "`.
- [ ] **TODO 2.2**: `spell_out(word)` puts a dash between the letters: `"cat"` becomes `"c-a-t"`.
- [ ] **TODO 2.3**: `glue(pieces)` sticks the pieces together with nothing between them.

**Check yourself:** `glue_loop` and `glue` give the same answer. Which would you rather read six
months from now?

---

## Part 3: Lines of text, and going back to a loop

The newline character `"\n"` is a separator too. `"\n".join(items)` puts each item on its own
line, with no newline after the last one, which is exactly what you want when you `print()` it.

This time `as_lines` (the `join()` version) is already written. Your job is the reverse:

- [ ] **TODO 3.1**: `as_lines_loop(items)` does the same job with a `for` loop and **no**
      `join()`. Watch out for a newline after the last item; the tests will catch it. Also test
      your loop with an empty string as the **first** item: `as_lines(["", "x"])` is `"\nx"`. A loop
      that decides "is this the first item?" by checking whether `result` is still empty gets
      this wrong. How does `sentence_loop` decide?

**Check yourself:** Look at your loop and at `sentence_loop` from Part 1. What do they have in
common? How much of that code disappears with `join()`?

---

## Part 4: Joining numbers

`join()` only joins **strings**. Give it a number and it stops:

```python
", ".join([1, 2, 3])
# TypeError: sequence item 0: expected str instance, int found
```

Read the error message: it names the position (`item 0`) and the type it found (`int`). The fix
is to convert each number with `str()` first, then join the list of strings.

- [ ] **TODO 4.1**: `join_numbers(numbers, separator)` builds a list of `str()` versions of the
      numbers with a loop, then joins that list. For example,
      `join_numbers([3, 14, 15], " + ")` returns `"3 + 14 + 15"`.

**Check yourself:** `join_numbers_loop` calls `str()` too. Why can neither version skip it?

(Coming soon: the List Comprehensions tutorial shows a one-line way to build that list of
strings.)

---

## Part 5: `split()` and `join()` together

`split()` and `join()` are opposites: `split()` breaks a string into a list of words, and
`join()` puts a list back together. Using them as a pair solves many text problems in one line.

```python
words = "red  green   blue".split()     # ['red', 'green', 'blue']
"-".join(words)                          # 'red-green-blue'
```

`split()` with no argument splits on **any** run of whitespace (spaces, tabs and newlines) and
ignores whitespace at the ends, which makes it a great cleaner.

**Experiment:** what do `"  a   b ".split()` and `"  a   b ".split(" ")` return? Why are they
different?

- [ ] **TODO 5.1**: `clean_spaces(text)` trims the ends and squeezes each run of whitespace to
      one space. Compare your one line with `clean_spaces_loop`.
- [ ] **TODO 5.2**: `reverse_words(sentence_text)` reverses the order of the words. You will
      need a slice you have used before.
- [ ] **TODO 5.3**: `and_list(items)` writes an English list: `"water"`, `"salt and pepper"`,
      `"ham, eggs and toast"` (no comma before "and"). Use `join()` for all but the last item.

**Check yourself:** In `and_list`, why do the empty list and the one-item list need their own
`if` statements? What would `", ".join(items[:-1]) + " and " + items[-1]` produce for
`["water"]`?

---

## Wrap-up

Run `pytest` one last time; every test should pass. Before you leave, make sure you can answer:

1. In `" - ".join(parts)`, which part is the separator, and what must `parts` contain?
2. Why does `join()` never leave a separator at the end, when a `+=` loop often does?
3. What does `"".join(...)` do?
4. What error do you get when you join numbers, and how do you fix it?
5. How do `split()` and `join()` work together to clean up messy whitespace?
