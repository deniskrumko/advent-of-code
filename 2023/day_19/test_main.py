import pytest

from .main import (
    INPUT_FILE,
    function_1,
    function_2,
)

input_data = """
px{a<2006:qkq,m>2090:A,rfg}
pv{a>1716:R,A}
lnx{m>1548:A,A}
rfg{s<537:gd,x>2440:R,A}
qs{s>3448:A,lnx}
qkq{x<1416:A,crn}
crn{x>2662:A,R}
in{s<1351:px,qqz}
qqz{s>2770:qs,m<1801:hdj,R}
gd{a>3333:R,R}
hdj{m>838:A,pv}

{x=787,m=2655,a=1222,s=2876}
{x=1679,m=44,a=2067,s=496}
{x=2036,m=264,a=79,s=2244}
{x=2461,m=1339,a=466,s=291}
{x=2127,m=1623,a=2188,s=1013}
""".strip("\n")


@pytest.fixture
def file_input_data():
    with open(INPUT_FILE, "r") as f:
        return f.read()


# TESTS


def test_function_1():
    assert function_1(input_data) == 19114


def test_function_1_from_file(file_input_data):
    assert function_1(file_input_data) == 397643


@pytest.mark.skip(reason="Needs investigation (part 2 returns a placeholder)")
def test_function_2():
    assert function_2(input_data) == 167409079868000


@pytest.mark.skip("Not ready")
def test_function_2_from_file(file_input_data):
    assert function_2(file_input_data)
