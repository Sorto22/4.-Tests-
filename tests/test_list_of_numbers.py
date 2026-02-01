from list_1 import list_of_numbers
import pytest


@pytest.mark.parametrize("number,expected", [
    (-1,[]),
    (0, []),
    (1, [1]),
    (5, [1, 2, 3, 4, 5]),
    (10, list(range(1, 11)))
])
def test_list_of_numbers(number, expected):
    assert list_of_numbers(number) == expected
