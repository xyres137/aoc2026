from collections import Counter
from functools import reduce
from typing import List

from aoc2026.io import read_input_as_lines


def _get_product(input_s: List[tuple[str, int]]) -> int:
    return reduce(lambda x,y : x * y, map(lambda x: int(x[0]), input_s))

def part_1(ord_cn: List[tuple[str, int]]) -> int:
    return _get_product(ord_cn[0:3])

def part_2(ord_cn: List[tuple[str, int]]) -> int:
    return _get_product(ord_cn[-3:])


data = read_input_as_lines(1)

counter = Counter(data)
ord_cn = sorted(counter.items(), key=lambda t: t[1], reverse=True)

print(f"Solution for part 1: {part_1(ord_cn)}")
print(f"Solution for part 2: {part_2(ord_cn)}")





