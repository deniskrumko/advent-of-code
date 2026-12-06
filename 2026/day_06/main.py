from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Self

import numpy as np

INPUT_FILE = Path(__file__).parent / "input.txt"


@dataclass
class LightsMap:
    relations: dict[int, set[int]]
    corners: set[int]
    edges: set[int]
    middles: set[int]

    @property
    def size(self) -> int:
        return int((len(self.edges) / 4) + 2)

    @classmethod
    def from_relations(cls, relations: dict[int, set[int]]) -> Self:
        corners, edges, middles = set(), set(), set()
        for point, adjacents in relations.items():
            match len(adjacents):
                case 2:
                    corners.add(point)
                case 3:
                    edges.add(point)
                case 4:
                    middles.add(point)
                case _:
                    raise ValueError(f"Invalid point: {point}: {adjacents}")

        if len(corners) != 4:
            raise ValueError(f"Invalid corners: {corners}")

        if len(middles) != pow(len(edges) / 4, 2):
            raise ValueError("Wrong number of edges and middles")

        return cls(relations=dict(relations), corners=corners, edges=edges, middles=middles)

    @classmethod
    def from_string(cls, data: str) -> Self:
        relations = defaultdict(set)
        for line in data.strip().splitlines():
            a, b_list = line.split("-")
            for b in b_list.split(","):
                a, b = int(a), int(b)
                relations[a].add(b)
                relations[b].add(a)

        return cls.from_relations(relations)

    def trim_edges(self) -> Self:
        to_delete = self.corners | self.edges
        new_relations: dict[int, set[int]] = {}
        for point, adjacents in self.relations.items():
            if point in to_delete:
                continue

            new_relations[point] = adjacents - to_delete

        return self.from_relations(new_relations)

    def get_middle_point(self) -> int:
        light_map = self
        while len(light_map.middles) != 1:
            light_map = light_map.trim_edges()

        return int(light_map.middles.pop())

    def build_matrix(self) -> np.ndarray:
        size = self.size
        rels = self.relations.copy()
        corners = self.corners.copy()
        valids = self.corners | self.edges

        matrix = np.zeros((self.size,) * 2)
        coord = np.array([0, 0])
        point = corners.pop()
        walked = {point}
        matrix[coord[1]][coord[0]] = point

        directions = iter(
            [
                np.array([1, 0]),
                np.array([0, 1]),
                np.array([-1, 0]),
                np.array([0, -1]),
            ]
        )
        direction = next(directions)

        # Corner/edges planting
        while True:
            choices = [a for a in rels[point] if a not in walked and a in valids]
            if not choices:
                break

            new_point = choices[0]
            coord += direction
            matrix[coord[1]][coord[0]] = new_point
            walked.add(new_point)
            point = new_point

            if point in self.corners:
                direction = next(directions)

        # Planting the rest
        for y in range(0, size - 2):
            for x in range(0, size - 2):
                a = matrix[y][x]
                b = matrix[y][x + 1]
                c = matrix[y + 1][x]
                d = ((rels[b] & rels[c]) - {a}).pop()
                matrix[y + 1][x + 1] = d

        return matrix

    def get_point_coordinates(
        self,
        ref_points: dict[int, tuple[int, int]],
        point_to_find: int,
    ) -> tuple[int, int]:
        matrix = self.build_matrix()
        operations_with_matrix = [None, "rot", "rot", "rot", "T", "rot", "rot", "rot", "finish"]

        for operation in operations_with_matrix:
            if operation == "rot":
                matrix = np.rot90(matrix)
            elif operation == "T":
                matrix = matrix.T
            elif operation == "finish":
                raise ValueError("Failed")

            is_correct = True
            actual_points = {point: np.argwhere(matrix == point)[0] for point in ref_points}
            diff = None

            for ref_point, ref_coords in ref_points.items():
                ref_correct_coords = np.array([ref_coords[1], ref_coords[0]])
                if diff is None:
                    diff = ref_correct_coords - actual_points[ref_point]

                new_point = actual_points[ref_point] + diff
                if not (ref_correct_coords == new_point).all():
                    is_correct = False
                    break

            if is_correct:
                res = np.argwhere(matrix == point_to_find)[0] + diff
                return (int(res[1]), int(res[0]))

        raise ValueError("Failed")


def function_1(data: str) -> int:
    """Get result for puzzle (part 1)."""
    return LightsMap.from_string(data).get_middle_point()


def function_2(
    data: str,
    ref_points: dict[int, tuple[int, int]] | None = None,
    point: int | None = None,
) -> tuple[int, int]:
    """Get result for puzzle (part 2)."""
    # Global puzzle input
    ref_points = {1: (47, 30), 2: (29, 59), 3: (56, 35)} if ref_points is None else ref_points
    point = 2026 if point is None else point

    lm = LightsMap.from_string(data)
    return lm.get_point_coordinates(ref_points, point)


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")

        a, b = function_2(input_data)
        print(f"Your result (2): {a},{b}")
