"""AoC 2023 - Day 3."""

import math
import re
from collections import defaultdict
from pathlib import Path

import aoc  # AoC helpers
from aoc.types import Coordinate, Grid

YEAR = 2023
DAY = 3


def get_numbers_with_surroundings(schematic: Grid) -> list[tuple[int, set[Coordinate]]]:
    """
    Find all numbers on the schematic together with the cells around them.

    Parameters
    ----------
    schematic : Grid
        The engine schematic.

    Returns
    -------
    list[tuple[int, set[Coordinate]]]
        Each number with all cells touching it, diagonals included.
    """
    numbers = []
    for y, row in enumerate(schematic.rows()):
        for match in re.finditer(r"\d+", "".join(row)):
            surroundings = {
                neighbor
                for x in range(*match.span())
                for neighbor in schematic.neighbors((x, y), aoc.SURROUNDING)
            }
            numbers.append((int(match.group()), surroundings))

    return numbers


def part1(input_file: Path) -> int:
    """Solution 2023 / day 3 part 1."""
    schematic = aoc.Loader(input_file).grid()

    sum_of_part_numbers = 0
    for number, surroundings in get_numbers_with_surroundings(schematic):
        if any(schematic[cell] not in "0123456789." for cell in surroundings):
            sum_of_part_numbers += number

    return sum_of_part_numbers


def part2(input_file: Path) -> int:
    """
    Solution 2023 / day 3 part 2.

    Instead of checking every gear against every number, each number adds itself to the
    gears next to it.
    """
    schematic = aoc.Loader(input_file).grid()

    gears = defaultdict(list)
    for number, surroundings in get_numbers_with_surroundings(schematic):
        for cell in surroundings:
            if schematic[cell] == "*":
                gears[cell].append(number)

    return sum(math.prod(numbers) for numbers in gears.values() if len(numbers) == 2)


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 4361
ANSWER_EXAMPLE_PART_2 = 467_835
ANSWER_INPUT_PART_1 = 540_131
ANSWER_INPUT_PART_2 = 86_879_020

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
