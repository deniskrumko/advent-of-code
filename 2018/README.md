# advent-of-code-2k18

Python-powered solutions for Advent of Code 2018

## Requirements

* [uv and Python 3.14.6](../README.md)

## How to use

Run the commands below from the `2018` directory. The example runs day **one**, part **two**.

```bash
uv run python main.py 1.2
```

To run tests for same solution, use `-t` flag:

```bash
uv run python main.py 1.2 -t
```

## Project structure

* `docs` contains description of each task.
* `inputs` contains my own inputs for each task.
* `libs` contains base classes for solutions or tests.
* `solutions` contains solution classes for each day.
* `tests` contains tests for each solution.
