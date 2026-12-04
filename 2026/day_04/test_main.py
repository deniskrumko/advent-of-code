import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
    BarcodePrinter,
)

input_data = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".strip("\n")

input_data_2 = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""".strip("\n")


@pytest.fixture
def file_input_data() -> str:
    with open(INPUT_FILE, "r") as f:
        return f.read()

@pytest.fixture
def bp():
    return BarcodePrinter()

# TESTS

def test_calc_price_on_input_data(bp) -> None:
    expected_prices = (3, 2, 5, 4, 1, 1)
    for i, line in enumerate(input_data.splitlines()):
        assert bp.calc_shortest_price(line) == expected_prices[i]


def test_all_question_marks(bp) -> None:
    for line in ["?", "????????????"]:
        assert bp.calc_shortest_price(line) == 1


def test_function_1() -> None:
    assert function_1(input_data) == 16


def test_function_1_from_file(file_input_data: str) -> None:
    assert function_1(file_input_data) == 8124


def test_function_2() -> None:
    assert function_2(input_data_2) == 16


@pytest.mark.skip("Not ready")
def test_function_2_from_file(file_input_data: str) -> None:
    assert function_2(file_input_data)
