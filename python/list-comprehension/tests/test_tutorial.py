"""Self-check tests for the List Comprehensions Tutorial.

Run them with `pytest`, or one part at a time with `pytest -k part1`
(part2, part3, ...). Every task is checked twice: the loop version and
the comprehension version must give the same, correct result. A last
group of checks makes sure each version really uses the technique it
practices.
"""

import ast
import inspect

import pytest

from tutorial import (
    squares_loop, squares,
    shout_loop, shout,
    evens_loop, evens,
    long_words_loop, long_words,
    initials_loop, initials,
    positive_doubles_loop, positive_doubles,
    pass_fail_loop, pass_fail,
    cap_at_100_loop, cap_at_100,
    all_pairs_loop, all_pairs,
    flatten_loop, flatten,
    times_table_loop, times_table,
    word_lengths_loop, word_lengths,
    first_letters_loop, first_letters,
    numbered_loop, numbered,
)


# Each row: (part, loop version, comprehension version, arguments, expected result)
CASES = [
    ("part1", squares_loop, squares, (4,), [1, 4, 9, 16]),
    ("part1", squares_loop, squares, (1,), [1]),
    ("part1", squares_loop, squares, (0,), []),
    ("part1", shout_loop, shout, (["hi", "go"],), ["HI!", "GO!"]),
    ("part1", shout_loop, shout, ([],), []),
    ("part2", evens_loop, evens, ([3, 8, 5, 12, 0],), [8, 12, 0]),
    ("part2", evens_loop, evens, ([-4, -3, 7],), [-4]),
    ("part2", evens_loop, evens, ([1, 3, 5],), []),
    ("part2", long_words_loop, long_words, (["a", "tree", "is", "green"], 4), ["tree", "green"]),
    ("part2", long_words_loop, long_words, (["ok", "no"], 3), []),
    ("part2", long_words_loop, long_words, (["ok", "no"], 0), ["ok", "no"]),
    ("part3", initials_loop, initials, (["ada", "  grace", "", "alan"],), ["A", "G", "A"]),
    ("part3", initials_loop, initials, (["   ", ""],), []),
    ("part3", positive_doubles_loop, positive_doubles, ([4, -1, 0, 2.5],), [8, 5.0]),
    ("part3", positive_doubles_loop, positive_doubles, ([-2, 0],), []),
    ("part4", pass_fail_loop, pass_fail, ([75, 59, 60],), ["pass", "fail", "pass"]),
    ("part4", pass_fail_loop, pass_fail, ([],), []),
    ("part4", cap_at_100_loop, cap_at_100, ([95, 104, 100, 87],), [95, 100, 100, 87]),
    ("part4", cap_at_100_loop, cap_at_100, ([100.5, 99.5],), [100, 99.5]),
    ("part5", all_pairs_loop, all_pairs, (["red", "blue"], ["S", "M"]),
     [("red", "S"), ("red", "M"), ("blue", "S"), ("blue", "M")]),
    ("part5", all_pairs_loop, all_pairs, (["red"], []), []),
    ("part5", flatten_loop, flatten, ([[1, 2], [3], [], [4, 5]],), [1, 2, 3, 4, 5]),
    ("part5", flatten_loop, flatten, ([],), []),
    ("part5", times_table_loop, times_table, (3,), [[1, 2, 3], [2, 4, 6], [3, 6, 9]]),
    ("part5", times_table_loop, times_table, (1,), [[1]]),
    ("part5", times_table_loop, times_table, (0,), []),
    ("part5", word_lengths_loop, word_lengths, (["owl", "eagle"],), {"owl": 3, "eagle": 5}),
    ("part5", word_lengths_loop, word_lengths, (["hi", "hi"],), {"hi": 2}),
    ("part5", first_letters_loop, first_letters, (["Apple", "avocado", "Banana", ""],), {"a", "b"}),
    ("part5", first_letters_loop, first_letters, ([],), set()),
    ("part5", numbered_loop, numbered, (["wake up", "code"],), ["1. wake up", "2. code"]),
    ("part5", numbered_loop, numbered, ([],), []),
]


