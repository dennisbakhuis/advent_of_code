"""AoC 2024 - Day 4."""

from pathlib import Path

import aoc  # AoC helpers

YEAR = 2024
DAY = 4


def part1(data_file: Path) -> int:
    """
    Find XMAS in text.

    Parameters
    ----------
    data_file : pathlib.Path
        Path to the file containing pairs of integers.
    """
    grid = aoc.Loader(data_file).grid()
    word_start_locations = grid.find_all("X")

    count = 0
    for start in word_start_locations:
        for direction in aoc.SURROUNDING:
            word = "".join(grid[position] for position in grid.ray(start, direction, length=4))
            if word == "XMAS":
                count += 1

    return count


def part2(data_file: Path) -> int:
    """
    Find XMAS in text.

    Parameters
    ----------
    data_file : pathlib.Path
        Path to the file containing pairs of integers.
    """
    grid = aoc.Loader(data_file).grid()

    count = 0
    for x in range(grid.width - 2):
        for y in range(grid.height - 2):
            letters = "".join(
                grid[position]
                for position in [(x, y), (x, y + 2), (x + 1, y + 1), (x + 2, y), (x + 2, y + 2)]
            )

            if letters in ["MSAMS", "SMASM", "SSAMM", "MMASS"]:
                count += 1

    return count


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 18
ANSWER_EXAMPLE_PART_2 = 9
ANSWER_INPUT_PART_1 = 2401
ANSWER_INPUT_PART_2 = 1822

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
