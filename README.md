![Python 3.14.6](https://img.shields.io/badge/Python-3.14.6-3776AB)
![uv >=0.11.21](https://img.shields.io/badge/uv-0.11.21-6F5CF1)
![Since 2017](https://img.shields.io/badge/Since-2017-2E7D32)

# 🎄 Advent of Code 🎄

My Python solutions for [Advent of Code](https://adventofcode.com/).

Still humiliating this dog every year → https://github.com/tatinacher/advent-of-code

# No AI policy 💀

- **I don't use AI tools to write my Advent of Code solutions.** Just my brain and my hands.
- I use AI only for supporting work, like writing scripts in `advent_runner` to run solutions and tests or adding missing type annotations.

# Year-by-year progress 📈

- [2026](https://github.com/deniskrumko/advent-of-code/tree/main/2026) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2024](https://github.com/deniskrumko/advent-of-code/tree/main/2024) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2023](https://github.com/deniskrumko/advent-of-code/tree/main/2023) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2022](https://github.com/deniskrumko/advent-of-code/tree/main/2022) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2021](https://github.com/deniskrumko/advent-of-code/tree/main/2021) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2020](https://github.com/deniskrumko/advent-of-code/tree/main/2020) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2019](https://github.com/deniskrumko/advent-of-code/tree/main/2019) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2018](https://github.com/deniskrumko/advent-of-code/tree/main/2018) ⭐⭐⭐⭐
- [2017](https://github.com/deniskrumko/advent-of-code/tree/main/2017) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐

Run `make refresh-stars` to update this section.

# ✨ Advent side quests ✨

I also keep my solutions to problems from these sources here.

- [LeetCode](advent_side_quests/leetcode)
- [Grokking Algorithms](advent_side_quests/grokking)
- [Yandex Academy](advent_side_quests/yandex)

# Project requirements 🛠️

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run the following command to set up Python 3.14.6 and install the project dependencies:

```bash
make deps
```

# Create a directory for the next puzzle 📂

Run the following command to create a directory for the next day in the latest year using the [day template](advent_runner/template_task) and download your puzzle input:

```bash
make new
```

`make new` runs `make get_input` after creating the directory. You can also run `make get_input` on its own for the day selected in the Makefile. It uses `AOC_SESSION` from `.env` and skips the download if `input.txt` already exists.

# Run solutions and tests 🏃‍♀️

- `make download` uses `AOC_SESSION` from `.env` to save the selected day's puzzle as `task.md` in its directory.
- `make run` runs the solution for the day selected in the Makefile.
- `make tests` runs the tests for the selected day.
- `make all-tests` runs the Advent of Code and side quest tests in parallel and reports why any tests were skipped.

To run the solution for a specific day, use its path as shown below.

```bash
uv run python 2022/day_01/main.py
```

The solution prints both answers.

```text
Your result (1): 71506
Your result (2): 209603
```

To run the tests for the same day, pass its directory to `pytest`.

```bash
uv run pytest 2022/day_01
```

# Lint and format

Run `make check` to format and lint the code with Ruff and check types with ty.
