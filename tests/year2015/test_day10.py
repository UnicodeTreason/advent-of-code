import pytest

from adventofcode.year2015.day10 import part_one, part_two


@pytest.mark.parametrize('test_input, iteration_count, expected', [
    ('1', 1, 2),
    ('11', 1, 2),
    ('21', 1, 4),
    ('1211', 1, 6),
    ('111221', 1, 6),
])
def test_part_one(test_input, iteration_count, expected):
    assert part_one(test_input, iteration_count) == expected


@pytest.mark.parametrize('test_input, iteration_count, expected', [
    ('1', 1, 2),
    ('11', 1, 2),
    ('21', 1, 4),
    ('1211', 1, 6),
    ('111221', 1, 6),
])
def test_part_two(test_input, iteration_count, expected):
    assert part_two(test_input, iteration_count) == expected
