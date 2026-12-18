"""AoC 2026 - Day 1."""

from collections import Counter
from math import prod
from pathlib import Path

import aoc

YEAR = 2026
DAY = 1


def most_common_three_multiplied(ids: list[int]) -> int:
    """Multiply the three most common ids."""
    return prod(value for value, _ in Counter(ids).most_common()[:3])


def least_common_three_multiplied(ids: list[int]) -> int:
    """Multiply the three least common ids."""
    return prod(value for value, _ in Counter(ids).most_common()[-3:])


def part1(input_file: Path) -> int:
    """Solution 2026 / day 1 part 1."""
    return most_common_three_multiplied(aoc.Loader(input_file).ints())


def part2(input_file: Path) -> int:
    """Solution 2026 / day 1 part 2."""
    return least_common_three_multiplied(aoc.Loader(input_file).ints())


example_files: list[Path] = aoc.DATA.examples[(YEAR, DAY)]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]


if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
