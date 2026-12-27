from typing import List

from aoc2026.io import read_input_as_lines, read_input_as_string


def part_1(data: List[str]):
    total = 0
    for line in data:
        total += find_minimal_instructions(line.rstrip("\n"))

    return total

def part_2(line: str):
    return find_minimal_instructions(line)

def fits_period(line: str, i: int) -> bool:
    for k in range(i):
        letters = set(line[k::i]) - {"?"}
        if len(letters) > 1:
            return False
    return True


def find_minimal_instructions(line: str) -> int:
    i = max(1, len(set(line) - {"?"}))
    while not fits_period(line, i):
        i += 1
    return i


def main() -> None:
    lines_data = read_input_as_lines(4)
    print("Part 1:", part_1(lines_data))

    str_data = read_input_as_string(4)
    str_data = str_data.replace("\n", "")
    print("Part 2:", part_2(str_data))

if __name__ == "__main__":
    main()
