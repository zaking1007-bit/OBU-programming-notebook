"""Tests for logic.py.

Run them with pytest, from this folder:

    python3 -m pytest                       (Mac)
    py -m pytest                            (Windows)
    python3 -m pytest -k birthday           (only the tests with "birthday" in their name)

A test fails with NotImplementedError until you've written that function.

No pytest? `python3 test_logic.py` (Mac) or `py test_logic.py` (Windows) runs the same tests
and prints PASS, FAIL or TODO for each one.

How these tests deal with randomness
------------------------------------
* "Scripted" tests replace the random module with ScriptedRandom (below), which hands out
  numbers chosen by the test, in order. Then the answer is known exactly. If your code calls a
  different random function from the one the docstring says, or calls it too many or too few
  times, the test says so.
* "Seeded" tests use the real random module with random.seed(...), so every run gets the same
  numbers, and they accept any answer that is close to the true one.
"""
import contextlib
import inspect
import math
import random
import sys

import logic


class ScriptedRandom:
    """Stands in for the random module and hands out pre-chosen values, in order."""

    def __init__(self, random=(), randint=(), choice=(), randint_args=None):
        self.queues = {"random": list(random), "randint": list(randint), "choice": list(choice)}
        self.randint_args = randint_args      # the (a, b) the docstring says to use, if any

    def _next(self, name):
        queue = self.queues[name]
        assert queue, f"your code called random.{name}() more times than this test expected"
        return queue.pop(0)

    def random(self):
        return self._next("random")

    def randint(self, a, b):
        if self.randint_args is not None:
            assert (a, b) == self.randint_args, (
                f"your code called random.randint({a}, {b}), but the docstring says "
                f"random.randint{self.randint_args}")
        value = self._next("randint")
        assert a <= value <= b, (f"the test scripted randint to return {value}, but your code "
                                 f"called random.randint({a}, {b}); check the docstring")
        return value

    def choice(self, seq):
        value = self._next("choice")
        assert value in seq, f"your code called random.choice({seq!r}); check the docstring"
        return value

    def __getattr__(self, name):
        raise AssertionError(f"your code called random.{name}(), but the docstring says which "
                             f"random function to use")

    def check_all_used(self):
        for name, queue in self.queues.items():
            assert not queue, (f"your code called random.{name}() fewer times than this test "
                               f"expected ({len(queue)} value(s) left over)")


@contextlib.contextmanager
def scripted(**values):
    """Run the code inside the `with` block using a ScriptedRandom instead of the random module."""
    fake = ScriptedRandom(**values)
    real = logic.random
    logic.random = fake
    try:
        yield fake
    finally:
        logic.random = real
    fake.check_all_used()


def check(got, expected, what):
    assert got == expected, f"{what}\n        expected: {expected!r}\n        got:      {got!r}"


def check_close(got, expected, tolerance, what):
    assert isinstance(got, (int, float)), f"{what}: expected a number, got {got!r}"
    assert abs(got - expected) <= tolerance, (f"{what}\n        expected: {expected} "
                                              f"(give or take {tolerance})\n        got:      {got}")


# --- using the random module ---------------------------------------------

def test_uses_the_random_module():
    # The tests can only script the random module itself, so logic.py must call random.xxx(...).
    assert inspect.ismodule(logic.random), (
        "logic.random isn't the random module. Did you write 'from random import random'? "
        "Use 'import random' (already at the top of logic.py) and call random.random()")
    for name in ("randint", "choice", "randrange", "uniform", "shuffle", "sample"):
        assert not hasattr(logic, name), (
            f"logic.py has its own '{name}', probably from 'from random import {name}'. "
            f"Delete that line and call random.{name}(...) instead")


# --- estimate_pi ----------------------------------------------------------

def test_estimate_pi_scripted():
    # Darts: (0.1, 0.2) in, (0.9, 0.9) out, (0.5, 0.5) in, (0.99, 0.1) in -> 3 of 4 inside.
    with scripted(random=[0.1, 0.2, 0.9, 0.9, 0.5, 0.5, 0.99, 0.1]):
        got = logic.estimate_pi(4)
    check(got, 3.0, "estimate_pi(4) with 3 of 4 darts inside")


def test_estimate_pi_all_outside():
    with scripted(random=[0.8, 0.8, 0.95, 0.5]):
        got = logic.estimate_pi(2)
    check(got, 0.0, "estimate_pi(2) with both darts outside")


def test_estimate_pi_edge_counts_as_inside():
    # (1.0, 0.0) lands exactly on the circle: 1*1 + 0*0 = 1, and the docstring says <= 1.
    # (0.0, 0.0) is the corner of the square, also inside.
    with scripted(random=[1.0, 0.0, 0.0, 0.0]):
        got = logic.estimate_pi(2)
    check(got, 4.0, "estimate_pi(2) with a dart exactly on the circle (counts as inside)")


