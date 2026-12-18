"""AoC "'YEAR'" - Day "'DAY'"."""

from pathlib import Path

import aoc  # AoC helpers

YEAR = "'YEAR'"
DAY = "'DAY'"


def part1(input_file: Path) -> int:
    """Solution "'YEAR'" / day "'DAY'" part 1."""
    return 0


def part2(input_file: Path) -> int:
    """Solution "'YEAR'" / day "'DAY'" part 2."""
    return 0


example_files: list[Path] = aoc.DATA.examples[(YEAR, DAY)]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