def case_id(case):
    part, loop_func, comp_func, args, expected = case
    return f"{part}-{comp_func.__name__}-{args!r}"


@pytest.mark.parametrize("case", CASES, ids=[case_id(case) for case in CASES])
def test_loop_version(case):
    part, loop_func, comp_func, args, expected = case
    assert loop_func(*args) == expected


@pytest.mark.parametrize("case", CASES, ids=[case_id(case) for case in CASES])
def test_comprehension_version(case):
    part, loop_func, comp_func, args, expected = case
    assert comp_func(*args) == expected


def test_part5_times_table_rows_are_separate_lists():
    """Changing one row must not change the others."""
    table = times_table(3)
    table[0][0] = 99
    assert table[1][0] == 2


# ---------------------------------------------------------------------------
# Technique checks: does each version use the tool it is practicing?
# ---------------------------------------------------------------------------

COMPREHENSIONS = (ast.ListComp, ast.DictComp, ast.SetComp, ast.GeneratorExp)


def _tree(func):
    return ast.parse(inspect.getsource(func))


def _nodes(func, kinds):
    return [node for node in ast.walk(_tree(func)) if isinstance(node, kinds)]


def _has_loop_statement(func):
    return bool(_nodes(func, (ast.For, ast.While)))


# (part, function, the kind of comprehension it must contain)
COMP_VERSIONS = [
    ("part1", squares, ast.ListComp), ("part1", shout, ast.ListComp),
    ("part2", evens, ast.ListComp), ("part2", long_words, ast.ListComp),
    ("part3", initials, ast.ListComp),
    ("part4", pass_fail, ast.ListComp), ("part4", cap_at_100, ast.ListComp),
    ("part5", all_pairs, ast.ListComp), ("part5", flatten, ast.ListComp),
    ("part5", times_table, ast.ListComp), ("part5", word_lengths, ast.DictComp),
    ("part5", first_letters, ast.SetComp), ("part5", numbered, ast.ListComp),
]


@pytest.mark.parametrize("part, func, kind", COMP_VERSIONS,
                         ids=[f"{p}-{f.__name__}" for p, f, k in COMP_VERSIONS])
def test_comprehension_version_has_no_loop_statement(part, func, kind):
    assert _nodes(func, kind), f"{func.__name__} should use a {kind.__name__}"
    assert not _has_loop_statement(func), f"{func.__name__} should not need a for or while statement"


def test_part2_filters_use_an_if_clause():
    for func in (evens, long_words):
        comps = _nodes(func, ast.ListComp)
        assert any(gen.ifs for comp in comps for gen in comp.generators), (
            f"{func.__name__} should filter with an if at the end of the comprehension"
        )


def test_part4_uses_a_conditional_expression():
    for func in (pass_fail, cap_at_100):
        assert _nodes(func, ast.IfExp), f"{func.__name__} should use value_if_true if condition else value_if_false"


def test_part5_all_pairs_and_flatten_use_two_for_clauses():
    for func in (all_pairs, flatten):
        comps = _nodes(func, ast.ListComp)
        assert any(len(comp.generators) == 2 for comp in comps), f"{func.__name__} should have two for clauses"


def test_part5_times_table_is_nested():
    outer = _nodes(times_table, ast.ListComp)
    assert any(isinstance(comp.elt, ast.ListComp) for comp in outer), (
        "times_table should put one list comprehension inside another"
    )


def test_part3_positive_doubles_loop_uses_a_loop_and_no_comprehension():
    assert _has_loop_statement(positive_doubles_loop), "positive_doubles_loop should use a for loop"
    assert not _nodes(positive_doubles_loop, COMPREHENSIONS), "positive_doubles_loop should not use a comprehension"

