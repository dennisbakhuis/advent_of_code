"""AoC 2024 - Day 12."""

from pathlib import Path

import aoc  # AoC helpers
from aoc.types import Coordinate

YEAR = 2024
DAY = 12


def get_plant_groups(input_file: Path) -> list[set[Coordinate]]:
    """Get groups of connected plant cells."""
    garden = aoc.Loader(input_file).grid()
    plant_groups = [group for _, group in garden.regions()]

    return plant_groups


def part1(input_file: Path) -> int:
    """Solution 2024 / day 12 part 1."""
    plant_groups = get_plant_groups(input_file)

    total_price = 0
    for group in plant_groups:
        area = len(group)
        perimeter = aoc.grid.perimeter(group)
        price = area * perimeter
        total_price += price

    return total_price


def part2(input_file: Path) -> int:
    """Solution 2024 / day 12 part 2."""
    plant_groups = get_plant_groups(input_file)

    total_price = 0
    for group in plant_groups:
        area = len(group)

        # The number of sides equals the number of corners, holes included.
        sides = aoc.grid.count_corners(group)

        price = area * sides
        total_price += price

    return total_price


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 1930
ANSWER_EXAMPLE_PART_2 = 1206
ANSWER_INPUT_PART_1 = 1304764
ANSWER_INPUT_PART_2 = 811148

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
