"""Level 4: Advanced Transformations & Text Encoders tests."""

from main import run_length_encode, run_length_decode, to_pig_latin


# ---------------------------------------------------------------------------
# Feature 4.1: run_length_encode / run_length_decode
# ---------------------------------------------------------------------------

def test_run_length_encode_basic():
    assert run_length_encode("aaabbc") == "3a2b1c"


def test_run_length_encode_long_runs():
    assert (
        run_length_encode("WWWWWWBBBWWWWWWWWWWWWBBBWWWWWWWWWWWW")
        == "6W3B12W3B12W"
    )


def test_run_length_decode_basic():
    assert run_length_decode("3a2b1c") == "aaabbc"


def test_run_length_decode_different_chars():
    assert run_length_decode("4x2y1z") == "xxxxyyz"


def test_run_length_round_trip():
    original = "aaabbc"
    assert run_length_decode(run_length_encode(original)) == original


# ---------------------------------------------------------------------------
# Feature 4.2: to_pig_latin
# ---------------------------------------------------------------------------

def test_to_pig_latin_single_vowel_word():
    assert to_pig_latin("apple") == "appleway"


def test_to_pig_latin_sentence():
    assert (
        to_pig_latin("python programming is awesome")
        == "ythonpay ogrammingpray isway awesomeway"
    )


def test_to_pig_latin_consonant_clusters():
    assert to_pig_latin("straw thread") == "awstray eadthray"
