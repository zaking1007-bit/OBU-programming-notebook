"""Tests for your extension. `python3 -m pytest` runs these along with test_logic.py.

Write at least three tests for the new functions you add to logic.py. Each test is a function
whose name starts with test_, using assert. You can borrow check() from test_logic.py. For
example, for the possible-words helper:

    from test_logic import check

    def test_still_possible_after_one_guess():
        rows = [("crane", ["gray", "gray", "green", "gray", "gray"])]
        check(logic.still_possible(["lamps", "toast", "brick"], rows), ["toast"],
              "words with 'a' in the middle and no c, r, n or e")
"""
import logic
