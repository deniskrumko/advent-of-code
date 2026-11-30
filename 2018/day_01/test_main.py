import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
)


@pytest.mark.parametrize(
    "data, expected",
    (
        ("+1\n+1\n+1", 3),
        ("+1\n+1\n-2", 0),
        ("-1\n-2\n-3", -6),
    ),
)
def test_function_1(data: str, expected: int) -> None:
    assert function_1(data) == expected


def test_function_1_from_file() -> None:
    assert function_1(INPUT_FILE.read_text()) == 423


@pytest.mark.parametrize(
    "data, expected",
    (
        ("+1\n-1", 0),
        ("+3\n+3\n+4\n-2\n-4", 10),
        ("-6\n+3\n+8\n+5\n-6", 5),
        ("+7\n+7\n-2\n-7\n-4", 14),
    ),
)
def test_function_2(data: str, expected: int) -> None:
    assert function_2(data) == expected


def test_function_2_from_file() -> None:
    assert function_2(INPUT_FILE.read_text()) == 61126
