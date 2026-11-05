"""Self-check tests for the join() Method Tutorial.

Run them with `pytest`, or one part at a time with `pytest -k part1`
(part2, part3, ...). Every task is checked twice: the loop version and
the join() version must give the same, correct result. A last group of
checks makes sure each version really uses the technique it practices.
"""

import ast
import inspect

import pytest

from tutorial import (
    sentence_loop, sentence,
    comma_list_loop, comma_list,
    spell_out_loop, spell_out,
    glue_loop, glue,
    as_lines_loop, as_lines,
    join_numbers_loop, join_numbers,
    clean_spaces_loop, clean_spaces,
    reverse_words_loop, reverse_words,
    and_list_loop, and_list,
)


# Each row: (part, loop version, join version, arguments, expected result)
CASES = [
    ("part1", sentence_loop, sentence, (["Python", "is", "fun"],), "Python is fun"),
    ("part1", sentence_loop, sentence, (["Hello"],), "Hello"),
    ("part1", sentence_loop, sentence, ([],), ""),
    ("part1", sentence_loop, sentence, (["", "x"],), " x"),
    ("part1", sentence_loop, sentence, (["a", "", "b"],), "a  b"),
    ("part1", sentence_loop, sentence, (["a", ""],), "a "),
    ("part2", comma_list_loop, comma_list, (["red", "green", "blue"],), "red, green, blue"),
    ("part2", comma_list_loop, comma_list, (["solo"],), "solo"),
    ("part2", comma_list_loop, comma_list, ([],), ""),
    ("part2", comma_list_loop, comma_list, (["", "a"],), ", a"),
    ("part2", spell_out_loop, spell_out, ("cat",), "c-a-t"),
    ("part2", spell_out_loop, spell_out, ("a",), "a"),
    ("part2", spell_out_loop, spell_out, ("",), ""),
    ("part2", glue_loop, glue, (["sun", "flower"],), "sunflower"),
    ("part2", glue_loop, glue, (["b", "a", "n", "a", "n", "a"],), "banana"),
    ("part2", glue_loop, glue, ([],), ""),
    ("part3", as_lines_loop, as_lines, (["eggs", "milk", "bread"],), "eggs\nmilk\nbread"),
    ("part3", as_lines_loop, as_lines, (["only"],), "only"),
    ("part3", as_lines_loop, as_lines, ([],), ""),
    ("part3", as_lines_loop, as_lines, (["", "x"],), "\nx"),
    ("part3", as_lines_loop, as_lines, (["x", "", "y"],), "x\n\ny"),
    ("part3", as_lines_loop, as_lines, (["x", ""],), "x\n"),
    ("part4", join_numbers_loop, join_numbers, ([3, 14, 15], " + "), "3 + 14 + 15"),
    ("part4", join_numbers_loop, join_numbers, ([2.5, -1, 0], ", "), "2.5, -1, 0"),
    ("part4", join_numbers_loop, join_numbers, ([7], "-"), "7"),
    ("part4", join_numbers_loop, join_numbers, ([], ", "), ""),
    ("part5", clean_spaces_loop, clean_spaces, ("  too   many    spaces ",), "too many spaces"),
    ("part5", clean_spaces_loop, clean_spaces, ("tidy",), "tidy"),
    ("part5", clean_spaces_loop, clean_spaces, ("     ",), ""),
    ("part5", clean_spaces_loop, clean_spaces, ("tabs\tand\nnewlines",), "tabs and newlines"),
    ("part5", reverse_words_loop, reverse_words, ("one two three",), "three two one"),
    ("part5", reverse_words_loop, reverse_words, ("  spaced   out  ",), "out spaced"),
    ("part5", reverse_words_loop, reverse_words, ("",), ""),
    ("part5", and_list_loop, and_list, (["ham", "eggs", "toast"],), "ham, eggs and toast"),
    ("part5", and_list_loop, and_list, (["salt", "pepper"],), "salt and pepper"),
    ("part5", and_list_loop, and_list, (["water"],), "water"),
    ("part5", and_list_loop, and_list, ([],), ""),
    ("part5", and_list_loop, and_list, (["a", "b", "c", "d"],), "a, b, c and d"),
]


def case_id(case):
    part, loop_func, join_func, args, expected = case
    return f"{part}-{join_func.__name__}-{args!r}"


@pytest.mark.parametrize("case", CASES, ids=[case_id(case) for case in CASES])
def test_loop_version(case):
    part, loop_func, join_func, args, expected = case
    assert loop_func(*args) == expected


@pytest.mark.parametrize("case", CASES, ids=[case_id(case) for case in CASES])
def test_join_version(case):
    part, loop_func, join_func, args, expected = case
    assert join_func(*args) == expected


def test_part1_join_needs_strings():
    """join() refuses numbers; that is why Part 4 converts them first."""
    with pytest.raises(TypeError):
        " ".join([1, 2, 3])


# ---------------------------------------------------------------------------
# Technique checks: does each version use the tool it is practicing?
# ---------------------------------------------------------------------------

def _tree(func):
    return ast.parse(inspect.getsource(func))


def _calls_join(func):
    return any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "join"
        for node in ast.walk(_tree(func))
    )


def _has_loop(func):
    return any(isinstance(node, (ast.For, ast.While)) for node in ast.walk(_tree(func)))


# join() versions written without any loop
JOIN_ONLY = [
    ("part1", sentence), ("part2", comma_list), ("part2", spell_out), ("part2", glue),
    ("part5", clean_spaces), ("part5", reverse_words), ("part5", and_list),
]


@pytest.mark.parametrize("part, func", JOIN_ONLY, ids=[f"{p}-{f.__name__}" for p, f in JOIN_ONLY])
def test_join_version_uses_join_and_no_loop(part, func):
    assert _calls_join(func), f"{func.__name__} should call .join()"
    assert not _has_loop(func), f"{func.__name__} should not need a for or while loop"


def test_part3_as_lines_loop_uses_a_loop_and_no_join():
    assert _has_loop(as_lines_loop), "as_lines_loop should use a for loop"
    assert not _calls_join(as_lines_loop), "as_lines_loop should not call .join()"


def test_part4_join_numbers_uses_join():
    assert _calls_join(join_numbers), "join_numbers should call .join()"