def test_estimate_pi_seeded_close():
    random.seed(1)
    check_close(logic.estimate_pi(100_000), math.pi, 0.02, "estimate_pi(100000)")


def test_estimate_pi_is_a_count_of_darts():
    # 4 * inside / n means estimate * n / 4 is a whole number of darts. Returning math.pi fails.
    random.seed(2)
    got = logic.estimate_pi(1000)
    darts_inside = got * 1000 / 4
    assert abs(darts_inside - round(darts_inside)) < 1e-9, \
        f"estimate_pi(1000) returned {got}, which isn't 4 * (darts inside) / 1000"


# --- has_shared_birthday --------------------------------------------------

def test_has_shared_birthday():
    check(logic.has_shared_birthday([12, 200, 12]), True, "[12, 200, 12]")
    check(logic.has_shared_birthday([1, 2, 3]), False, "[1, 2, 3]")
    check(logic.has_shared_birthday([5, 9, 300, 41, 9]), True, "a match that isn't next to each other")
    check(logic.has_shared_birthday([365, 1]), False, "[365, 1]")


def test_has_shared_birthday_small_lists():
    check(logic.has_shared_birthday([]), False, "an empty list")
    check(logic.has_shared_birthday([100]), False, "one person")


def test_has_shared_birthday_does_not_change_list():
    birthdays = [3, 1, 3, 2]
    logic.has_shared_birthday(birthdays)
    check(birthdays, [3, 1, 3, 2], "the list passed in (has_shared_birthday must not change it)")


# --- birthday_sim ---------------------------------------------------------

def test_birthday_sim_scripted():
    # Trial 1: 1, 2, 365 (no match). Trial 2: 4, 9, 4 (match). -> 1 of 2.
    with scripted(randint=[1, 2, 365, 4, 9, 4], randint_args=(1, 365)):
        got = logic.birthday_sim(3, 2)
    check(got, 0.5, "birthday_sim(3, 2) with one shared birthday in two trials")


def test_birthday_sim_uses_has_shared_birthday():
    real = logic.has_shared_birthday
    logic.has_shared_birthday = lambda birthdays: True
    try:
        with scripted(randint=[1, 2, 3, 4], randint_args=(1, 365)):
            got = logic.birthday_sim(2, 2)
    finally:
        logic.has_shared_birthday = real
    check(got, 1.0, "birthday_sim must use has_shared_birthday to check each trial")


def test_birthday_sim_seeded_close():
    random.seed(3)
    check_close(logic.birthday_sim(23, 20_000), 0.5073, 0.02, "birthday_sim(23, 20000)")


# --- birthday_exact -------------------------------------------------------

def test_birthday_exact_small():
    check_close(logic.birthday_exact(1), 0.0, 1e-12, "birthday_exact(1)")
    check_close(logic.birthday_exact(2), 1 / 365, 1e-12, "birthday_exact(2)")
    check_close(logic.birthday_exact(3), 1 - (364 / 365) * (363 / 365), 1e-12, "birthday_exact(3)")


def test_birthday_exact_famous_values():
    check_close(logic.birthday_exact(23), 0.507297, 1e-6, "birthday_exact(23)")
    check_close(logic.birthday_exact(50), 0.970374, 1e-6, "birthday_exact(50)")


def test_birthday_exact_certain():
    check_close(logic.birthday_exact(366), 1.0, 1e-12, "birthday_exact(366)")
    check_close(logic.birthday_exact(400), 1.0, 1e-12, "birthday_exact(400)")


def test_birthday_exact_no_people():
    check_close(logic.birthday_exact(0), 0.0, 1e-12, "birthday_exact(0)")


# --- monty_hall_once ------------------------------------------------------

def test_monty_hall_once_picked_car():
    with scripted(randint=[1, 1], randint_args=(1, 3)):
        check(logic.monty_hall_once(False), True, "car 1, pick 1, stay")
    with scripted(randint=[1, 1], randint_args=(1, 3)):
        check(logic.monty_hall_once(True), False, "car 1, pick 1, switch")


def test_monty_hall_once_picked_goat():
    with scripted(randint=[2, 1], randint_args=(1, 3)):
        check(logic.monty_hall_once(False), False, "car 2, pick 1, stay")
    with scripted(randint=[2, 1], randint_args=(1, 3)):
        check(logic.monty_hall_once(True), True, "car 2, pick 1, switch")


