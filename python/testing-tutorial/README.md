# Testing Tutorial: The Campus Bookstore

All semester, tests have told you whether your code works: you write a function, run
`python3 -m pytest`, and watch the failures turn into passes. Someone else wrote those tests. In
Week 5 of your project, **you** write the tests, for your own extension. This in-class tutorial
shows you how.

The campus bookstore's functions are in `logic.py`, and almost all of them already work. Your job
is to write tests in `test_logic.py` that check they do what they're supposed to, and that would
**catch them if they broke**. Along the way you'll find a real bug, and you'll write one function the test-first way.

You will work through six short parts. Each one explains an idea, gives you a quick experiment, and
then has a few TODOs.

## Files

| File | What it is | Do you edit it? |
|---|---|---|
| `logic.py` | The bookstore's functions | Only in Part 3 (fix a bug) and Part 6 (write a function) |
| `test_logic.py` | **Your tests.** Complete the numbered TODOs. | **Yes** |
| `check_my_tests.py` | Plants bugs in copies of `logic.py` to see if your tests catch them | No |
| `requirements.txt` | Lists pytest, for installing it if you need to | No |

## How to work

1. Open a terminal **in this folder** (the one that contains `logic.py`).
2. Use the same Python as your project. If `python3 -m pytest` says `No module named pytest`, run
   `python3 -m pip install -r requirements.txt` (on Windows: `py -m pip install -r requirements.txt`).
3. After each TODO, run that part's tests, then check them:

   ```sh
   python3 -m pytest -k part1          # do my tests pass?
   python3 check_my_tests.py part1     # would my tests catch a bug?
   ```

   On Windows, type `py` instead of `python3` everywhere in this tutorial.

Some experiments say **in a Python session**. For those, start an interactive Python session by typing
`python3` (or `py`) in the same terminal, and type `exit()` to leave it. The other experiments are
edits to `test_logic.py` that you run with pytest.

---

## Part 1: Your first test

A **test** is a small function that runs your code on an input where you already know the right
answer, and checks that the code gives that answer. That's all it is.

```python
import logic

def test_part1_discount_example():
    assert logic.apply_discount(20.00, 25) == 15.0
```

- `assert` checks that something is true. If it is, nothing happens. If it isn't, Python raises an
  `AssertionError` and the test **fails**.
