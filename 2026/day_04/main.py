from pathlib import Path

INPUT_FILE = Path(__file__).parent / "input.txt"
POSSIBLE_CHARS = "roygbv"

class BarcodePrinter:

    def get_result_price(self, data) -> int:
        return sum(self.calc_shortest_price(line) for line in data.strip().splitlines())

    def calc_shortest_price(self, long_code: str) -> int:
        return len(self.get_shortest_code(long_code))

    def get_filled_code(self, code: str, valid_chars: str, result: list) -> None:
        if "?" in code:
            for valid in valid_chars:
                new_code = code.replace("?", valid, 1)
                self.get_filled_code(new_code, valid_chars, result)
        else:
            result.append(code)

    def get_shortest_code(self, long_code: str) -> str:
        valid_chars = set(long_code) - {"?"}
        if not valid_chars:
            return POSSIBLE_CHARS[0]

        result = []
        x = self.get_filled_code(long_code, "".join(valid_chars), result)
        final = None
        for res in result:
            short = self.get_shortest_code_for_filled_code(res)
            if final is None or len(final) > len(short):
                final = short

        return final

    def get_shortest_code_for_filled_code(self, long_code: str) -> str:
        i = 1
        while True:
            short_code = long_code[:i]
            if self.is_valid_short_code(short_code, long_code):
                break

            i += 1

        return short_code

    def is_valid_short_code(self, short_code: str, long_code: str) -> bool:
        short_len = len(short_code)
        for i, char in enumerate(long_code):
            if short_code[i % short_len] != char:
                return False

        return True


def function_1(data: str) -> int:
    """Get result for puzzle (part 1)."""
    return BarcodePrinter().get_result_price(data)


def function_2(data: str) -> int:
    """Get result for puzzle (part 2)."""
    fixed_code = data.replace("\n", "").strip()
    return BarcodePrinter().calc_shortest_price(fixed_code)


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        input_data = f.read()
        print(f"Your result (1): {function_1(input_data)}")
        print(f"Your result (2): {function_2(input_data)}")
