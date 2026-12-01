# 🎄 Advent Of Code 🎄

Some python-powered solution for [Advent of Code](https://adventofcode.com/).

Still humiliating this dog every year → https://github.com/tatinacher/advent-of-code

# No AI policy 💀

- **I don't use any AI tools to write code for AOC tasks**. Only my brain. Only hands.
- AI writes only support code like code in `advert_runner` to run tasks/tests or adding missing type annotations.

# Year to year progress 📈

- [2026](https://github.com/deniskrumko/advent-of-code/tree/main/2026) ⭐⭐
- [2024](https://github.com/deniskrumko/advent-of-code/tree/main/2024) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2023](https://github.com/deniskrumko/advent-of-code/tree/main/2023) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2022](https://github.com/deniskrumko/advent-of-code/tree/main/2022) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2021](https://github.com/deniskrumko/advent-of-code/tree/main/2021) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2020](https://github.com/deniskrumko/advent-of-code/tree/main/2020) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2019](https://github.com/deniskrumko/advent-of-code/tree/main/2019) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐
- [2018](https://github.com/deniskrumko/advent-of-code/tree/main/2018) ⭐⭐⭐⭐
- [2017](https://github.com/deniskrumko/advent-of-code/tree/main/2017) ⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐

This section is managed by `make refresh-stars`

# ✨ Advent side quests ✨

Also this project is a place where I store my solutions for other problems, like these:

- [LeetCode](advent_side_quests/leetcode)
- [Grokking Algorithms](advent_side_quests/grokking)
- [Yandex Academy](advent_side_quests/yandex)

# Project requirements 🛠️

Install [uv](https://docs.astral.sh/uv/getting-started/installation/). It manages Python 3.14.6
and the project dependencies.

```bash
make deps
```

# How to create new dir for new task 📂

Create the next day in the latest year from the [day template](advent_runner/template_task).

```bash
make new
```

Output will be like:
```bash
Directory created: 2022/day_08
```

# How to run solutions/tests 🏃‍♀️

To get puzzle results for specific day (for example, `2022/day_01`), run command:

```bash
uv run python 2022/day_01/main.py
```

Output will be like this:
```bash
Your result (1): 71506
Your result (2): 209603
```

And if you need to run tests for same day, run command:
```bash
uv run pytest 2022/day_01
```

Use `make run` and `make tests` for the day selected in the Makefile.
Run `make all-tests` to test Advent of Code and `advent_side_quests` in parallel and see skip reasons.

# Lint and format

Run `make check` to check the project with Ruff and ty
