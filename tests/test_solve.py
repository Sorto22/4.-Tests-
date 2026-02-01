from solve_3 import solve
import pytest


@pytest.mark.parametrize("boys, girls, expected", [
    #equal number
    (['Peter', 'Alex', 'John', 'Arthur', 'Richard'],
     ['Kate', 'Liza', 'Kira', 'Emma', 'Trisha'],
     "Alex и Emma, Arthur и Kate, John и Kira, Peter и Liza, Richard и Trisha"),
    # not equal
    (['Mike', 'Bob'], ['Alice'], "Кто-то может остаться без пары!"),
     ([], [], ""),
    #one pair
    (['John'], ['Mary'], "John и Mary"),
])
def test_solve(boys, girls, expected):
    assert solve(boys, girls) == expected