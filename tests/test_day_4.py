import pytest

from aoc2026.day_4 import find_minimal_instructions

line = "?b?g???"


@pytest.mark.parametrize(
    "line,expected",
    [
        pytest.param("o??v???y", 5),
        pytest.param("??bg?v??", 4),
    ],
)
def test_find_minimal_instructions(line, expected):
    assert find_minimal_instructions(line) == expected

