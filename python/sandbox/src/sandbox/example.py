"""Example functions for practicing test-driven development."""

def print_menu():
    print("1 - Print Name")
    print("2 - Print Major")
    print("3 - Exit")

def add(first_number: int, second_number: int) -> int:
    """Return the sum of two integers."""
    return first_number + second_number