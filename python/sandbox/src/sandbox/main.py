"""Run a small sandbox example from the repository root."""

from example import add


def main() -> None:
    """Print the result of a sample calculation."""
    print(f"2 + 3 = {add(2, 3)}")


if __name__ == "__main__":
    main()