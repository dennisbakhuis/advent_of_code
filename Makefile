YEAR=$(shell printf "%04d" $(firstword $(MAKECMDGOALS)))
DAY=$(shell printf "%d" $(word 2, $(MAKECMDGOALS)))

help:
	@echo "Advent of Code new day"
	@echo "Usage: make YEAR DAY"
	@echo "Example: make 2024 1"
	@echo "This creates src/2024/python/day_01.py from the template, downloads the input and"
	@echo "puzzle text, and writes data/2024/day01/answers.toml. Existing files are kept."
	@echo ""
	@echo "To run tests with coverage for helpers, use:"
	@echo "make test"

ifeq ($(YEAR),0000)
ifeq ($(DAY),0)
.DEFAULT_GOAL := help
endif
endif

%:
	@:

$(YEAR): $(DAY)
	uv run python -m aoc.tools.new_day $(YEAR) $(DAY)
test:
	uv run pytest --cov-report term-missing --cov=src/aoc
