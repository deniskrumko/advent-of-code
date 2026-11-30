from itertools import cycle
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"


def function_1(data: str) -> int:
    """Get the sum of all frequency changes."""
    return sum(int(value) for value in data.splitlines())


def function_2(data: str) -> int | None:
    """Get the first frequency reached twice."""
    current = 0
    items = {current}

    for value in cycle(data.splitlines()):
        current += int(value)
        if current in items:
            return current

        items.add(current)

    return None


if __name__ == "__main__":
    input_data = INPUT_FILE.read_text()
    print(f"Your result (1): {function_1(input_data)}")  # noqa: T201
    print(f"Your result (2): {function_2(input_data)}")  # noqa: T201
