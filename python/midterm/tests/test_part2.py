"""Part 2 (take-home): Problems 5-8 tests.

Test cases are derived from the Pure Function Examples in PRD.md.
"""

from main import (
    is_anagram,
    split_bill,
    encode_multitap,
    decode_multitap,
    triangle_report,
)


# ---------------------------------------------------------------------------
# Problem 5: is_anagram
# ---------------------------------------------------------------------------

def test_is_anagram_simple():
    assert is_anagram("Listen", "Silent") is True


def test_is_anagram_ignores_spaces_and_punctuation():
    assert is_anagram("Dormitory", "Dirty room!") is True


def test_is_anagram_phrases():
    assert is_anagram("The eyes", "They see") is True


def test_is_anagram_different_letters():
    assert is_anagram("Hello", "World") is False


def test_is_anagram_same_length_different_counts():
    assert is_anagram("aab", "abb") is False


def test_is_anagram_different_lengths():
    assert is_anagram("abc", "abcd") is False


def test_is_anagram_empty():
    assert is_anagram("", "") is False


# ---------------------------------------------------------------------------
# Problem 6: split_bill
# ---------------------------------------------------------------------------

def test_split_bill_rounds_up_share():
    assert split_bill(85.50, 20, 4) == (
        "Subtotal: $85.50\nTip (20%): $17.10\nTotal: $102.60\n"
        "Per Person: $25.65\nPer Person (rounded up): $26"
    )


def test_split_bill_even_split():
    assert split_bill(60, 15, 3) == (
        "Subtotal: $60.00\nTip (15%): $9.00\nTotal: $69.00\n"
        "Per Person: $23.00\nPer Person (rounded up): $23"
    )


def test_split_bill_repeating_decimal():
    assert split_bill(100, 18, 3) == (
        "Subtotal: $100.00\nTip (18%): $18.00\nTotal: $118.00\n"
        "Per Person: $39.33\nPer Person (rounded up): $40"
    )


def test_split_bill_no_tip_one_person():
    assert split_bill(42, 0, 1) == (
        "Subtotal: $42.00\nTip (0%): $0.00\nTotal: $42.00\n"
        "Per Person: $42.00\nPer Person (rounded up): $42"
    )


def test_split_bill_zero_people():
    assert split_bill(50, 20, 0) == "Error: Number of people must be at least 1."


# ---------------------------------------------------------------------------
# Problem 7: encode_multitap / decode_multitap
# ---------------------------------------------------------------------------

def test_encode_multitap_one_word():
    assert encode_multitap("hi") == "44 444"


def test_encode_multitap_two_words_mixed_case():
    assert encode_multitap("Hi there") == "44 444 0 8 44 33 777 33"


def test_encode_multitap_extra_spaces():
    assert encode_multitap("  go   team ") == "4 666 0 8 33 2 6"


def test_encode_multitap_four_letter_keys():
    assert encode_multitap("SZ") == "7777 9999"


def test_encode_multitap_empty():
    assert encode_multitap("") == ""


def test_decode_multitap_two_words():
    assert decode_multitap("44 444 0 8 44 33 777 33") == "hi there"


def test_decode_multitap_four_letter_key():
    assert decode_multitap("9999 2 7") == "zap"


def test_decode_multitap_too_many_presses():
    assert decode_multitap("444 4444") == "Error: Invalid code."


def test_decode_multitap_mixed_digits():
    assert decode_multitap("44 43") == "Error: Invalid code."


def test_decode_multitap_key_without_letters():
    assert decode_multitap("2 11") == "Error: Invalid code."


def test_decode_multitap_not_a_number():
    assert decode_multitap("44 x") == "Error: Invalid code."


def test_decode_multitap_empty():
    assert decode_multitap("") == ""


def test_multitap_round_trip():
    assert decode_multitap(encode_multitap("Python is FUN")) == "python is fun"


# ---------------------------------------------------------------------------
# Problem 8: triangle_report
# ---------------------------------------------------------------------------

def test_triangle_report_right_scalene():
    assert triangle_report(3, 4, 5) == (
        "Sides: 3, 4, 5\nPerimeter: 12\nArea: 6.00\nType: Scalene\n"
        "Right Triangle: Yes"
    )


def test_triangle_report_right_longest_side_first():
    assert triangle_report(13, 5, 12) == (
        "Sides: 13, 5, 12\nPerimeter: 30\nArea: 30.00\nType: Scalene\n"
        "Right Triangle: Yes"
    )


def test_triangle_report_equilateral():
    assert triangle_report(5, 5, 5) == (
        "Sides: 5, 5, 5\nPerimeter: 15\nArea: 10.83\nType: Equilateral\n"
        "Right Triangle: No"
    )


def test_triangle_report_isosceles():
    assert triangle_report(5, 8, 5) == (
        "Sides: 5, 8, 5\nPerimeter: 18\nArea: 12.00\nType: Isosceles\n"
        "Right Triangle: No"
    )


def test_triangle_report_scalene_not_right():
    assert triangle_report(2, 3, 4) == (
        "Sides: 2, 3, 4\nPerimeter: 9\nArea: 2.90\nType: Scalene\n"
        "Right Triangle: No"
    )


def test_triangle_report_sides_too_short():
    assert triangle_report(1, 2, 3) == "Error: These sides cannot form a triangle."


def test_triangle_report_zero_side():
    assert triangle_report(0, 4, 5) == "Error: Sides must be positive."


def test_triangle_report_negative_side():
    assert triangle_report(3, -4, 5) == "Error: Sides must be positive."
