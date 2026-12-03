import pytest

from .main import INPUT_FILE, function_1, function_2

PART_1_CASES = [
    (
        """
#...#
.....
.....
.....
#...#
""",
        1,
    ),
    (
        """
.#..#
.....
.....
.#..#
.....
""",
        1,
    ),
    (
        """
.....
.....
.##..
.##..
.....
""",
        1,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
        1,
    ),
    (
        """
#..#
.##.
.##.
#..#
""",
        2,
    ),
    (
        """
#...#
.....
..#.#
.....
#.#.#
""",
        2,
    ),
    (
        """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
        2,
    ),
    (
        """
.##..
.##.#
.....
#.##.
..##.
""",
        2,
    ),
    (
        """
#.#.#
.....
#.#.#
.....
#.#.#
""",
        5,
    ),
    ("#####\n" * 5, 30),
]

PART_2_CASES = [
    (
        """
#...#
.....
.....
.....
#...#
""",
        1,
    ),
    (
        """
.#...
....#
.....
#....
...#.
""",
        1,
    ),
    (
        """
..#..
.....
#...#
.....
..#..
""",
        1,
    ),
    (
        """
....#..
.......
#......
.......
......#
.......
..#....
""",
        1,
    ),
    (
        """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
        6,
    ),
    (
        """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
        6,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
        5,
    ),
    ("#######\n" * 7, 196),
]


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()


@pytest.mark.parametrize(("forest", "expected"), PART_1_CASES)
def test_function_1(forest: str, expected: int) -> None:
    assert function_1(forest) == expected


@pytest.mark.parametrize(("forest", "expected"), PART_2_CASES)
def test_function_2(forest: str, expected: int) -> None:
    assert function_2(forest) == expected


def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data) == 368


def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data) == 2072
