"""YOUR tests for logic.py. Follow README.md, one part at a time.

Run every test, from this folder:

    python3 -m pytest                    (Mac)
    py -m pytest                         (Windows)

Run only one part's tests (part1, part2, ...):

    python3 -m pytest -k part1

Then see whether your tests would catch a bug:

    python3 check_my_tests.py part1      (Mac)
    py check_my_tests.py part1           (Windows)

Keep "part1", "part2", ... in your test names so -k and check_my_tests.py
can find them.
"""
import copy

import logic


def check(got, expected, what):
    """Fail with a clear message if got isn't equal to expected.

    (The same helper is at the top of your project's test_logic.py.)
    """
    assert got == expected, f"{what}\n        expected: {expected!r}\n        got:      {got!r}"


def check_close(got, expected, what, tolerance=1e-9):
    """Like check(), for decimal numbers that only need to be very close."""
    assert isinstance(got, (int, float)), f"{what}: expected a number, got {got!r}"
    assert abs(got - expected) <= tolerance, f"{what}\n        expected: {expected}\n        got:      {got}"


# --- Part 1: your first test ------------------------------------------------

def test_part1_discount_example():
    # TODO 1.1: test the example in apply_discount's docstring with a plain assert.
    pass


def test_part1_discount_rounds():
    # TODO 1.2: test a discount whose exact answer has more than 2 decimal places,
    #           using check() this time.
    pass


# --- Part 2: choosing examples ------------------------------------------------

def test_part2_cart_one_item():
    # TODO 2.1: a cart with one item, and more than one copy of it.
    pass


def test_part2_cart_several_items():
    # TODO 2.2: a cart with three different items. Work the answer out by hand
    #           first and show your arithmetic in a comment.
    pass


def test_part2_cart_empty():
    # TODO 2.3: an empty cart.
    pass


# --- Part 3: boundaries, and a real bug ------------------------------------------

# TODO 3.1: write test_part3_shipping_... functions (your own names) for the
#           cases in the README's table. Then fix the bug they find (TODO 3.2).


# --- Part 4: decimal numbers --------------------------------------------------

# TODO 4.1 and 4.2: write test_part4_... functions here.


# --- Part 5: lists and dictionaries ---------------------------------------------

# TODO 5.1 to 5.4: write test_part5_... functions here.


# --- Part 6: tests first ------------------------------------------------------

# TODO 6.1: write at least three test_part6_... functions here BEFORE you write
#           buyback_price() in logic.py.
