"""Would your tests catch a bug? This script finds out.

Run it from this folder:

    python3 check_my_tests.py            (every part)
    python3 check_my_tests.py part3      (just Part 3)

(On Windows, type py instead of python3.)

How it works: it makes broken copies of logic.py, each with one small bug
planted in it (the kind of bug people really write), and runs your tests on
each copy. A good test FAILS when the code is broken. If your tests still
pass on a broken copy, they MISSED that bug, and the hint tells you what
kind of test would catch it.

You don't need to read or change this file, and it never changes logic.py.
"""
import os
import sys
import textwrap
import traceback
import types

HERE = os.path.dirname(os.path.abspath(__file__))
LOGIC_PATH = os.path.join(HERE, "logic.py")
TESTS_PATH = os.path.join(HERE, "test_logic.py")

PARTS = {
    "part1": "apply_discount",
    "part2": "cart_total",
    "part3": "shipping_cost",
    "part4": "average_rating",
    "part5": "restock and low_stock",
    "part6": "buyback_price",
}

# Each bug: (part, what the broken copy does wrong, a hint for a test that catches it,
#            the broken function, which replaces the real one in a copy of logic.py)
BUGS = [
    # --- Part 1 ---
    ("part1", "adds the discount instead of taking it off",
     "Test the docstring example: 25% off 20.00.",
     """
     def apply_discount(price, percent):
         return round(price * (1 + percent / 100), 2)
     """),
    ("part1", "takes the percent off as dollars (20.00 - 25)",
     "Test the docstring example: 25% off 20.00.",
     """
     def apply_discount(price, percent):
         return round(price - percent, 2)
     """),
    ("part1", "forgets to round to cents",
     "Use an example whose exact answer has more than 2 decimal places, like 15% off 19.99.",
     """
     def apply_discount(price, percent):
         return price * (1 - percent / 100)
     """),
    ("part1", "ignores the discount and returns the full price",
     "Your test has to assert something about the answer.",
     """
     def apply_discount(price, percent):
         return price
     """),
    # --- Part 2 ---
    ("part2", "ignores qty (counts one copy of each item)",
     "Use an item with a qty bigger than 1.",
     """
     def cart_total(cart):
         total = 0
         for item in cart:
             total += item["price"]
         return round(total, 2)
     """),
    ("part2", "adds price + qty instead of multiplying",
     "Pick numbers where price + qty and price * qty are different (2 + 2 and 2 * 2 aren't!).",
     """
     def cart_total(cart):
         total = 0
         for item in cart:
             total += item["price"] + item["qty"]
         return round(total, 2)
     """),
    ("part2", "only counts the last item in the cart",
     "Use a cart with several items.",
     """
     def cart_total(cart):
         total = 0
         for item in cart:
             total = item["price"] * item["qty"]
         return round(total, 2)
     """),
    ("part2", "returns None for an empty cart",
     "Test an empty cart: what should it cost?",
     """
     def cart_total(cart):
         if len(cart) == 0:
             return None
         total = 0
         for item in cart:
             total += item["price"] * item["qty"]
         return round(total, 2)
     """),
    # --- Part 3 ---
    ("part3", "gives free shipping only to orders OVER $50 (the bug in Part 3)",
     "Test the boundary itself: exactly 50.00.",
     """
     def shipping_cost(subtotal):
         if subtotal == 0:
             return 0.0
         if subtotal > FREE_SHIPPING_AT:
             return 0.0
         return SHIPPING_FEE
     """),
    ("part3", "starts free shipping at $49 (a typo)",
     "Test just below the boundary: 49.99.",
     """
     def shipping_cost(subtotal):
         if subtotal == 0:
             return 0.0
         if subtotal >= 49.00:
             return 0.0
         return SHIPPING_FEE
     """),
    ("part3", "charges shipping on an empty order",
     "Test a subtotal of 0.",
     """
     def shipping_cost(subtotal):
         if subtotal >= FREE_SHIPPING_AT:
             return 0.0
         return SHIPPING_FEE
     """),
    ("part3", "never gives free shipping",
     "Test an order of more than $50.",
     """
     def shipping_cost(subtotal):
         if subtotal == 0:
             return 0.0
         return SHIPPING_FEE
     """),
    # --- Part 4 ---
    ("part4", "uses // (whole-number division)",
     "Use ratings whose average isn't a whole number, like [4, 5, 5].",
     """
     def average_rating(ratings):
         if len(ratings) == 0:
             return 0.0
         return sum(ratings) // len(ratings)
     """),
    ("part4", "rounds the average to 1 decimal place",
     "Use ratings whose average has many decimal places, like [4, 5, 5], and check it with check_close().",
     """
     def average_rating(ratings):
         if len(ratings) == 0:
             return 0.0
         return round(sum(ratings) / len(ratings), 1)
     """),
    ("part4", "crashes on an empty list (ZeroDivisionError)",
     "Test a book with no ratings: [].",
     """
     def average_rating(ratings):
         return sum(ratings) / len(ratings)
     """),
    ("part4", "returns None for an empty list",
     "Test a book with no ratings, and check the answer is 0.0.",
     """
     def average_rating(ratings):
         if len(ratings) == 0:
             return None
         return sum(ratings) / len(ratings)
     """),
    # --- Part 5 ---
    ("part5", "restock changes the inventory you passed in",
     "Save a copy.deepcopy() of the inventory, call restock, then check the original still equals the copy.",
     """
     def restock(inventory, title, qty):
         inventory[title] = inventory.get(title, 0) + qty
         return inventory
     """),
    ("part5", "restock crashes on a new title (KeyError)",
     "Restock a title that isn't in the inventory yet.",
     """
     def restock(inventory, title, qty):
         new_inventory = dict(inventory)
         new_inventory[title] += qty
         return new_inventory
     """),
    ("part5", "restock replaces the count instead of adding to it",
     "Restock a title that already has some copies.",
     """
     def restock(inventory, title, qty):
         new_inventory = dict(inventory)
         new_inventory[title] = qty
         return new_inventory
     """),
    ("part5", "restock loses the other titles",
     "Use an inventory with two or more titles and check the WHOLE dictionary it returns.",
     """
     def restock(inventory, title, qty):
         return {title: inventory.get(title, 0) + qty}
     """),
    ("part5", "low_stock includes titles with exactly `limit` copies",
     "Put a title with exactly `limit` copies in your inventory.",
     """
     def low_stock(inventory, limit):
         titles = []
         for title, count in inventory.items():
             if count <= limit:
                 titles.append(title)
         return sorted(titles)
     """),
    ("part5", "low_stock forgets to sort the titles",
     "Write the inventory's titles out of alphabetical order, so the answer has to be sorted.",
     """
     def low_stock(inventory, limit):
         titles = []
         for title, count in inventory.items():
             if count < limit:
                 titles.append(title)
         return titles
     """),
    # --- Part 6 ---
    ("part6", "swaps the good and fair rates",
     "Test both \"good\" and \"fair\".",
     """
     def buyback_price(price, condition):
         rates = {"good": 0.25, "fair": 0.50}
         return round(price * rates.get(condition.lower(), 0.0), 2)
     """),
    ("part6", "forgets to round to cents",
     "Use a price whose exact answer has more than 2 decimal places, like \"fair\" for 9.99.",
     """
     def buyback_price(price, condition):
         return price * BUYBACK_RATES.get(condition.lower(), 0.0)
     """),
    ("part6", "cares about capital letters (\"Good\" gets 0.0)",
     "Test a condition with capital letters, like \"Good\" or \"FAIR\".",
     """
     def buyback_price(price, condition):
         return round(price * BUYBACK_RATES.get(condition, 0.0), 2)
     """),
    ("part6", "crashes on any other condition (KeyError)",
     "Test a condition that isn't good or fair, like \"poor\".",
     """
     def buyback_price(price, condition):
         return round(price * BUYBACK_RATES[condition.lower()], 2)
     """),
    ("part6", "pays the fair rate for every condition that isn't good",
     "Test a condition that isn't good or fair, like \"poor\", and check the answer is 0.0.",
     """
     def buyback_price(price, condition):
         if condition.lower() == "good":
             return round(price * 0.50, 2)
         return round(price * 0.25, 2)
     """),
]


