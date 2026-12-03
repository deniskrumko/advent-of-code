from dataclasses import dataclass
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"
TREE_MARK = "#"


@dataclass
class Point:
    """Tree or distance between trees."""

    x: int
    y: int

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __sub__(self, other: Point) -> Point:
        return Point(other.x - self.x, other.y - self.y)

    @property
    def is_positive(self) -> bool:
        return self.x >= 0 and self.y >= 0


class ForestMap:
    """Map of the forest."""

    def __init__(self, forest: str):
        """Initialize class instance."""
        self.forest: list[str] = forest.strip("\n").splitlines()
        self.width = len(self.forest[0])
        self.height = len(self.forest)
        self.trees = {
            Point(x, y)
            for x in range(self.width)
            for y in range(self.height)
            if self.forest[y][x] == TREE_MARK
        }

    def contains(self, p: Point) -> bool:
        """Check if the forest contains this tree."""
        try:
            return p.is_positive and self.forest[p.y][p.x] == TREE_MARK
        except IndexError:
            return False

    def count_squares(self, with_rotation: bool = False) -> int:
        """Count squares in the forest."""
        total = 0
        for tree in self.trees:
            if tree.x == self.width:
                continue

            if tree.y == self.height:
                continue

            for other_tree in self.trees:
                if tree == other_tree:
                    continue

                if other_tree.x <= tree.x:
                    continue

                if not with_rotation and other_tree.y != tree.y:
                    continue

                dist = tree - other_tree
                if dist.x < 0 or dist.y < 0:
                    continue

                tree_3 = Point(other_tree.x - dist.y, other_tree.y + dist.x)
                if not self.contains(tree_3):
                    continue

                tree_4 = Point(tree_3.x - dist.x, tree_3.y - dist.y)
                if not self.contains(tree_4):
                    continue

                total += 1

        return total


def function_1(forest: str) -> int:
    """Get result for puzzle (part 1)."""
    return ForestMap(forest).count_squares(with_rotation=False)


def function_2(forest: str) -> int:
    """Get result for puzzle (part 2)."""
    return ForestMap(forest).count_squares(with_rotation=True)


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
