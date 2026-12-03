from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"


def count_squares(input: str, with_rotation: bool = False) -> int:
    """Count squares in the forest."""
    forest: list[list[int]] = [
        [1 if x == "#" else 0 for x in line] for line in input.strip("\n").splitlines()
    ]
    total, w, h = 0, len(forest[0]), len(forest)
    for y in range(h - 1):
        for x in range(w - 1):
            if not forest[y][x]:
                continue

            for _y in range(y, h if with_rotation else y + 1):
                for _x in range(x + 1, w):
                    if (x == _x and y == _y) or not forest[_y][_x]:
                        continue

                    dx, dy = _x - x, _y - y
                    x3, y3 = _x - dy, _y + dx
                    if not ((0 <= x3 < w) and (0 <= y3 < h) and forest[y3][x3]):
                        continue

                    x4, y4 = x3 - dx, y3 - dy
                    if not ((0 <= x4 < w) and (0 <= y4 < h) and forest[y4][x4]):
                        continue

                    total += 1

    return total


def function_1(forest: str) -> int:
    """Get result for puzzle (part 1)."""
    return count_squares(forest, with_rotation=False)


def function_2(forest: str) -> int:
    """Get result for puzzle (part 2)."""
    return count_squares(forest, with_rotation=True)


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
