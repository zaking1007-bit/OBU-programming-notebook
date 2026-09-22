from src.main import main_menu
from src.main import format_greeting
from src.main import inspect_string
from src.main import analyze_substring
from src.main import reverse_string
from src.main import slice_string

def test_main_menu():
    assert main_menu() == "1 Option 001\n2 Option 002\n"

def test_format_greeting():
    result = format_greeting("john", "doe", "captain")
    assert result == "Welcome, Captain John Doe! (Uppercase: CAPTAIN JOHN DOE)"

def test_inspect_string():
    result = inspect_string("")
    expected = (
        "Total Length: 0\n"
        "Length (no spaces): 0\n"
        "First Char: \n"
        "Last Char: \n"
        "Space Count: 0"
    )
    assert result == expected

def test_analyze_substring():
    result = analyze_substring("Python programming is fun", "java")
    expected = (
        "Word Count: 4\n"
        "Occurrences: 0\n"
        "First Index: -1\n"
        "Replaced: Python programming is fun"
    )
    assert result == expected

def test_reverse_string():
    result = reverse_string("Python")
    expected = ("nohtyP")
    assert result == expected

def test_slice_string():
    result = slice_string("ComputerScience", 0,8,1)
    expected = ("Computer")
    assert result == expected
