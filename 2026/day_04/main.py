from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"


def get_result_price(data: str) -> int:
    """Calculate result price for full barcode."""
    return sum(calc_shortest_price(line) for line in data.strip().splitlines())


def calc_shortest_price(code: str) -> int:
    """Find shortest possible code length."""
    code_len = len(code)
    for part_len in range(1, code_len):
        parts = [code[i : i + part_len] for i in range(0, code_len, part_len)]
        if can_be_merged(parts):
            return part_len

    return code_len


def can_be_merged(parts: list[str]) -> bool:
    """Check if all parts can be merged to one whole part."""
    for i in range(len(parts[0])):
        if len({part[i] for part in parts if i < len(part)} - {"?"}) > 1:
            return False

    return True


def function_1(data: str) -> int:
    """Get result for puzzle (part 1)."""
    return get_result_price(data)


def function_2(data: str) -> int:
    """Get result for puzzle (part 2)."""
    return function_1(data.replace("\n", ""))


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
