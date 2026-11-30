from .main import (
    INPUT_FILE,
    function_1,
    function_2,
)


def test_function_1() -> None:
    data = """\
abcdef
bababc
abbcde
abcccd
aabcdd
abcdee
ababab
"""
    assert function_1(data) == 12


def test_function_1_from_file() -> None:
    assert function_1(INPUT_FILE.read_text()) == 5368


def test_function_2() -> None:
    data = """\
abcde
fghij
klmno
pqrst
fguij
axcye
wvxyz
"""
    assert function_2(data) == "fgij"


def test_function_2_from_file() -> None:
    assert function_2(INPUT_FILE.read_text()) == "cvgywxqubnuaefmsljdrpfzyi"
