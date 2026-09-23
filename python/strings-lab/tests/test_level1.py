"""Level 1: Basic String Formatting & Info tests."""

from main import format_greeting, inspect_string


# ---------------------------------------------------------------------------
# Feature 1.1: format_greeting
# ---------------------------------------------------------------------------

def test_format_greeting_basic():
    assert (
        format_greeting("  john  ", "doe", "captain")
        == "Welcome, Captain John Doe! (Uppercase: CAPTAIN JOHN DOE)"
    )


def test_format_greeting_title_with_period():
    assert (
        format_greeting("dr.", "smith", "  prof  ")
        == "Welcome, Prof Dr. Smith! (Uppercase: PROF DR. SMITH)"
    )


def test_format_greeting_strips_all_fields():
    assert (
        format_greeting(" alice ", " walker ", " ms ")
        == "Welcome, Ms Alice Walker! (Uppercase: MS ALICE WALKER)"
    )


# ---------------------------------------------------------------------------
# Feature 1.2: inspect_string
# ---------------------------------------------------------------------------

def test_inspect_string_basic():
    assert (
        inspect_string("Hello CIS 1713!")
        == "Total Length: 15\nLength (no spaces): 13\nFirst Char: H\nLast Char: !\nSpace Count: 2"
    )


def test_inspect_string_empty():
    assert (
        inspect_string("")
        == "Total Length: 0\nLength (no spaces): 0\nFirst Char: \nLast Char: \nSpace Count: 0"
    )


def test_inspect_string_no_spaces():
    assert (
        inspect_string("Python")
        == "Total Length: 6\nLength (no spaces): 6\nFirst Char: P\nLast Char: n\nSpace Count: 0"
    )
