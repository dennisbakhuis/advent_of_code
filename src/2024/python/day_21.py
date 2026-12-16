"""AoC 2024 - Day 21."""

from pathlib import Path

import aoc  # AoC helpers

YEAR = 2024
DAY = 21


def part1(input_file: Path) -> int:
    """Solution 2024 / day 21 part 1."""
    return 0


def part2(input_file: Path) -> int:
    """Solution 2024 / day 21 part 2."""
    return 0


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
# example_file_1: Path = aoc.DATA.example_files[(YEAR, DAY)][1]
# example_file_2: Path = aoc.DATA.example_files[(YEAR, DAY)][2]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 0
ANSWER_EXAMPLE_PART_2 = 0
ANSWER_INPUT_PART_1 = 0
ANSWER_INPUT_PART_2 = 0

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
