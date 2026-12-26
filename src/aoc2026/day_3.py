from itertools import product, accumulate
from typing import List

from aoc2026.io import read_input_as_lines

Grid = List[str]
Point = tuple[int, int]


def check_square(data: Grid, top_right: Point, side: int) -> bool:
    N = len(data)
    x, y = top_right

    if x + side >= N or y - side < 0:
        return False

    return (
        data[x][y - side] == '#'
        and data[x + side][y - side] == '#'
        and data[x + side][y] == '#'
    )


def is_rotated_square(data: Grid, top_base: Point, d_step: int, r_step: int) -> bool:
    N = len(data)
    steps = [
        (d_step, r_step),
        (r_step, -d_step),
        (-d_step, -r_step),
        (-r_step, d_step),
    ]

    corners = list(accumulate(steps, lambda p, s: (p[0] + s[0], p[1] + s[1]), initial=top_base))

    if not all(0 <= x < N and 0 <= y < N for x, y in corners):
        return False

    return all(data[x][y] == '#' for x, y in corners)


def part_1(data: Grid) -> int:
    N = len(data)
    squares = set()

    for i, j in product(range(N), range(N)):
        if data[i][j] == '#':
            for side_length in range(1, j + 1):
                if check_square(data, (i, j), side_length):
                    squares.add(((i, j), side_length))

    return len(squares)


def part_2(data: Grid) -> int:
    N = len(data)
    rot_squares = set()

    for i, j in product(range(N), range(N)):
        if data[i][j] == '#':
            for d_step in range(1, N):
                for r_step in range(0, N):
                    if is_rotated_square(data, (i, j), d_step, r_step):
                        rot_squares.add(((i, j), d_step, r_step))

    return len(rot_squares)


def main() -> None:
    data = read_input_as_lines(3)
    print(f"Solution for part 1: {part_1(data)}")
    print(f"Solution for part 2: {part_2(data)}")


if __name__ == "__main__":
    main()
