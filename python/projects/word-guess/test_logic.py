"""Tests for logic.py.

Run them with pytest, from this folder:

    python3 -m pytest test_logic.py           (Mac)
    py -m pytest test_logic.py                (Windows)
    python3 -m pytest -k score_guess          (only the tests with "score_guess" in their name)

A test fails with NotImplementedError until you've written that function.

No pytest? `python3 test_logic.py` (Mac) or `py test_logic.py` (Windows) runs the same tests
and prints PASS, FAIL or TODO for each one.
"""
import copy
import json
import os
import sys
import tempfile

import logic

G, Y, X = "green", "yellow", "gray"      # short names so the expected scores line up
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def check(got, expected, what):
    assert got == expected, f"{what}\n        expected: {expected!r}\n        got:      {got!r}"


def write_temp_file(folder, name, text):
    path = os.path.join(folder, name)
    with open(path, "w") as file:
        file.write(text)
    return path


# --- load_words -----------------------------------------------------------

def test_load_words_basic():
    with tempfile.TemporaryDirectory() as folder:
        path = write_temp_file(folder, "words.txt", "crane\nslate\nabout\n")
        check(logic.load_words(path), ["crane", "slate", "about"], "a file of three words")


def test_load_words_cleans_lines():
    with tempfile.TemporaryDirectory() as folder:
        path = write_temp_file(folder, "words.txt", "Crane\n\n  slate \nABOUT")
        check(logic.load_words(path), ["crane", "slate", "about"],
              "a file with capitals, a blank line, extra spaces and no newline at the end")


def test_load_words_real_lists():
    answers = logic.load_words(os.path.join(DATA, "answers.txt"))
    allowed = logic.load_words(os.path.join(DATA, "allowed.txt"))
    check(len(answers) > 500, True, "more than 500 words in data/answers.txt")
    check(answers[:3], ["about", "above", "actor"], "the first three words of data/answers.txt")
    check(all(len(word) == 5 for word in answers), True, "every answer has 5 letters")
    check(set(answers) <= set(allowed), True, "every answer is also an allowed guess")


# --- is_valid_guess -------------------------------------------------------

def test_is_valid_guess_real_word():
    check(logic.is_valid_guess("crane", ["crane", "slate"]), True, "'crane' with a list of words")
    check(logic.is_valid_guess("slate", {"crane", "slate"}), True, "'slate' with a set of words")


def test_is_valid_guess_not_a_word():
    check(logic.is_valid_guess("zzzzz", ["crane", "slate"]), False, "'zzzzz'")


def test_is_valid_guess_wrong_length():
    check(logic.is_valid_guess("cran", ["crane"]), False, "'cran' (4 letters)")
    check(logic.is_valid_guess("cranes", ["crane"]), False, "'cranes' (6 letters)")
    check(logic.is_valid_guess("", ["crane"]), False, "an empty guess")


def test_is_valid_guess_checks_more_than_the_list():
    # Even if a bad entry sneaks into the word list, a guess must be 5 letters, all letters.
    words = {"cr4ne", "cran", "crane"}
    check(logic.is_valid_guess("cr4ne", words), False, "'cr4ne' (has a digit), even though it's in words")
    check(logic.is_valid_guess("cran", words), False, "'cran' (4 letters), even though it's in words")


# --- score_guess ----------------------------------------------------------

def test_score_all_green():
    check(logic.score_guess("crane", "crane"), [G, G, G, G, G], "guess 'crane', answer 'crane'")


def test_score_all_gray():
    check(logic.score_guess("fizzy", "crane"), [X, X, X, X, X], "guess 'fizzy', answer 'crane'")


def test_score_mixed():
    check(logic.score_guess("crane", "trace"), [Y, G, G, X, G], "guess 'crane', answer 'trace'")
    check(logic.score_guess("slate", "least"), [Y, Y, G, Y, Y], "guess 'slate', answer 'least'")


def test_score_returns_five_colors():
    got = logic.score_guess("audio", "crane")
    check(type(got), list, "the type score_guess returns")
    check(len(got), 5, "how many colors score_guess returns")


def test_score_repeated_letter_in_guess_only_one_in_answer():
    # One "e" in the answer: only the first "e" in the guess is yellow.
    check(logic.score_guess("speed", "abide"), [X, X, Y, X, Y], "guess 'speed', answer 'abide'")


def test_score_green_uses_up_the_letter():
    # The answer's only "e" is used by the green "e", so the earlier "e"s are gray.
    check(logic.score_guess("geese", "those"), [X, X, X, G, G], "guess 'geese', answer 'those'")


def test_score_green_beats_an_earlier_yellow():
    # Two "s"s in the answer, three in the guess. The green "s" (4th letter) gets one copy
    # first; only one copy is left for the earlier ones, so the 1st "s" is yellow, the 3rd gray.
    check(logic.score_guess("sassy", "brass"), [Y, Y, X, G, X], "guess 'sassy', answer 'brass'")


def test_score_repeated_letter_in_both():
    check(logic.score_guess("llama", "hello"), [Y, Y, X, X, X], "guess 'llama', answer 'hello'")
    check(logic.score_guess("hello", "llama"), [X, X, Y, Y, X], "guess 'hello', answer 'llama'")
    check(logic.score_guess("abbey", "kebab"), [Y, Y, G, Y, X], "guess 'abbey', answer 'kebab'")


def test_score_repeated_letter_in_answer_only():
    # The answer has three "e"s; the guess has one, in the wrong spot: just one yellow.
    check(logic.score_guess("early", "geese"), [Y, X, X, X, X], "guess 'early', answer 'geese'")


