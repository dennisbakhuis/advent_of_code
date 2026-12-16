# Advent of Code 2024
These are my submissions for the Advent of Code (AoC).

Useful links:
- [Advent of code](https://adventofcode.com)
- [My LinkedIn profile](https://linkedin.com/in/dennisbakhuis)

## Useful tools
Create a new puzzle file in python:
```bash
make 2024 1
```

This will create a new file from the template in the `python` folder:
src/2024/python/day_01.py

## Install (Python)
Requirements:
- [uv](https://docs.astral.sh/uv/)

Then:
```bash
uv sync
uv run pre-commit install
```

## Run and test (Python)
Run a puzzle, a whole year or everything, and check the stored answers:
```bash
uv run aoc 2024 18
uv run aoc 2024 --example
uv run aoc all
```

Run the tests (with coverage of the `aoc` helpers) and the linter:
```bash
make test
uv run ruff check
uv run ruff format
```

## Install (Rust)
Requirements:
- [Rust](https://rust-lang.org)

Then:
```bash
brew install rustup
rustup-init

cargo build
```
