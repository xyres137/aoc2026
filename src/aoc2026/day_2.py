from collections import Counter

from aoc2026.io import read_input_as_string

program = read_input_as_string(2)

waypoints = "roygbv"
c_idx = {w: i for i, w in enumerate(waypoints)}


def transition(current: str, target: str) -> int:
    if target == current:
        return 6
    else:
        return (c_idx[target] - c_idx[current]) % 6


def part_1(p: str) -> int:
    current = "r"
    total_cost = 0

    for instruction in p:
        transition_cost = transition(current, instruction)
        total_cost += transition_cost
        current = instruction

    return total_cost


def part_2(p: str) -> int:
    current = "r"
    total_cost = 0

    counter = Counter(p)
    while counter:
        M = -1
        p = None
        for k in counter.keys():
            tc = transition(current, k)
            if tc > M:
                M = tc
                p = k

        total_cost += M
        current = p

        if counter[p] == 1:
            counter.pop(p)
        else:
            counter[p] -= 1

    return total_cost


print(f"Solution for part 1: {part_1(program)}")
print(f"Solution for part 2: {part_2(program)}")
