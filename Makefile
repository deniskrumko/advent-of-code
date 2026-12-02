CURRENT_DAY = 2026/day_02

YEAR ?= CURRENT

.PHONY: deps fmt lint check new run tests all-tests refresh-stars commit-and-push

# Create directory for new day solution
new:
	@uv run --locked python advent_runner/main.py

# Run solution for current day
run:
	@uv run --locked python $(CURRENT_DAY)/main.py

# Run tests for current day
tests:
	@uv run --locked pytest $(CURRENT_DAY)

# Open web-site with advent of code
open:
	open https://adventofcode.com/

# Make a commit with the current day and push to the main branch
commit-and-push: check refresh-stars
	@echo "--------------------------------"
	@echo "👀  Modified files:"
	@git status -s
	@echo "--------------------------------"
	@git add .
	@git commit -m "$(CURRENT_DAY)" -q
	@echo "✅  Created commit $(CURRENT_DAY)"
	@gitleaks git --no-banner --log-level error
	@echo "✅  Checked for secrets"
	@git push origin main -q
	@echo "✅  Pushed to main branch"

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
	@echo "✅  Updated stars in README.md"

# Run all tests in parallel
all-tests:
	@uv run --locked pytest -n auto --capture=fd -rs
