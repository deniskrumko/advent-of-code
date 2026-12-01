import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
)

input_data = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
""".strip("\n")


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS


def test_function_1() -> None:
    assert function_1(input_data) == 186276


def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data) == 289762200


def test_function_2() -> None:
    assert function_2(input_data) == 193050


def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data) == 67156852
