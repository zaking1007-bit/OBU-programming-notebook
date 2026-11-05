# List Comprehensions Tutorial

You have written many loops that start with an empty list and `append()` to it. A **list
comprehension** writes that whole pattern in one expression. In this in-class tutorial you will
learn to read and write comprehensions, starting simple and ending with some advanced forms:
two `for` clauses, comprehensions inside comprehensions, dictionary and set comprehensions, and
`enumerate()`.

Every part works the same way: `tutorial.py` gives you a **loop version** of a task that already
works. You write the **same task as a comprehension**, then run the program to see the two
versions side by side. Once, in Part 3, you go the other way and turn a comprehension back into a
loop.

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
technique the part is practicing. So a comprehension TODO solved with a `for` loop will still
fail.

---

## Part 1: Building a new list from an old one

Here is the loop pattern you know, and the comprehension that does the same thing:

```python
result = []
for n in range(1, 4):
    result.append(n * 10)          # [10, 20, 30]

result = [n * 10 for n in range(1, 4)]   # [10, 20, 30]
```

The square brackets say "build a list." Inside them, read the comprehension **from the `for`
outward**: "for each `n` in `range(1, 4)`, put `n * 10` in the list." The **expression** at the
front (`n * 10`) is exactly what the loop appends.

```text
[ n * 10   for n in range(1, 4) ]
  ^^^^^^   ^^^^^^^^^^^^^^^^^^^^
  what to  where the items
  put in   come from
```

**Experiment:** predict, then run: `[letter * 2 for letter in "abc"]` and `[len(w) for w in ["hi", "there"]]`.

- [ ] **TODO 1.1**: `squares(n)` returns the squares of 1 through `n`.
- [ ] **TODO 1.2**: `shout(words)` returns each word in uppercase with `"!"` added.

**Check yourself:** Like the loop, a comprehension builds a **new** list. After
`loud = shout(names)`, has `names` changed?

---

## Part 2: Keeping only some items (filtering)

Add an `if` at the **end** to keep only the items that pass a test:

```python
[n for n in [5, 12, 7, 20] if n > 10]       # [12, 20]
```

The loop version puts the `if` inside the `for`, around the `append()`. The comprehension keeps
the same pieces in the same order, just on one line.

**Experiment:** what does `[w for w in ["cat", "dog", "cow"] if w.startswith("c")]` return?

- [ ] **TODO 2.1**: `evens(numbers)` keeps only the even numbers.
- [ ] **TODO 2.2**: `long_words(words, min_length)` keeps words with at least `min_length`
      letters.

**Check yourself:** What does a filtering comprehension return when **no** item passes the test?

---

## Part 3: Transform and filter together, and going back to a loop

The expression at the front and the `if` at the end work together. The `if` decides **which**
items get in; the expression decides **what** goes in for each one:

```python
[w.upper() for w in ["sky", "", "sea"] if w != ""]    # ['SKY', 'SEA']
```

- [ ] **TODO 3.1**: `initials(names)` returns the uppercase first letter of each name, skipping
      blank names. Names may have spaces around them.

Being able to **read** a comprehension matters as much as writing one. This time
`positive_doubles` (the comprehension) is already written. Your job is the reverse:

- [ ] **TODO 3.2**: `positive_doubles_loop(numbers)` does the same job with a `for` loop and
      **no** comprehension.

**Check yourself:** In `initials`, why must you `.strip()` the name before you take `[0]`? What
happens with `"  grace"` if you don't?

---

## Part 4: Choosing a value with if/else

Sometimes you don't want to *drop* items; you want to *choose* between two values for every item.
That uses a **conditional expression**, and it goes at the **front**:

```python
["big" if n > 10 else "small" for n in [5, 12]]   # ['small', 'big']
```

Compare the two kinds of `if`:

| Where | Form | Meaning | Output length |
|---|---|---|---|
| End | `[x for x in items if test]` | **filter**: keep only items that pass | can be shorter |
| Front | `[a if test else b for x in items]` | **choose**: pick `a` or `b` for each item | always the same |

