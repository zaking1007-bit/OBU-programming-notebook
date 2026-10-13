"""Part 1 (in class): Problems 1-4 tests.

Test cases are derived from the Pure Function Examples in PRD.md.
"""

from main import (
    format_name_tag,
    inspect_integer,
    search_report,
    miles_to_kilometers,
    kilometers_to_miles,
)


# ---------------------------------------------------------------------------
# Problem 1: format_name_tag
# ---------------------------------------------------------------------------

def test_format_name_tag_strips_and_capitalizes():
    assert (
        format_name_tag("  ada ", "LOVELACE", "lead engineer")
        == "Name Tag: Ada Lovelace | Role: Lead Engineer | Initials: A.L."
    )


def test_format_name_tag_multi_word_role():
    assert (
        format_name_tag("grace", "  hopper  ", "  rear admiral ")
        == "Name Tag: Grace Hopper | Role: Rear Admiral | Initials: G.H."
    )


def test_format_name_tag_blank_first_name():
    assert (
        format_name_tag("   ", "turing", "mathematician")
        == "Error: First and last name are required."
    )


def test_format_name_tag_blank_last_name():
    assert (
        format_name_tag("alan", "", "mathematician")
        == "Error: First and last name are required."
    )


# ---------------------------------------------------------------------------
# Problem 2: inspect_integer
# ---------------------------------------------------------------------------

def test_inspect_integer_negative_odd():
    assert inspect_integer(-27) == (
        "Value: -27\nSign: Negative\nParity: Odd\nLast Digit: 7\n"
        "Multiple of 3: True\nCubed: -19683"
    )


def test_inspect_integer_zero():
    assert inspect_integer(0) == (
        "Value: 0\nSign: Zero\nParity: Even\nLast Digit: 0\n"
        "Multiple of 3: True\nCubed: 0"
    )


def test_inspect_integer_positive_even():
    assert inspect_integer(40) == (
        "Value: 40\nSign: Positive\nParity: Even\nLast Digit: 0\n"
        "Multiple of 3: False\nCubed: 64000"
    )


def test_inspect_integer_positive_odd():
    assert inspect_integer(15) == (
        "Value: 15\nSign: Positive\nParity: Odd\nLast Digit: 5\n"
        "Multiple of 3: True\nCubed: 3375"
    )


def test_inspect_integer_negative_even():
    assert inspect_integer(-128) == (
        "Value: -128\nSign: Negative\nParity: Even\nLast Digit: 8\n"
        "Multiple of 3: False\nCubed: -2097152"
    )


# ---------------------------------------------------------------------------
# Problem 3: search_report
# ---------------------------------------------------------------------------

def test_search_report_two_matches():
    assert search_report("she sells sea shells by the sea shore", "sea") == (
        "Character Count: 37\nOccurrences: 2\nLast Index: 28\n"
        "Starts With Target: False\n"
        "Highlighted: she sells SEA shells by the SEA shore"
    )


def test_search_report_inside_word():
    assert search_report("banana", "an") == (
        "Character Count: 6\nOccurrences: 2\nLast Index: 3\n"
        "Starts With Target: False\nHighlighted: bANANa"
    )


def test_search_report_starts_with_target():
    assert search_report("data science and data mining", "data") == (
        "Character Count: 28\nOccurrences: 2\nLast Index: 17\n"
        "Starts With Target: True\n"
        "Highlighted: DATA science and DATA mining"
    )


def test_search_report_not_found():
    assert search_report("data science", "java") == (
        "Character Count: 12\nOccurrences: 0\nLast Index: -1\n"
        "Starts With Target: False\nHighlighted: data science"
    )


def test_search_report_empty_target():
    assert search_report("Python", "") == "Error: Search target cannot be empty."


# ---------------------------------------------------------------------------
# Problem 4: miles_to_kilometers / kilometers_to_miles
# ---------------------------------------------------------------------------

def test_miles_to_kilometers_marathon():
    assert miles_to_kilometers(26.2) == 42.16


def test_miles_to_kilometers_one_mile():
    assert miles_to_kilometers(1) == 1.61


def test_miles_to_kilometers_zero():
    assert miles_to_kilometers(0) == 0.0


def test_kilometers_to_miles_10k():
    assert kilometers_to_miles(10) == 6.21


def test_kilometers_to_miles_5k():
    assert kilometers_to_miles(5) == 3.11


def test_kilometers_to_miles_marathon():
    assert kilometers_to_miles(42.195) == 26.22
