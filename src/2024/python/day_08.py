"""AoC 2024 - Day 8."""

from itertools import combinations
from pathlib import Path

import aoc  # AoC helpers

YEAR = 2024
DAY = 8


def part1(file_path: Path) -> int:
    """Soluiton day 9 part 1."""
    city = aoc.Loader(file_path).grid()
    antennas = city.groups()

    antinodes = set()
    for locations in antennas.values():
        for node1, node2 in combinations(locations, 2):
            delta = node2 - node1
            antinodes.update(node for node in (node1 - delta, node2 + delta) if node in city)

    return len(antinodes)


def part2(file_path: Path) -> int:
    """
    Soluiton day 9 part 1.

    With resonance every position on the line through two antennas counts, so walk the
    line both ways until the edge of the map.
    """
    city = aoc.Loader(file_path).grid()
    antennas = city.groups()

    antinodes = set()
    for locations in antennas.values():
        for node1, node2 in combinations(locations, 2):
            delta = node2 - node1
            antinodes.update(city.ray(node1, delta))
            antinodes.update(city.ray(node1, -delta))

    return len(antinodes)


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 14
ANSWER_EXAMPLE_PART_2 = 34
ANSWER_INPUT_PART_1 = 249
ANSWER_INPUT_PART_2 = 905

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
