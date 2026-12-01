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
import datetime

def test_starting_date():
    answers = ["about", "above", "actor"]
    date = datetime.date(2021, 6, 19)
    result = logic.word_of_the_day(answers, date)
    assert result == "about" # the first word because this is the first date 

def test_later_date():
    answers = ["about", "above", "actor"]
    date = datetime.date(2021, 6, 20)
    result = logic.word_of_the_day(answers, date)
    assert result == "above" # one day later 

def test_list_wraparound():
    answers = ["about", "above", "actor"]
    date = datetime.date(2021, 6, 22)
    result = logic.word_of_the_day(answers, date)
    assert result == "about" # this wraps around the list of answers and goes back to the start 