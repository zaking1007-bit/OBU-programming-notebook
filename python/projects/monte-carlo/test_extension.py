"""Tests for your extension. pytest runs these along with test_logic.py.

Write at least three tests for the new functions you add to logic.py. Each test is a function
whose name starts with test_, using assert. You can borrow the tools from test_logic.py, as in
the examples below: scripted() to feed your function chosen random numbers, and check_close()
for answers that only need to be near the right value.

    import random
    from test_logic import scripted, check, check_close

    def test_area_under_square_scripted():
        # (0.5, 0.1) is under y = x*x, and (0.5, 0.9) isn't: 1 of 2 darts.
        with scripted(random=[0.5, 0.1, 0.5, 0.9]):
            check(logic.area_under_square(2), 0.5, "area_under_square(2)")

    def test_area_under_square_seeded():
        random.seed(1)
        check_close(logic.area_under_square(100_000), 1 / 3, 0.01, "area_under_square(100000)")
"""
import logic