- **pytest** is the program that runs tests. It finds test files by their names, then calls every
  function in them whose name starts with `test_`, and reports which ones failed. In this course,
  test files are always named `test_something.py` (pytest also accepts a few other patterns, such
  as `something_test.py`, that we won't use). A test function you name `discount_test` or
  `check_discount` is never run.
- Where did `15.0` come from? From the problem: 25% off $20.00 is $20.00 − $5.00 = $15.00. You work
  the answer out **yourself**, then make the code agree with you.

Run `python3 -m pytest -k part1`. Every dot (`.`) is a passing test and every `F` is a failure.

- [ ] **TODO 1.1**: Replace the `pass` in `test_part1_discount_example` with the assert above, and
      run pytest. It passes.

**Experiment:** In `test_logic.py`, change `15.0` to `16.0` and run pytest again. Read the failure from the bottom up:
which test failed, on which line, and what were the two values? Now change it back.

pytest shows the two values for a plain `assert`, but not what you were testing. That's why
your project's `test_logic.py` starts with a helper, `check()`, and this file has a copy:

```python
check(logic.apply_discount(19.99, 15), 16.99, "apply_discount(19.99, 15)")
```

When this fails, it prints what you were testing, then the `expected:` and `got:` values on
separate lines, just like the messages you've been reading all semester.

- [ ] **TODO 1.2**: In `test_part1_discount_rounds`, use `check()` to test 15% off $19.99. Work out
      the answer by hand first: 19.99 × 0.85 = 16.9915, which rounds to 16.99. Run pytest.
- [ ] **TODO 1.3**: Make that test fail on purpose (change `16.99` to `17.0`), run pytest, and
      compare its message with the plain `assert` failure. Then change it back.

Now run `python3 check_my_tests.py part1`. It makes broken copies of `logic.py`, each with one bug
that real people write, and runs your tests on each one. A good test **fails** when the code is
broken. Try it with only TODO 1.1 done, then again with TODO 1.2: which bug did the new test catch?

**Check yourself:** An empty test (just `pass`) always passes. Why is a test that always passes
worse than no test at all?

---

## Part 2: Choosing good examples

Most tests follow the same three steps, often called **Arrange, Act, Assert**:

```python
def test_part2_cart_one_item():
    cart = [{"title": "Planner", "price": 4.50, "qty": 3}]       # Arrange: set up the input
    got = logic.cart_total(cart)                                 # Act: call the function
    check(got, 13.5, "cart_total of 3 planners at 4.50")         # Assert: check the answer
```

Three rules for picking the examples:

1. **Work out the expected value by hand.** Never run the function and paste what it printed into
   your test: if the function is wrong, your test is now wrong too, and it will pass forever.
   Show your arithmetic in a comment so the next reader can check it.
2. **Test one idea per test, and name the test after that idea.** When `test_part2_cart_empty`
   fails, you know what's broken before you even read the message.
3. **Pick examples that tell right from wrong.** A cart with one copy of one item can't tell
   whether the code multiplies by `qty` at all. And $2.00 × 2 copies is 4, but so is 2 + 2!

- [ ] **TODO 2.1**: Test a cart with one item and more than one copy of it (you can use the
      example above).
- [ ] **TODO 2.2**: Test a cart with three different items. Put your hand calculation in a comment.
- [ ] **TODO 2.3**: Test an empty cart, `[]`. What should it cost?

Run `python3 check_my_tests.py part2`. Did you catch all four planted bugs?

**Check yourself:** Your friend tests `cart_total` with one item, priced at $2.00, with `qty` 2.
Which planted bug can't that test catch?

---

## Part 3: Edge cases, boundaries, and a real bug

The bookstore's rule is: **orders of $50.00 or more ship free**, smaller orders pay $5.99, and an
empty order costs nothing. Read `shipping_cost` in `logic.py`.

Bugs hide at the edges. A rule like "$50 or more" has a **boundary** at exactly 50, and the classic
mistake is to write `>` where you meant `>=` (or `<` for `<=`). The two docstring examples, $75.00
and $20.00, are far from the edge, so they can't tell the difference. Good testers check
just below, exactly at, and just above each boundary, plus the **edge cases** like zero or an empty
list:

| Subtotal | Why test it | Expected |
|---|---|---|
| 20.00 | an ordinary small order | 5.99 |
| 49.99 | just below the boundary | 5.99 |
| 50.00 | exactly at the boundary | 0.0 |
| 50.01 | just above | 0.0 |
| 0 | the empty order | 0.0 |

- [ ] **TODO 3.1**: Write one test per row, named `test_part3_shipping_...`. Run
      `python3 -m pytest -k part3`.

One of them fails. When a test fails, **someone** is wrong: the test or the code. Before you
touch the code, re-read the rule and check your expected value. Here, the rule says "$50.00 or
more", so your test is right, and you've found a real bug.

- [ ] **TODO 3.2**: Fix the bug in `shipping_cost`. Run pytest until all your Part 3 tests pass,
      then run `python3 check_my_tests.py part3`.

Your test now **guards** that line: if anyone ever changes `>=` back to `>`, the test fails
right away. This is why people keep tests after the code works.

**Check yourself:** The function's two docstring examples passed with the bug still in it. What
does that tell you about testing only the docstring example?

---

## Part 4: Testing decimal numbers

**Experiment:** In a Python session, type `0.1 + 0.2` and then `0.1 + 0.2 == 0.3`.

Computers store most decimals as very close approximations, so two calculations that should give
the same number can differ in the 16th decimal place. Comparing decimals with `==` can fail even
when the code is right. Instead, check that the answer is **close enough**, with `check_close()`
from the top of `test_logic.py`:

```python
check_close(logic.average_rating([4, 5, 5]), 14 / 3, "average_rating([4, 5, 5])")
```

The answer must be within 0.000000001 of 14 / 3, which is plenty. (pytest has its own version:
`assert got == pytest.approx(expected)`. Either is fine.)

This is also where the "examples that tell right from wrong" rule really matters. The docstring
example, `[4, 5, 3]`, averages exactly 4, so it can't tell `/` from `//`. Pick ratings whose
average isn't a whole number.

- [ ] **TODO 4.1**: Test `average_rating` on ratings whose average isn't a whole number, using
      `check_close()`. Write the expected value as a fraction such as `14 / 3`, not `4.67`.
- [ ] **TODO 4.2**: Test a book with no ratings yet.

Run `python3 check_my_tests.py part4`.

**Check yourself:** Why should the expected value be `14 / 3` and not `4.67`?

---

## Part 5: Lists and dictionaries

`check()` uses `==`, which compares whole lists and dictionaries at once. Check the **whole**
answer, not just one piece of it; a function can get the title you asked about right and quietly
lose all the others. Remember that order matters in a list (`[1, 2] != [2, 1]`) but not in a
dictionary.

`restock` promises to return a **new** inventory and leave the one you pass in alone.

**Experiment:** In a Python session:

```python
a = {"Dune": 2}
b = a
b["Dune"] = 9
print(a)
```

`b = a` doesn't copy anything: `a` and `b` are two names for the **same** dictionary. A function
that changes a dictionary you passed in changes your copy too, and that kind of bug is hard to
spot. To test that a function leaves its input alone, save a real copy first and compare
afterwards:

```python
inventory = {"Dune": 2, "Emma": 7}
before = copy.deepcopy(inventory)       # a real copy, not just a second name
logic.restock(inventory, "Dune", 3)
check(inventory, before, "the inventory passed to restock")
```

- [ ] **TODO 5.1**: Test restocking a title that's already in an inventory of two or more titles.
      Check the whole dictionary it returns.
- [ ] **TODO 5.2**: Test restocking a title that isn't in the inventory yet.
- [ ] **TODO 5.3**: Test that `restock` leaves the inventory you pass in unchanged.
- [ ] **TODO 5.4**: Test `low_stock`. Build an inventory that checks the boundary (a title with
      exactly `limit` copies) and the sorting (titles that aren't already in alphabetical order).

Run `python3 check_my_tests.py part5`.

**Check yourself:** Search your project's `test_logic.py` for `deepcopy`. If it's there, which
function's input is it protecting, and what would go wrong in the program if that function
changed it?

---

## Part 6: Tests first

Read the docstring of `buyback_price` in `logic.py`. It isn't written yet, and that's on purpose.
This time, you write the tests **before** the function. Thinking up the tests first makes you
decide exactly what the function should do, including the awkward cases, before you're
distracted by how to do it.

A recipe for finding the tests, which works for any function:

1. **The example** from the docstring.
2. **Each path** through the rules: here "good", "fair", and anything else.
3. **The tricky input** the docstring warns you about: here, capital letters.
4. **An answer that needs rounding**, if the function rounds.

- [ ] **TODO 6.1**: Write at least three `test_part6_...` tests from the recipe. Run
      `python3 -m pytest -k part6`: every one fails with `NotImplementedError`. That's expected.
- [ ] **TODO 6.2**: Now write `buyback_price` in `logic.py`, and run pytest until your tests pass.
      Then run `python3 check_my_tests.py part6`.

**Check yourself:** Did writing the tests first change how you wrote the function?

---

## Wrap-up: your project's Week 5 tests

Run `python3 -m pytest` and `python3 check_my_tests.py` one last time. Then you're ready for the
project. In Week 5 you add an extension to `logic.py` and write **at least three tests** for it in
your project's `test_extension.py`. The project has no `check_my_tests.py`, so you have to be
the one who asks "would this test catch a bug?" A good set looks like this:

```python
import logic
from test_logic import check, check_close    # reuse the provided helpers


def test_my_function_example():
    # the example from your docstring, worked out by hand
    ...


def test_my_function_edge_case():
    # an empty list, zero, a missing key, a new player, ...
    ...


def test_my_function_boundary():
    # exactly at a limit, or the tricky input your docstring mentions
    ...
```

Run them with `python3 -m pytest test_extension.py`, or run `python3 -m pytest` for every test at
once.

**Checklist for each test:**

- [ ] Its name starts with `test_` and says what it checks.
- [ ] Its expected value was worked out by hand, not copied from your function's output.
- [ ] It would **fail** if the function were wrong. (Try it: break your function on purpose, run the
      test, and watch it fail. Then fix the function again.)
- [ ] It checks the whole answer: the whole list or dictionary, with `check_close()` for decimals.
- [ ] It tests a function in `logic.py`, not the menus or drawing in `main.py`.

**If your extension reads or writes a file** (a high-score file, for example), look at how your
project's `test_logic.py` tests its file functions: it makes a temporary folder with
`tempfile.TemporaryDirectory()`, so the tests never touch your real data files.

**Before you leave, make sure you can answer:**

1. How does pytest decide which functions are tests?
2. Where should a test's expected value come from, and where shouldn't it?
3. A rule says "10 or fewer". Which three values would you test, and why?
4. Why do tests for decimal answers use `check_close()` instead of `==`?
5. How do you test that a function didn't change the list or dictionary you gave it?

## Common problems

| You see | What it means |
|---|---|
| `ModuleNotFoundError: No module named 'logic'` | Your terminal isn't in this folder. `cd` into the folder that has `logic.py`. |
| `No module named pytest` | Install it: `python3 -m pip install -r requirements.txt`. |
| `no tests ran` or `deselected` | Your test's name doesn't start with `test_`, or doesn't contain the part you asked for with `-k`. |
| `NameError: name 'logic' is not defined` | You deleted `import logic` from the top of `test_logic.py`. |
| A test passes, but `check_my_tests.py` says MISSED | Your test doesn't check enough. Read the hint. |
