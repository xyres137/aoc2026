import re
from collections.abc import Callable
from dataclasses import dataclass
from collections import deque


@dataclass(frozen=True)
class Sub:
    old: str
    new: str


@dataclass(frozen=True)
class Mul:
    factor: int


@dataclass(frozen=True)
class Div:
    divisor: int


@dataclass(frozen=True)
class Append:
    digits: str


@dataclass(frozen=True)
class Bksp:
    pass


@dataclass(frozen=True)
class Oct:
    pass


type Op = Sub | Mul | Div | Append | Bksp | Oct

_PARSERS: dict[str, Callable[..., Op]] = {
    r"(\d+)->(\d+)": Sub,
    r"\*(\d+)": lambda n: Mul(int(n)),
    r"/(\d+)": lambda n: Div(int(n)),
    r"(\d+)": Append,
    r"bksp": Bksp,
    r"oct": Oct,
}


def parse_op(token: str) -> Op:
    for rgx, make_op in _PARSERS.items():
        if m := re.fullmatch(rgx, token):
            return make_op(*m.groups())
    raise ValueError(f"Unknown op: {token!r}")


def apply_op(state: int, op: Op) -> int:
    match op:
        case Sub(old, new):
            return int(str(state).replace(old, new))
        case Mul(factor):
            return state * factor
        case Div(divisor):
            return state // divisor
        case Append(digits):
            return int(f"{state}{digits}")
        case Bksp():
            return state // 10
        case Oct():
            return int(f"{state:o}")

data = "[0->7] [*7] [1->9] [*6] [1] [6] [/3] [bksp] [oct]"
ops = [parse_op(token) for token in re.findall(r"\[([^]]+)]", data)]

def part_1() -> int:
    MAX_DEPTH = 3

    queue = deque([(0, 0)])
    visited = {0}

    while queue:
        state, depth = queue.popleft()
        if depth == MAX_DEPTH:
            continue

        for op in ops:
            new_state = apply_op(state, op)
            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, depth + 1))

    return sum(visited)


def part_2() -> int:
    queue = deque([0])
    visited = {0}

    while queue:
        state = queue.popleft()
        for op in ops:
            new_state = apply_op(state, op)

            if new_state not in visited and len(str(new_state)) <= 4:
                visited.add(new_state)
                queue.append(new_state)

    return sum(visited)

print(f"Part 1: {part_1()}")
print(f"Part 2: {part_2()}")