def load_module(name, source, path):
    """Run `source` as a fresh module called `name`, so `import name` finds it."""
    module = types.ModuleType(name)
    module.__file__ = path
    sys.modules[name] = module
    exec(compile(source, path, "exec"), module.__dict__)
    return module


def run_part(logic_source, tests_source, part):
    """Run one part's tests against `logic_source`.

    Returns (number of tests, list of (test name, the error it raised) for each failure).
    """
    load_module("logic", logic_source, LOGIC_PATH)
    tests = load_module("test_logic", tests_source, TESTS_PATH)
    names = [name for name, value in vars(tests).items()
             if name.startswith("test_") and part in name and callable(value)]
    failures = []
    for name in names:
        try:
            getattr(tests, name)()
        except Exception as err:   # a crash counts as a failure, just as in pytest
            failures.append((name, err))
    return len(names), failures


def first_lines(err, count=3):
    lines = (f"{type(err).__name__}: {err}").splitlines()
    return "\n".join("        " + line for line in lines[:count])


def check_part(part, logic_source, tests_source):
    """Check one part; return True if its tests pass and catch every bug."""
    print(f"\n=== Part {part[4:]}: {PARTS[part]} ===")
    try:
        count, failures = run_part(logic_source, tests_source, part)
    except Exception:
        print("  test_logic.py or logic.py doesn't load. Fix this first:\n")
        print(textwrap.indent(traceback.format_exc(limit=-1), "    "))
        return False

    if count == 0:
        print(f"  No tests yet. Name them test_{part}_something so this script can find them.")
        return False

    if failures:
        print(f"  {len(failures)} of your {count} {part} tests FAIL on logic.py as it is:")
        for name, err in failures:
            print(f"    {name}\n{first_lines(err)}")
        if any(isinstance(err, NotImplementedError) for _, err in failures):
            print("  That's expected while buyback_price() isn't written: in test-first, the tests\n"
                  "  fail first. Now write the function (TODO 6.2) and run this again.")
        elif part == "part3":
            print("  Is your expected value right? If it is, congratulations: you found the bug.\n"
                  "  Fix it in logic.py (TODO 3.2), then run this again.")
        else:
            print("  Work the expected value out again by hand. The function is right; the test is wrong.")
        print("  (Bugs are only planted once all your tests pass on the real logic.py.)")
        return False

    print(f"  Your {count} test{'s' if count != 1 else ''} {'pass' if count != 1 else 'passes'} on logic.py.")
    bugs = [bug for bug in BUGS if bug[0] == part]
    missed = []
    for _, what, hint, broken in bugs:
        broken_source = logic_source + "\n\n# --- planted bug ---\n" + textwrap.dedent(broken)
        _, failures = run_part(broken_source, tests_source, part)
        if failures:
            print(f"    CAUGHT  a version that {what}")
        else:
            print(f"    MISSED  a version that {what}\n            Hint: {hint}")
            missed.append(what)

    caught = len(bugs) - len(missed)
    print(f"  Bugs caught: {caught} of {len(bugs)}")
    if missed and caught == 0:
        print("  Your tests pass no matter which bug is planted. Does each test assert something?\n"
              "  Then try the examples the hints suggest.")
    elif not missed:
        print("  Every planted bug was caught. Nice work!")
    return not missed


def main():
    wanted = [arg.lower().replace(" ", "") for arg in sys.argv[1:]] or list(PARTS)
    unknown = [part for part in wanted if part not in PARTS]
    if unknown:
        print(f"Unknown part {unknown[0]!r}. Use one of: {', '.join(PARTS)}")
        return 2

    sys.path.insert(0, HERE)   # so a test can `from test_logic import ...` or `import pytest`
    with open(LOGIC_PATH, encoding="utf-8") as f:
        logic_source = f.read()
    with open(TESTS_PATH, encoding="utf-8") as f:
        tests_source = f.read()

    all_good = True
    for part in wanted:
        if not check_part(part, logic_source, tests_source):
            all_good = False
    print()
    return 0 if all_good else 1


if __name__ == "__main__":
    sys.exit(main())
