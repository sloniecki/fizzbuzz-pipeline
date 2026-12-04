import pytest

from src.fizzbuzz import fizzbuzz


@pytest.mark.parametrize(
    "number, expected",
    [
        # Ordinary numbers
        (1, "1"),
        (2, "2"),
        (14, "14"),
        (16, "16"),
        (98, "98"),

        # Multiples of three
        (3, "Fizz"),
        (6, "Fizz"),
        (33, "Fizz"),
        (99, "Fizz"),

        # Multiples of five
        (5, "Buzz"),
        (10, "Buzz"),
        (50, "Buzz"),
        (100, "Buzz"),

        # Multiples of both
        (15, "FizzBuzz"),
        (30, "FizzBuzz"),
        (90, "FizzBuzz"),
    ],
)
def test_fizzbuzz(number: int, expected: str) -> None:
    assert fizzbuzz(number) == expected