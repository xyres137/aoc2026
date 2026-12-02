def read_input_as_string(d: int) -> str:
    with open(f"inputs/{d}.txt") as f:
        return f.read()


def read_input_as_lines(d: int) -> list[str]:
    with open(f"inputs/{d}.txt") as f:
        return f.readlines()