def test_monty_hall_once_every_case():
    # Switching wins exactly when the first pick was wrong.
    for car in logic.DOORS:
        for pick in logic.DOORS:
            with scripted(randint=[car, pick], randint_args=(1, 3)):
                check(logic.monty_hall_once(True), car != pick, f"car {car}, pick {pick}, switch")
            with scripted(randint=[car, pick], randint_args=(1, 3)):
                check(logic.monty_hall_once(False), car == pick, f"car {car}, pick {pick}, stay")


# --- monty_hall -----------------------------------------------------------

def test_monty_hall_scripted():
    # Rounds (car, pick): (1, 1) (2, 1) (3, 3) (1, 2). Switching wins rounds 2 and 4.
    with scripted(randint=[1, 1, 2, 1, 3, 3, 1, 2], randint_args=(1, 3)):
        got = logic.monty_hall(4, True)
    check(got, 0.5, "monty_hall(4, True) winning 2 of 4")


def test_monty_hall_uses_monty_hall_once():
    real = logic.monty_hall_once
    logic.monty_hall_once = lambda switch: switch
    try:
        got = (logic.monty_hall(5, True), logic.monty_hall(5, False))
    finally:
        logic.monty_hall_once = real
    check(got, (1.0, 0.0), "monty_hall must use monty_hall_once to play each round")


def test_monty_hall_seeded_close():
    random.seed(4)
    check_close(logic.monty_hall(20_000, True), 2 / 3, 0.02, "monty_hall(20000, True)")
    check_close(logic.monty_hall(20_000, False), 1 / 3, 0.02, "monty_hall(20000, False)")


# --- random_walk ----------------------------------------------------------

def test_random_walk_scripted():
    with scripted(choice=[(0, 1), (1, 0), (0, 1)]):
        got = logic.random_walk(3)
    check(got, (1, 2), "random_walk(3) going north, east, north")


def test_random_walk_back_to_start():
    with scripted(choice=[(1, 0), (0, -1), (-1, 0), (0, 1)]):
        got = logic.random_walk(4)
    check(got, (0, 0), "random_walk(4) going east, south, west, north")


def test_random_walk_zero_steps():
    with scripted():
        check(logic.random_walk(0), (0, 0), "random_walk(0)")


def test_random_walk_seeded_spread():
    # The average distance after n steps is about 0.89 * sqrt(n).
    random.seed(5)
    check_close(logic.average_distance(400, 2000), 0.886 * 20, 1.0,
                "average distance after 400 steps (uses your random_walk)")


# --- dice_sums ------------------------------------------------------------

def test_dice_sums_scripted():
    with scripted(randint=[1, 1, 6, 6, 3, 4], randint_args=(1, 6)):
        got = logic.dice_sums(2, 3)
    check(got, {2: 1, 3: 0, 4: 0, 5: 0, 6: 0, 7: 1, 8: 0, 9: 0, 10: 0, 11: 0, 12: 1},
          "dice_sums(2, 3) rolling (1, 1), (6, 6) and (3, 4)")


def test_dice_sums_one_die():
    with scripted(randint=[3, 3, 5], randint_args=(1, 6)):
        got = logic.dice_sums(1, 3)
    check(got, {1: 0, 2: 0, 3: 2, 4: 0, 5: 1, 6: 0}, "dice_sums(1, 3) rolling 3, 3 and 5")


def test_dice_sums_every_total_present():
    with scripted():
        got = logic.dice_sums(3, 0)
    check(sorted(got), list(range(3, 19)), "the keys of dice_sums(3, 0)")
    check(sum(got.values()), 0, "the total count for dice_sums(3, 0)")


def test_dice_sums_seeded_bell_curve():
    random.seed(6)
    counts = logic.dice_sums(2, 36_000)
    check(sum(counts.values()), 36_000, "total of all counts for 36000 trials")
    check_close(counts[7], 6000, 300, "how often 2 dice total 7 in 36000 rolls")
    check_close(counts[2], 1000, 150, "how often 2 dice total 2 in 36000 rolls")



# --- runner ---------------------------------------------------------------

def run_all():
    tests = [(name, func) for name, func in globals().items()
             if name.startswith("test_") and callable(func)]
    passed = failed = todo = 0
    for name, func in tests:
        try:
            func()
        except NotImplementedError as err:
            print(f"TODO  {name}: {err}() isn't written yet")
            todo += 1
        except AssertionError as err:
            print(f"FAIL  {name}\n      {err}")
            failed += 1
        except Exception as err:
            print(f"ERROR {name}: {type(err).__name__}: {err}")
            failed += 1
        else:
            print(f"PASS  {name}")
            passed += 1
    print(f"\n{passed} passed, {failed} failed, {todo} not written yet (of {len(tests)} tests)")
    return failed == 0 and todo == 0


if __name__ == "__main__":
    sys.exit(0 if run_all() else 1)
