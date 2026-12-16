"""AoC 2024 - Day 6."""

from pathlib import Path

import aoc  # AoC helpers
from aoc.types import Coordinate, Direction

YEAR = 2024
DAY = 6


def do_patrol(
    location: tuple[int, int, Direction],
    obstacles: set[Coordinate],
    width: int,
    height: int,
    new_obstacle: Coordinate | None = None,
) -> set[Coordinate] | None:
    """
    Compute the path until going out of bounds or looping.

    Parameters
    ----------
    location : tuple[int, int, Direction]
        Starting position and direction.
    obstacles : set[Coordinate]
        Obstacle locations.
    width : int
        Map width.
    height : int
        Map height.
    new_obstacle : Coordinate or None, optional
        An extra obstacle to add, by default None.

    Returns
    -------
    set[Coordinate] or None
        Visited coordinates or None if loop detected.
    """
    obstacle_list = set(obstacles)
    if new_obstacle:
        obstacle_list.add(new_obstacle)

    x, y, direction = location
    locations = set()

    while not (x < 0 or x >= width or y < 0 or y >= height):
        if (x, y, direction) in locations:
            return None

        dx, dy = direction
        if (x + dx, y + dy) in obstacle_list:
            direction = direction.turn_right()
            continue

        locations.add((x, y, direction))
        x, y = x + dx, y + dy

    return {p[:2] for p in locations}


def part1(file_path: Path) -> int:
    """
    Return the number of visited locations without adding new obstacles.

    Parameters
    ----------
    textmap : Grid
        The map input.

    Returns
    -------
    int
        Number of visited locations.
    """
    textmap = aoc.Loader(file_path).grid()

    (cx, cy) = textmap.find("^")
    locations = do_patrol(
        location=(cx, cy, Direction.UP),
        obstacles=textmap.find_all("#"),
        width=textmap.width,
        height=textmap.height,
    )
    assert locations is not None
    return len(locations)


def part2(file_path: Path) -> int:
    """
    Return how many single added obstacles create a loop.

    Parameters
    ----------
    textmap : Grid
        The map input.

    Returns
    -------
    int
        Count of obstacles causing a loop.
    """
    textmap = aoc.Loader(file_path).grid()

    (cx, cy) = textmap.find("^")
    obstacles = textmap.find_all("#")
    locations = do_patrol(
        location=(cx, cy, Direction.UP),
        obstacles=obstacles,
        width=textmap.width,
        height=textmap.height,
    )

    assert locations is not None
    creates_a_loop = 0
    for location in locations:
        if location in obstacles or location == (cx, cy):
            continue
        if (
            do_patrol(
                location=(cx, cy, Direction.UP),
                obstacles=obstacles,
                width=textmap.width,
                height=textmap.height,
                new_obstacle=location,
            )
            is None
        ):
            creates_a_loop += 1

    return creates_a_loop


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 41
ANSWER_EXAMPLE_PART_2 = 6
ANSWER_INPUT_PART_1 = 5177
ANSWER_INPUT_PART_2 = 1686

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
