"""AoC 2026 - Day 2."""

from pathlib import Path

import aoc

YEAR = 2026
DAY = 2

PATTERN = "roygbvroygbv"


def steps_to_waypoint(current_color: str, goal_color: str) -> int:
    """Count steps from start waypoint to end waypoint."""
    if current_color == goal_color:
        return 6
    pattern = PATTERN[PATTERN.find(current_color) :]
    return pattern.find(goal_color)


def sort_waypoint_list(waypoints: str) -> str:
    """Order the waypoint list to the longest possible way."""
    new_waypoint_list = ""
    for waypoint in "rvbgyo":
        new_waypoint_list = new_waypoint_list + waypoints.count(waypoint) * waypoint
    return new_waypoint_list


def part1(input_file: Path) -> int:
    """Solution 2026 / day 2 part 1."""
    waypoints = aoc.Loader(input_file).text()
    current_waypoint, total_steps = "r", 0
    for next_waypoint in waypoints:
        total_steps += steps_to_waypoint(current_waypoint, next_waypoint)
        current_waypoint = next_waypoint
    return total_steps


def part2(input_file: Path) -> int:
    """Solution 2026 / day 2 part 2."""
    waypoints = aoc.Loader(input_file).text()
    new_waypoint_list = sort_waypoint_list(waypoints)
    current_waypoint, total_steps = "r", 0
    for next_waypoint in new_waypoint_list:
        total_steps += steps_to_waypoint(current_waypoint, next_waypoint)
        current_waypoint = next_waypoint
    return total_steps


example_files: list[Path] = aoc.DATA.examples[(YEAR, DAY)]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]


if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
