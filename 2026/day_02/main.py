from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"
WAYPOINTS = "roygbv"
SIZE = len(WAYPOINTS)
START = WAYPOINTS[0]


def get_distance(src: str, dst: str) -> int:
    """Get distance between points."""
    return ((WAYPOINTS.index(dst) - WAYPOINTS.index(src)) % SIZE) or SIZE


def rearrange(program: str) -> str:
    """Rearrange program by max weights."""
    weights = {w: get_distance(START, w) for w in WAYPOINTS}
    return "".join(sorted(program, key=lambda x: weights[x], reverse=True))


def function_1(program: str, cur: str = START, total: int = 0) -> int:
    """Get result for puzzle (part 1)."""
    for p in program:
        total += get_distance(cur, p)
        cur = p
    return total


def function_2(program: str) -> int:
    """Get result for puzzle (part 2)."""
    return function_1(rearrange(program))


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read().strip()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
