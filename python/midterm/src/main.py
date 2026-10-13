"""CIS 1703 - Midterm Exam (Form A): Strings & Arithmetic.

Every function in this file is a pure function: it takes parameters and
returns a value. No function may call input() or print(), and there is no
interactive menu. All functions are graded by the pytest suite in tests/.

Part 1 (in class): Problems 1-4.
Part 2 (take-home): Problems 5-8.
"""

import math


# The letters on phone keys 2 through 9, in order (Problem 7).
KEYPAD = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")

# Kilometers in one mile (Problem 4).
KM_PER_MILE = 1.609344


# ---------------------------------------------------------------------------
# Part 1 (in class): Problems 1-4
# ---------------------------------------------------------------------------

def format_name_tag(first, last, role):
    """Build a cleaned, formatted name tag string.

    Args:
        first (str): First name (may contain extra whitespace or odd casing).
        last (str): Last name (may contain extra whitespace or odd casing).
        role (str): Job title or role (may be several words).

    Returns:
        str: A one-line name tag, or an error message if the first or last
        name is blank.
    """
    # TODO: implement per PRD Problem 1
    raise NotImplementedError


def inspect_integer(num):
    """Return a multi-line summary of an integer's properties.

    Args:
        num (int): The integer to inspect.

    Returns:
        str: Multi-line string reporting value, sign, parity, last digit,
        whether it is a multiple of 3, and its cube.
    """
    # TODO: implement per PRD Problem 2
    raise NotImplementedError


def search_report(text, target):
    """Report where and how often target appears in text.

    Args:
        text (str): The text to search.
        target (str): The substring to look for (case-sensitive).

    Returns:
        str: Multi-line report of character count, occurrences, last index,
        whether text starts with target, and text with every occurrence of
        target uppercased; or an error message if target is empty.
    """
    # TODO: implement per PRD Problem 3
    raise NotImplementedError


def miles_to_kilometers(miles):
    """Convert miles to kilometers.

    Args:
        miles (int | float): Distance in miles.

    Returns:
        float: Distance in kilometers, rounded to 2 decimals.
    """
    # TODO: implement per PRD Problem 4
    raise NotImplementedError


def kilometers_to_miles(km):
    """Convert kilometers to miles.

    Args:
        km (int | float): Distance in kilometers.

    Returns:
        float: Distance in miles, rounded to 2 decimals.
    """
    # TODO: implement per PRD Problem 4
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Part 2 (take-home): Problems 5-8
# ---------------------------------------------------------------------------

def is_anagram(text1, text2):
    """Return True if two phrases are anagrams, ignoring case and punctuation.

    Args:
        text1 (str): The first phrase.
        text2 (str): The second phrase.

    Returns:
        bool: True if the letters and digits of text1 can be rearranged to
        form those of text2; False otherwise (including when either phrase
        has no letters or digits).
    """
    # TODO: implement per PRD Problem 5
    raise NotImplementedError


def split_bill(subtotal, tip_percent, people):
    """Compute tip, total, and each person's share of a restaurant bill.

    Args:
        subtotal (int | float): The bill before tip, in dollars.
        tip_percent (int | float): The tip as a percentage (e.g. 20 for 20%).
        people (int): How many people are splitting the bill.

    Returns:
        str: Multi-line summary with money shown to 2 decimals and the
        per-person share rounded up to a whole dollar, or an error message
        if people is less than 1.
    """
    # TODO: implement per PRD Problem 6
    raise NotImplementedError


def encode_multitap(text):
    """Encode text as phone-keypad multi-tap presses.

    Args:
        text (str): Words made of letters, separated by spaces.

    Returns:
        str: One group of key presses per letter, separated by spaces, with
        a "0" group between words (e.g. "Hi there" ->
        "44 444 0 8 44 33 777 33").
    """
    # TODO: implement per PRD Problem 7
    raise NotImplementedError


def decode_multitap(code):
    """Reverse encode_multitap: turn each group of key presses into a letter.

    Args:
        code (str): Groups of key presses separated by spaces, with "0"
            between words.

    Returns:
        str: The decoded lowercase words separated by single spaces, or an
        error message if any group is not a valid run of key presses.
    """
    # TODO: implement per PRD Problem 7
    raise NotImplementedError


def triangle_report(a, b, c):
    """Describe the triangle with side lengths a, b, and c.

    Args:
        a (int): Length of the first side.
        b (int): Length of the second side.
        c (int): Length of the third side.

    Returns:
        str: Multi-line report of the sides, perimeter, area (Heron's
        formula, two decimal places), type (Equilateral, Isosceles, or
        Scalene), and whether it is a right triangle; or an error message
        if a side is not positive or the sides cannot form a triangle.
    """
    # TODO: implement per PRD Problem 8
    raise NotImplementedError
