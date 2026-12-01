import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
)

input_data = """

""".strip("\n")


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS


@pytest.mark.skip("Not ready")
def test_function_1() -> None:
    assert function_1(input_data)


@pytest.mark.skip("Not ready")
def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data)


@pytest.mark.skip("Not ready")
def test_function_2() -> None:
    assert function_2(input_data)


@pytest.mark.skip("Not ready")
def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data)
