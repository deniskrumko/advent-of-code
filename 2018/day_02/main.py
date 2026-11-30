from collections import Counter
from functools import reduce
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"


def function_1(data: str) -> int:
    """Get the checksum of the box IDs."""
    results = {2: 0, 3: 0}

    for value in data.splitlines():
        counter = Counter(value.strip())
        for key in results:
            results[key] += key in counter.values()

    return results[2] * results[3]


def function_2(data: str) -> str:
    """Get the common characters of the two box IDs that differ by one character."""
    box_ids = data.splitlines()
    for a in box_ids:
        for b in box_ids:
            if a != b and check_difference(a, b):
                return "".join(x for x, y in zip(a, b, strict=False) if x == y)

    raise ValueError("No box IDs differ by exactly one character")


def check_difference(a: str, b: str) -> bool:
    """Check whether two box IDs differ by one character."""
    return reduce(lambda x, y: x + (y[0] != y[1]), zip(a, b, strict=False), 0) == 1


if __name__ == "__main__":
    input_data = INPUT_FILE.read_text()
    print(f"Your result (1): {function_1(input_data)}")  # noqa: T201
    print(f"Your result (2): {function_2(input_data)}")  # noqa: T201
