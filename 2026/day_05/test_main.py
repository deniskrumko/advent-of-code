import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
    run_command,
)

testing_microwave = "[9] [*9] [/2] [1->9] [oct] [bksp]"
input_data = """
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
""".strip("\n")


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS


def test_function_1() -> None:
    assert function_1(testing_microwave) == 4268


def test_validate_operation() -> None:
    for line in input_data.splitlines():
        left, right = line.split(": ")
        assert run_command(right) == left


@pytest.mark.parametrize(
    "value, command, expected",
    (
        ("4096", "[*2]", "8192"),
        ("4096", "[*2][*2]", "8192"),
        ("4096", "[*2][*2][*2]", "8192"),
        ("0", "[9]", "9"),
    ),
)
def test_manual_validation(value, command, expected):
    assert run_command(command, value=value) == expected


def test_function_1_from_file(file_input_data: str) -> None:
    # 14223 - too low
    assert function_1(file_input_data) == 23691


def test_function_2() -> None:
    assert function_2(testing_microwave) == 35332647


def test_function_2_from_file(file_input_data: str) -> None:
    # 40967589 - too low
    # 41215711 - too low
    assert function_2(file_input_data) == 41317490