**Experiment:** one of these is a `SyntaxError`. Which one, and why?
`[n for n in [1, 2] if n > 1 else 0]` and `[n if n > 1 else 0 for n in [1, 2]]`

- [ ] **TODO 4.1**: `pass_fail(scores)` turns each score into `"pass"` (60 or more) or `"fail"`.
- [ ] **TODO 4.2**: `cap_at_100(scores)` lowers any score above 100 to 100 and keeps the rest.

**Check yourself:** `pass_fail` always returns a list the same length as `scores`, but `evens`
may not. Why?

---

## Part 5: Advanced comprehensions

### Two `for` clauses

A comprehension can have more than one `for`. They run **in the same order as nested loops**:
the first `for` is the outer loop.

```python
[(x, y) for x in [1, 2] for y in ["a", "b"]]
# [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
```

The inner `for` can use the outer loop's variable, which is how you **flatten** a list of lists:

```python
[n for row in [[1, 2], [3]] for n in row]     # [1, 2, 3]
```

- [ ] **TODO 5.1**: `all_pairs(colors, sizes)` returns every `(color, size)` tuple.
- [ ] **TODO 5.2**: `flatten(rows)` returns all the items of a list of lists in one list.

### A comprehension inside a comprehension

To build a list of **lists** (a grid), put one comprehension inside another. The inner one
builds one row; the outer one repeats it for every row:

```python
[[r + c for c in range(3)] for r in range(2)]   # [[0, 1, 2], [1, 2, 3]]
```

Notice the difference from two `for` clauses: there, the result is one **flat** list; here, each
inner comprehension makes its own **row**.

- [ ] **TODO 5.3**: `times_table(n)` returns an `n` × `n` multiplication table as a list of
      rows.

### Dictionary and set comprehensions

The same idea builds dictionaries and sets. Use braces `{ }`. A dictionary comprehension has a
`key: value` pair at the front; a set comprehension has just a value:

```python
{w: w.upper() for w in ["a", "b"]}        # {'a': 'A', 'b': 'B'}
{n % 3 for n in [1, 4, 7, 9]}              # {0, 1}  (a set: no duplicates, no order)
```

- [ ] **TODO 5.4**: `word_lengths(words)` returns a dictionary mapping each word to its length.
- [ ] **TODO 5.5**: `first_letters(words)` returns the **set** of lowercase first letters of the
      non-empty words.

### Unpacking with `enumerate()`

Anything you can loop over works in a comprehension, including `enumerate()`, and you can unpack
the pairs it produces right in the `for` clause:

```python
[f"{i}: {c}" for i, c in enumerate("hi")]   # ['0: h', '1: i']
```

- [ ] **TODO 5.6**: `numbered(items)` returns each item as `"<number>. <item>"`, counting from 1.

**Check yourself:** `word_lengths(["hi", "hi"])` returns `{"hi": 2}`, with only one entry. Why?
What would a *list* comprehension of the lengths return instead?

---

## Wrap-up: when *not* to use a comprehension

Comprehensions are for **building a new collection**. Reach for a regular loop instead when:

- the loop exists to **do** something rather than build a list: printing, writing a file, or
  changing a variable. `[print(x) for x in items]` works but builds a useless list of `None`s.
- the logic needs several steps, `elif` branches, or `try`/`except`. If you can't read it aloud
  in one breath, write the loop.
- you have stacked three or more `for` clauses or conditions. Correct, but unreadable.

Run `pytest` one last time; every test should pass. Before you leave, make sure you can answer:

1. In `[x * 2 for x in nums if x > 0]`, which part is the expression, which is the loop, and
   which is the filter?
2. What is the difference between an `if` at the end and an `if ... else` at the front?
3. In a comprehension with two `for` clauses, which one is the outer loop?
4. What changes in the syntax for a dictionary comprehension? For a set comprehension?
5. Name one situation where a plain `for` loop is the better choice.
