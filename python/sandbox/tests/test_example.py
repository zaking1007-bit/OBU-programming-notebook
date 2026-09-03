from sandbox.example import add


def test_add_returns_the_sum_of_two_positive_integers() -> None:
    assert add(2, 3) == 5


def test_add_handles_negative_integers() -> None:
    assert add(-2, 3) == 1