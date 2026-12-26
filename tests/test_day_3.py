import pytest

from aoc2026.day_3 import is_rotated_square

tilted = [
    "....#..",
    ".......",
    "#......",
    ".......",
    "......#",
    ".......",
    "..#....",
]

upright = [
    "#.#",
    "...",
    "#.#",
]

full = [
    "###",
    "###",
    "###",
]


@pytest.mark.parametrize(
    "data, top_base, d_step, r_step, expected",
    [
        pytest.param(tilted, (0, 4), 4, 2, True, id="tilted"),
        pytest.param(tilted, (6, 2), -4, -2, True, id="tilted-from-bottom"),
        pytest.param(tilted, (0, 4), 4, 1, False, id="tilted-wrong-step"),
        pytest.param(upright, (0, 0), 0, 2, True, id="upright"),
        pytest.param(upright, (0, 0), 0, 1, False, id="upright-wrong-side"),
        pytest.param(tilted, (0, 4), 4, 3, False, id="off-right-edge"),
        pytest.param(full, (0, 0), 1, 0, False, id="off-left-edge"),
        pytest.param(full, (1, 1), -2, 0, False, id="off-top-edge"),
        pytest.param(full, (2, 2), 1, 0, False, id="off-bottom-edge"),
    ],
)
def test_is_rotated_square(data, top_base, d_step, r_step, expected):
    assert is_rotated_square(data, top_base, d_step, r_step) == expected
