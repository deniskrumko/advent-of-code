CURRENT_DAY = 2024/day_09

YEAR ?= CURRENT

.PHONY: deps lint new run tests all-tests refresh-stars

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

# Run the legacy 2018 tests alongside the parallel pytest suite
all-tests:
	@(legacy_status=0; \
		for part in 1.1 1.2 2.1 2.2; do \
			uv run --locked --directory 2018 python main.py "$$part" --test || legacy_status=1; \
		done; \
		exit $$legacy_status) & legacy_pid=$$!; \
	uv run --locked pytest -n auto --capture=fd -rs; pytest_status=$$?; \
	wait $$legacy_pid && exit $$pytest_status
