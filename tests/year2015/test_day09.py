import pytest

from adventofcode.year2015.day09 import part_one, part_two


@pytest.mark.parametrize('test_input, expected', [
    (['London to Dublin = 464', 'London to Belfast = 518', 'Dublin to Belfast = 141'], 605),
])
def test_part_one(test_input, expected):
    assert part_one(test_input) == expected


@pytest.mark.parametrize('test_input, expected', [
    (['London to Dublin = 464', 'London to Belfast = 518', 'Dublin to Belfast = 141'], 982),
])
def test_part_two(test_input, expected):
    assert part_two(test_input) == expected
