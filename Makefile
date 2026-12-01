CURRENT_DAY = 2026/day_01

YEAR ?= CURRENT

.PHONY: deps lint new run tests all-tests refresh-stars

commit_and_push:
	git add .
	git commit -m "$(CURRENT_DAY)"
	git push origin main

# Create directory for new day solution
new:
	@uv run --locked python advent_runner/main.py

# Run solution for current day
run:
	@uv run --locked python $(CURRENT_DAY)/main.py

# Run tests for current day
tests:
	@uv run --locked pytest $(CURRENT_DAY)

# ==================================================================

# Install dependencies from pyproject.toml
deps:
	uv sync --locked --dev

# Format code
fmt:
	@uv run --locked ruff format -q .
	@uv run --locked ruff check -q --fix .
	@echo "✅  Formatting complete"

# Lint code
lint:
	@uv run --locked ruff format -q --check . || (echo "🔥  Код неотформатирован: make fmt" && exit 1)
	@uv run --locked ruff check -q .
	@uv run --locked flake8 --config=flake8.ini src --select=WPS
	@uv run --locked ty check -q .
	@echo "✅  Linting complete"

# Run all checks
check: fmt lint
	@echo "✅  All checks passed"

# Refresh the Advent of Code stars in README.md
# make refresh-stars            # Current year (YEAR=CURRENT)
# make refresh-stars YEAR=ALL   # All years
# make refresh-stars YEAR=2017  # One specific year
refresh-stars:
	@uv run --locked --env-file .env python advent_runner/refresh_stars.py "$(YEAR)"

# Run all tests in parallel
all-tests:
	@uv run --locked pytest -n auto --capture=fd -rs
