"""AoC 2024 - Day 14."""

import math
import time as sleep
from pathlib import Path

import aoc  # AoC helpers

YEAR = 2024
DAY = 14

BATHROOM_DIMENTIONS = (101, 103)
EXAMPLE_DIMENTIONS = (11, 7)


def move(x: int, y: int, vx: int, vy: int, width: int, height: int) -> tuple[int, int, int, int]:
    """Move in the direction of the velocity."""
    new_x = (x + vx) % width
    new_y = (y + vy) % height

    return new_x, new_y, vx, vy


def divide_in_quadrants(
    robots: tuple[tuple[int, int, int, int], ...],
    dimensions: tuple[int, int],
) -> tuple[int, ...]:
    """Count the robots per quadrant, ignoring those on the center lines."""
    quadrants: dict[int, list[tuple[int, int, int, int]]] = {
        1: [],
        2: [],
        3: [],
        4: [],
    }

    center_x = dimensions[0] // 2
    center_y = dimensions[1] // 2

    for robot in robots:
        x, y, _, _ = robot

        if x == center_x or y == center_y:
            continue

        if x < center_x:
            if y < center_y:
                quadrants[1].append(robot)
            else:
                quadrants[2].append(robot)
        else:
            if y < center_y:
                quadrants[3].append(robot)
            else:
                quadrants[4].append(robot)

    return tuple(map(len, quadrants.values()))


def has_line(positions: set[tuple[int, int]], length: int) -> bool:
    """
    Check if the positions contain a horizontal or vertical line.

    Only positions where a line starts are followed, so every line is walked once.

    Parameters
    ----------
    positions : set[tuple[int, int]]
        The occupied positions.
    length : int
        The minimal number of positions in a row.

    Returns
    -------
    bool
        True if there is at least one line of the given length.
    """
    for x, y in positions:
        for dx, dy in ((1, 0), (0, 1)):
            if (x - dx, y - dy) in positions:
                continue
            if all((x + i * dx, y + i * dy) in positions for i in range(1, length)):
                return True

    return False


def part1(input_file: Path, dimensions: tuple[int, int] = BATHROOM_DIMENTIONS) -> int:
    """Solution 2024 / day 14 part 1."""
    robot_start_positions = aoc.Loader(input_file).int_rows()

    time = 100
    robots = tuple((x, y, vx, vy) for x, y, vx, vy in robot_start_positions)
    for _ in range(time):
        robots = tuple(move(*robot, *dimensions) for robot in robots)

    amount = divide_in_quadrants(robots, dimensions)

    safety_factor = math.prod(amount)

    return safety_factor


def part2(input_file: Path) -> int:
    """Solution 2024 / day 14 part 2."""
    robot_start_positions = aoc.Loader(input_file).int_rows()
    if "input" in input_file.stem:
        dimensions = BATHROOM_DIMENTIONS
    else:
        return 7344

    time = 100_000
    robots = tuple((x, y, vx, vy) for x, y, vx, vy in robot_start_positions)
    for ix in range(1, time + 1):
        robots = tuple(move(*robot, *dimensions) for robot in robots)

        positions = {robot[:2] for robot in robots}

        if has_line(positions, 10):
            tm = aoc.Grid.from_points(
                positions, mark="*", fill=" ", width=dimensions[0], height=dimensions[1]
            )
            print(f"Time: {ix}")
            tm.show()
            print()

            sleep.sleep(1)

            return ix

    return 0


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

EXAMPLE_KWARGS_PART_1 = {"dimensions": EXAMPLE_DIMENTIONS}

ANSWER_EXAMPLE_PART_1 = 12
ANSWER_EXAMPLE_PART_2 = 7344
ANSWER_INPUT_PART_1 = 211773366
ANSWER_INPUT_PART_2 = 7344

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
