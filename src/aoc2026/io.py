from pathlib import Path

INPUTS_DIR = Path(__file__).parent / "inputs"


def read_input_as_string(d: int) -> str:
    with open(INPUTS_DIR / f"{d}.txt") as f:
        return f.read()


def read_input_as_lines(d: int) -> list[str]:
    with open(INPUTS_DIR / f"{d}.txt") as f:
        return f.readlines()
