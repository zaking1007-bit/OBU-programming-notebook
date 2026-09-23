"""Level 3: Validation & Parsing tests."""

from main import is_palindrome, validate_input_format


# ---------------------------------------------------------------------------
# Feature 3.1: is_palindrome
# ---------------------------------------------------------------------------

def test_is_palindrome_with_punctuation_and_case():
    assert is_palindrome("A man, a plan, a canal: Panama!") is True


def test_is_palindrome_with_spaces():
    assert is_palindrome("No lemon, no melon") is True


def test_is_palindrome_false():
    assert is_palindrome("Hello World") is False


# ---------------------------------------------------------------------------
# Feature 3.2: validate_input_format
# ---------------------------------------------------------------------------

def test_validate_input_format_numeric():
    assert (
        validate_input_format("12345")
        == "Alphabetic: False\nNumeric: True\nAlphanumeric: True\nWhitespace: False\nEmail Format: False"
    )


def test_validate_input_format_email():
    assert (
        validate_input_format("student@obu.edu")
        == "Alphabetic: False\nNumeric: False\nAlphanumeric: False\nWhitespace: False\nEmail Format: True"
    )


def test_validate_input_format_alphabetic():
    assert (
        validate_input_format("hello")
        == "Alphabetic: True\nNumeric: False\nAlphanumeric: True\nWhitespace: False\nEmail Format: False"
    )
