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
def file_input_data():
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS


def test_function_1():
    assert function_1(input_data)


@pytest.mark.skip("Not ready")
def test_function_1_from_file(file_input_data):
    assert function_1(file_input_data)


@pytest.mark.skip("Not ready")
def test_function_2():
    assert function_2(input_data)


@pytest.mark.skip("Not ready")
def test_function_2_from_file(file_input_data):
    assert function_2(file_input_data)
