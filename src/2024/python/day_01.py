"""AoC 2024 - Day 1."""

from pathlib import Path

import aoc  # AoC helpers

YEAR = 2024
DAY = 1


def part1(file_path: Path) -> int:
    """Compute the sum of distances between paired numbers in a data file."""
    lines = aoc.Loader(file_path).lines()

    left, right = zip(*(map(int, line.split()) for line in lines), strict=True)
    distance = (abs(y - x) for x, y in zip(sorted(left), sorted(right), strict=True))

    return sum(distance)


def part2(file_path: Path) -> int:
    """Compute the sum of similarity scores of paired numbers in a data file."""
    lines = aoc.Loader(file_path).lines()

    left, right = zip(*(map(int, line.split()) for line in lines), strict=True)

    right_list = list(right)

    similarity = (x * right_list.count(x) for x in left)

    return sum(similarity)


example_files: list[Path] = aoc.DATA.examples[(YEAR, DAY)]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]


if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
