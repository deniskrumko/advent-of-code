import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
    rearrange,
)

input_data = """

""".strip("\n")


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read().strip()


# TESTS


@pytest.mark.parametrize(
    "program,distance",
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_function_1(program, distance) -> None:
    assert function_1(program) == distance


def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data) == 3559


@pytest.mark.parametrize(
    "program,expected,distance",
    (
        ("rybryb", "rrbbyy", 32),
        ("vrvbvg", "rvvvbg", 33),
        ("groovyyoyo", None, 55),
        ("roygbvroygbvroygbv", None, 103),
    ),
)
def test_function_2(program, expected, distance) -> None:
    if expected is not None:
        assert rearrange(program) == expected

    assert function_2(program) == distance


@pytest.mark.skip("Not ready")
def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data)
