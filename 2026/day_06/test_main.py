import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
)

input_data = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip("\n")

input_data_2 = """
1-2,6
2-1,3,7
3-2,8,4
4-3,9,5
5-4,10
6-1,7,11
7-2,6,8,12
8-3,7,9,13
9-4,8,10,14
10-5,9,15
11-6,12,16
12-7,11,13,17
13-8,12,14,18
14-9,13,15,19
15-10,14,20
16-11,17,21
17-12,16,18,22
18-13,17,19,23
19-14,18,20
20-15,19,25
21-16,22
22-21,17,23
23-22,24,18
24-23,25,19
25-24,20
""".strip("\n")


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS


@pytest.mark.parametrize(
    "value, expected",
    (
        (input_data, 6),
        (input_data_2, 13),
    ),
)
def test_function_1(value, expected) -> None:
    assert function_1(value) == expected


def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data) == 1492


@pytest.mark.skip("Not ready")
@pytest.mark.parametrize(
    "value, coordinates, point, expected",
    (
        (input_data, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7, (12, 22)),
        (input_data_2, {13: (2, 0), 22: (3, -2), 10: (0, 1)}, 1, (4, 22)),
    ),
)
def test_function_2(value, coordinates, point, expected) -> None:
    assert function_2(value, coordinates, point) == expected


@pytest.mark.skip("Not ready")
def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data)
