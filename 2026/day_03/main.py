from dataclasses import dataclass
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"
TREE_MARK = "#"


@dataclass
class Tree:
    x: int
    y: int

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __sub__(self, other: Tree) -> tuple[int, int]:
        return (other.x - self.x, other.y - self.y)


class ForestMap:
    def __init__(self, forest: str):
        """Initialize class instance."""
        self.forest_lines: list[str] = forest.strip("\n").splitlines()
        self.width = len(self.forest_lines[0])
        self.height = len(self.forest_lines)
        self.trees = {
            Tree(x, y)
            for x in range(self.width)
            for y in range(self.height)
            if self.forest_lines[y][x] == TREE_MARK
        }

    def show(self, trees: list[Tree] | None = None) -> None:
        for y, line in enumerate(self.forest_lines):
            for x, point in enumerate(line):
                if trees and Tree(x, y) in trees:
                    point = "🚩"
                print(point, end="")
            print()

    def count_squares(self) -> int:
        total = 0
        for tree in self.trees:
            if tree.x == self.width:
                continue

            if tree.y == self.height:
                continue

            for distance in range(1, self.width - tree.x):
                corners = (
                    Tree(tree.x, tree.y + distance),
                    Tree(tree.x + distance, tree.y),
                    Tree(tree.x + distance, tree.y + distance),
                )
                if all(self.tree_exists(corner) for corner in corners):
                    total += 1

        return total

    def count_rotated_squares(self) -> int:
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

                dist = tree - other_tree
                if dist[0] < 0 or dist[1] < 0:
                    continue

                tree_3 = Tree(other_tree.x - dist[1], other_tree.y + dist[0])
                if not self.tree_exists(tree_3):
                    continue

                tree_4 = Tree(tree_3.x - dist[0], tree_3.y - dist[1])
                if not self.tree_exists(tree_4):
                    continue

                total += 1

        return total

    def tree_exists(self, tree: Tree) -> bool:
        return tree in self.trees


def function_1(forest: str) -> int:
    """Get result for puzzle (part 1)."""
    return ForestMap(forest).count_squares()


def function_2(forest: str) -> int:
    """Get result for puzzle (part 2)."""
    return ForestMap(forest).count_rotated_squares()


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
