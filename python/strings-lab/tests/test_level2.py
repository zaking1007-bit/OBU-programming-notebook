"""Level 2: Search, Slice & Count tests."""

from main import analyze_substring, reverse_string, slice_string


# ---------------------------------------------------------------------------
# Feature 2.1: analyze_substring
# ---------------------------------------------------------------------------

def test_analyze_substring_found():
    assert (
        analyze_substring("the quick brown fox jumps over the lazy dog", "the")
        == "Word Count: 9\nOccurrences: 2\nFirst Index: 0\nReplaced: [TARGET] quick brown fox jumps over [TARGET] lazy dog"
    )


def test_analyze_substring_not_found():
    assert (
        analyze_substring("Python programming is fun", "java")
        == "Word Count: 4\nOccurrences: 0\nFirst Index: -1\nReplaced: Python programming is fun"
    )


def test_analyze_substring_single_occurrence():
    assert (
        analyze_substring("hello world", "world")
        == "Word Count: 2\nOccurrences: 1\nFirst Index: 6\nReplaced: hello [TARGET]"
    )


# ---------------------------------------------------------------------------
# Feature 2.2: reverse_string / slice_string
# ---------------------------------------------------------------------------

def test_reverse_string_basic():
    assert reverse_string("Python") == "nohtyP"


def test_reverse_string_empty():
    assert reverse_string("") == ""


def test_slice_string_basic_range():
    assert slice_string("ComputerScience", 0, 8, 1) == "Computer"


def test_slice_string_with_step():
    assert slice_string("ComputerScience", 0, 15, 2) == "CmuteScne"