# --- update_keyboard ------------------------------------------------------

def test_update_keyboard_from_empty():
    got = logic.update_keyboard({}, "crane", [Y, G, G, X, G])
    check(got, {"c": Y, "r": G, "a": G, "n": X, "e": G}, "the keyboard after one guess")


def test_update_keyboard_upgrades():
    got = logic.update_keyboard({"c": X, "r": Y}, "crane", [Y, G, X, X, X])
    check(got["c"], Y, "'c' going from gray to yellow")
    check(got["r"], G, "'r' going from yellow to green")


def test_update_keyboard_never_downgrades():
    got = logic.update_keyboard({"e": G, "s": Y}, "speed", [X, X, Y, X, Y])
    check(got["e"], G, "'e' was green, then yellow and gray in this guess")
    check(got["s"], Y, "'s' was yellow, then gray in this guess")


def test_update_keyboard_repeated_letter_keeps_best():
    got = logic.update_keyboard({}, "speed", [X, X, Y, X, Y])
    check(got, {"s": X, "p": X, "e": Y, "d": Y}, "the keyboard after 'speed' (the 2nd 'e' is gray)")


def test_update_keyboard_does_not_change_input():
    keyboard = {"c": X}
    logic.update_keyboard(keyboard, "crane", [Y, G, G, X, G])
    check(keyboard, {"c": X}, "the dict passed in (update_keyboard must return a NEW dict)")


# --- record_game ----------------------------------------------------------

def test_record_game_first_win():
    check(logic.record_game(logic.new_stats(), True, 3),
          {"played": 1, "wins": 1, "current_streak": 1, "max_streak": 1,
           "guess_counts": [0, 0, 1, 0, 0, 0]}, "a win in 3 guesses")


def test_record_game_loss_resets_streak():
    stats = {"played": 4, "wins": 4, "current_streak": 4, "max_streak": 4,
             "guess_counts": [0, 1, 2, 1, 0, 0]}
    check(logic.record_game(stats, False, 6),
          {"played": 5, "wins": 4, "current_streak": 0, "max_streak": 4,
           "guess_counts": [0, 1, 2, 1, 0, 0]}, "a loss after four wins")


def test_record_game_max_streak_only_grows():
    stats = {"played": 9, "wins": 7, "current_streak": 1, "max_streak": 5,
             "guess_counts": [0, 2, 2, 2, 1, 0]}
    got = logic.record_game(stats, True, 6)
    check((got["current_streak"], got["max_streak"]), (2, 5), "(current_streak, max_streak)")
    check(got["guess_counts"], [0, 2, 2, 2, 1, 1], "guess_counts after a win on the 6th guess")


def test_record_game_one_guess():
    got = logic.record_game(logic.new_stats(), True, 1)
    check(got["guess_counts"], [1, 0, 0, 0, 0, 0], "guess_counts after a win on the 1st guess")


def test_record_game_a_season():
    stats = logic.new_stats()
    for won, guesses in [(True, 4), (True, 2), (False, 6), (True, 4), (True, 5), (True, 3)]:
        stats = logic.record_game(stats, won, guesses)
    check(stats, {"played": 6, "wins": 5, "current_streak": 3, "max_streak": 3,
                  "guess_counts": [0, 1, 1, 2, 1, 0]}, "stats after six games")


def test_record_game_does_not_change_input():
    stats = logic.new_stats()
    saved = copy.deepcopy(stats)
    logic.record_game(stats, True, 2)
    check(stats, saved, "the stats passed in, including the guess_counts list inside them")


# --- win_percentage -------------------------------------------------------

def test_win_percentage():
    check(logic.win_percentage({"played": 3, "wins": 2}), 67, "2 wins of 3 games")
    check(logic.win_percentage({"played": 4, "wins": 4}), 100, "4 wins of 4 games")
    check(logic.win_percentage({"played": 7, "wins": 0}), 0, "0 wins of 7 games")


def test_win_percentage_exact_half():
    # 1 of 8 is exactly 12.5%; the docstring says to use round(), which gives 12.
    check(logic.win_percentage({"played": 8, "wins": 1}), 12, "1 win of 8 games (12.5%)")


def test_win_percentage_is_whole_number():
    check(type(logic.win_percentage({"played": 3, "wins": 1})), int, "the type win_percentage returns")


def test_win_percentage_no_games():
    check(logic.win_percentage(logic.new_stats()), 0, "no games played yet")


# --- save_stats / load_stats ----------------------------------------------

def test_save_then_load():
    stats = {"played": 6, "wins": 5, "current_streak": 3, "max_streak": 3,
             "guess_counts": [0, 1, 1, 2, 1, 0]}
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "stats.json")
        logic.save_stats(path, stats)
        check(logic.load_stats(path), stats, "load_stats after save_stats")


def test_save_writes_json():
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "stats.json")
        logic.save_stats(path, logic.new_stats())
        with open(path) as file:
            check(json.load(file), logic.new_stats(), "the file save_stats wrote, read with json.load")


def test_save_overwrites():
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "stats.json")
        logic.save_stats(path, logic.record_game(logic.new_stats(), True, 2))
        logic.save_stats(path, logic.new_stats())
        check(logic.load_stats(path), logic.new_stats(), "load_stats after saving twice")


def test_load_missing_file():
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "never-saved.json")
        check(logic.load_stats(path), logic.new_stats(), "load_stats for a file that doesn't exist")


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
