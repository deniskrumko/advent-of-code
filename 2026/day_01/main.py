import math
from collections import Counter
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"


def get_common(data: str) -> list[int]:
    """Get sorted list of most common items (from most to least)."""
    return [int(v[0]) for v in Counter(data.splitlines()).most_common()]


def function_1(data: str) -> bool:
    """Get result for puzzle (part 1)."""
    return math.prod(get_common(data)[:3])


def function_2(data: str) -> bool:
    """Get result for puzzle (part 2)."""
    return math.prod(get_common(data)[-3:])


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
