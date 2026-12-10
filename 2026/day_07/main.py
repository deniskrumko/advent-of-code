from pathlib import Path

import numpy as np

INPUT_FILE = Path(__file__).parent / "input.txt"


def function_1(data: str, to_find: str = "SHOVEL") -> tuple[int, int]:
    """Get result for puzzle (part 1)."""
    lines = set(data.splitlines())
    coords = {}

    while lines:
        changed = False
        for line in lines.copy():
            if (div := " is at ") in line:
                name, coord_str = line.split(div)
                x, y = coord_str.split(",")
                coords[name] = np.array([int(x), int(y)])
                lines.remove(line)
                changed = True
            elif (div := " is between ") in line:
                parts = line.split()
                a, b, c = parts[0], parts[3], parts[5]
                if b in coords and c in coords:
                    coords[a] = (coords[b] + coords[c]) // 2
                    lines.remove(line)
                    changed = True
                elif a in coords and b in coords:
                    coords[c] = 2 * coords[a] - coords[b]
                    lines.remove(line)
                    changed = True
                elif a in coords and c in coords:
                    coords[b] = 2 * coords[a] - coords[c]
                    lines.remove(line)
                    changed = True
            else:
                parts = line.split()
                a, distance_str, b = parts[0], parts[2], parts[4]
                distance = np.array(list(map(int, distance_str.split(","))))

                if a in coords:
                    coords[b] = coords[a] - distance
                    lines.remove(line)
                    changed = True
                elif b in coords:
                    coords[a] = coords[b] + distance
                    lines.remove(line)
                    changed = True

        if to_find in coords:
            break

        if not changed:
            raise ValueError("Loop!")

    x, y = coords[to_find]
    return (int(x), int(y))


def function_2(data: str) -> tuple[int, int]:
    """Get result for puzzle (part 2)."""
    return function_1(data, to_find="X")


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        a, b = function_1(input_data)
        print(f"Your result (1): {a},{b}")

        a, b = function_2(input_data)
        print(f"Your result (2): {a},{b}")
