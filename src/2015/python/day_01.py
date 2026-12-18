"""AoC 2015 - Day 1."""

from pathlib import Path

import aoc  # AoC helpers

YEAR = 2015
DAY = 1


def part1(file_path: Path) -> int:
    """Count the number of floors Santa has to go up or down."""
    string = aoc.Loader(file_path).text()

    return string.count("(") - string.count(")")


def part2(file_path: Path) -> int:
    """Find the position of the first character that causes Santa to enter the basement."""
    string = aoc.Loader(file_path).text()

    for ix in range(len(string)):
        if string[:ix].count("(") - string[:ix].count(")") == -1:
            return ix

    raise ValueError("Santa never enters the basement.")


example_files: list[Path] = aoc.DATA.examples[(YEAR, DAY)]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]


if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
