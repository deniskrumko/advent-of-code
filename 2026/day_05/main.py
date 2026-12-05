import itertools
from math import floor
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"


def get_int_value(value: str) -> int:
    """Convert the display value to an integer."""
    if value == "0" or value == "":
        return 0

    if value[0] == "0":
        raise ValueError(f"Wrong value: {value}")

    return int(value)


def get_valid_op(op: str) -> str:
    """Get valid operation."""
    return op.strip("[]")


def run_op(value: str, op: str) -> str:
    """Apply one operation to the value."""
    value = value if value != "0" else ""
    new_value: str = ""

    if op.isdigit():
        new_value = value + op
    elif "->" in op:
        new_value = (value or "0").replace(op[0], op[-1])
    elif value != "":
        if op == "oct":
            new_value = oct(int(value))[2:]
        elif op == "bksp":
            new_value = value[:-1]
        elif op[0] == "/":
            new_value = str(floor(int(value) / int(op[1:])))
        elif op[0] == "*":
            new_value = str(int(value) * int(op[1:]))
        else:
            raise ValueError(f"Unknown operation: {op}")

    return value if len(new_value) > 4 else new_value


def run_command(command: str, value: str = "") -> str:
    """Run the operations in the command."""
    for op in command.split("]["):
        value = run_op(value, get_valid_op(op))
    return value


def function_1(data: str) -> int:
    """Get result for puzzle (part 1)."""
    choices = itertools.product(data.strip().split(" "), repeat=3)
    return sum({get_int_value(run_command("".join(ops))) for ops in choices})


def function_2(data: str) -> int:
    """Get result for puzzle (part 2)."""
    found = set()
    to_run = [("", [get_valid_op(op) for op in data.strip().split(" ")])]
    while to_run:
        r_val, r_ops = to_run.pop(0)
        for r_op in r_ops:
            new_value = run_op(r_val, r_op)
            if new_value != r_val:
                if new_value not in found:
                    found.add(new_value)
                    to_run.append((new_value, r_ops))

    return sum(get_int_value(f) for f in found)


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
