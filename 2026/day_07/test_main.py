import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
)

input_data = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip("\n")


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS


def test_function_1() -> None:
    assert function_1(input_data) == (10185, 13797)


def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data) == (16570, 19483)


@pytest.mark.skip("Not ready")
def test_function_2() -> None:
    assert function_2(input_data)


@pytest.mark.skip("Not ready")
def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data)
