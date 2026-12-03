import pytest

from .main import (
    INPUT_FILE,
    ForestMap,
    function_1,
    function_2,
)

single_square_maps = [
    """
#...#
.....
.....
.....
#...#
""",
    """
.#..#
.....
.....
.#..#
.....
""",
    """
.....
.....
.##..
.##..
.....
""",
    """
#.###
.##.#
##.##
.#.#.
.##.#
""",
]

two_square_maps = [
    """
#..#
.##.
.##.
#..#
""",
    """
#...#
.....
..#.#
.....
#.#.#
""",
    """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
    """
.##..
.##.#
.....
#.##.
..##.
""",
]

single_rotated_square_maps = [
    """
#...#
.....
.....
.....
#...#
""",
    """
.#...
....#
.....
#....
...#.
""",
    """
..#..
.....
#...#
.....
..#..
""",
    """
....#..
.......
#......
.......
......#
.......
..#....
""",
]

six_rotated_squared_maps = [
    """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
    """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
]


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS

# Part 1


@pytest.mark.parametrize("forest", single_square_maps)
def test_single_square_maps(forest) -> None:
    assert function_1(forest) == 1


@pytest.mark.parametrize("forest", two_square_maps)
def test_two_square_maps(forest) -> None:
    assert function_1(forest) == 2


def test_fize_square_maps() -> None:
    forest = """
#.#.#
.....
#.#.#
.....
#.#.#
"""
    assert function_1(forest) == 5


def test_thirty_square_maps() -> None:
    forest = """
#####
#####
#####
#####
#####
"""
    assert function_1(forest) == 30


def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data) == 368


# Part 2


@pytest.mark.parametrize("forest", single_rotated_square_maps)
def test_single_rotated_square_maps(forest) -> None:
    f = ForestMap(forest)
    rotated_count = f.count_rotated_squares()
    assert rotated_count == 1, f"Must contain 1 but contains {rotated_count}\n" + "\n".join(
        f.forest_lines
    )


@pytest.mark.parametrize("forest", six_rotated_squared_maps)
def test_six_rotated_squared_maps(forest) -> None:
    f = ForestMap(forest)
    rotated_count = f.count_rotated_squares()
    assert rotated_count == 6, f"Must contain 6 but contains {rotated_count}\n" + "\n".join(
        f.forest_lines
    )


def test_five_rotated_squared() -> None:
    forest = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
    assert function_2(forest) == 5


def test_many_rotated_squared() -> None:
    forest = """
#######
#######
#######
#######
#######
#######
#######
"""
    assert function_2(forest) == 196


def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data) == 2072
