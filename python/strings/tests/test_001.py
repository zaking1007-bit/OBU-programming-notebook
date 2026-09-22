from main import main_menu
from main import format_greeting
from main import inspect_string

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