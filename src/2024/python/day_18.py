"""AoC 2024 - Day 18."""

from pathlib import Path

import aoc  # AoC helpers
from aoc.types import Coordinate, Grid

YEAR = 2024
DAY = 18


def shortest_route(drops: list[tuple[int, ...]], size: int) -> int | None:
    """
    Find the number of steps from the top-left to the bottom-right corner.

    Parameters
    ----------
    drops : list[tuple[int, ...]]
        The bytes that have fallen so far.
    size : int
        The width and height of the memory space.

    Returns
    -------
    int or None
        The number of steps, or None when the exit is blocked.
    """
    memory = Grid.filled(width=size, height=size, fill=".")
    for x, y in drops:
        memory[x, y] = "#"

    start = Coordinate(0, 0)
    end = Coordinate(size - 1, size - 1)

    return aoc.bfs(start, memory.graph(), end).cost


def part1(input_file: Path, size: int = 71, drop_index: int = 1024) -> int:
    """Solution 2024 / day 18 part 1."""
    coordinates = aoc.Loader(input_file).int_rows()

    steps = shortest_route(coordinates[:drop_index], size)
    assert steps is not None

    return steps


def part2(input_file: Path, size: int = 71) -> str:
    """
    Solution 2024 / day 18 part 2.

    Once the exit is blocked it stays blocked, so a binary search finds the first byte that
    blocks it, instead of trying every byte.
    """
    coordinates = aoc.Loader(input_file).int_rows()

    drop_index = aoc.number.first_true(
        0,
        len(coordinates),
        lambda index: shortest_route(coordinates[: index + 1], size) is None,
    )

    return ",".join([str(x) for x in coordinates[drop_index]])


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

EXAMPLE_KWARGS_PART_1 = {"size": 7, "drop_index": 12}
EXAMPLE_KWARGS_PART_2 = {"size": 7}

ANSWER_EXAMPLE_PART_1 = 22
ANSWER_EXAMPLE_PART_2 = "6,1"
ANSWER_INPUT_PART_1 = 334
ANSWER_INPUT_PART_2 = "20,12"

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
