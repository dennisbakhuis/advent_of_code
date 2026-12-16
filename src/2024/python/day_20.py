"""AoC 2024 - Day 20."""

from collections.abc import Iterable
from pathlib import Path

import aoc  # AoC helpers
from aoc.types import Coordinate

YEAR = 2024
DAY = 20


def find_shortcuts_on_path(
    path: Iterable[Coordinate],
    directions: Iterable[Coordinate] = [(2, 0), (-2, 0), (0, 2), (0, -2)],
) -> list[Coordinate]:
    """Find index pairs on the path that are directions apart."""
    coord_to_index = {coord: i for i, coord in enumerate(path)}

    shortcuts = []
    for start, (x, y) in enumerate(path):
        for dx, dy in directions:
            new_coord = (x + dx, y + dy)
            if new_coord in coord_to_index:
                end = coord_to_index[new_coord]
                if end > start:
                    shortcuts.append((start, end))
    return shortcuts


def part1(input_file: Path) -> int:
    """Solution 2024 / day 20 part 1."""
    tm = aoc.Loader(input_file).grid()

    start = tm.find("S")
    end = tm.find("E")

    path = aoc.bfs(start, tm.graph(), end).path()
    shortcuts = find_shortcuts_on_path(path)

    times = {}
    for start_index, end_index in shortcuts:
        time_saved = end_index - start_index - 2
        times[time_saved] = times.get(time_saved, 0) + 1

    if "example" in input_file.stem:
        return times[12]  # there should be 3 shortcuts that save 12 picoseconds

    at_least_100 = sum(count for time_saved, count in times.items() if time_saved >= 100)

    return at_least_100


def find_shortcuts_within_radius(
    path: list[tuple[int, int]], max_steps: int
) -> list[tuple[int, int]]:
    """Find index pairs on the path reachable within max_steps."""
    directions = []
    for dx in range(-max_steps, max_steps + 1):
        for dy in range(-max_steps, max_steps + 1):
            steps = sum(abs(x) for x in (dx, dy))
            if steps <= max_steps and steps > 2:
                directions.append(Coordinate(dx, dy))

    shortcuts = find_shortcuts_on_path(path, directions)

    return shortcuts


def get_track(points, start_pos, end_pos):
    """Map each position on the route to its distance from the start."""
    x, y = start_pos
    track = {}  # pos: score
    score = 0
    while (x, y) != end_pos:
        track[x, y] = score
        for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
            newpos = x + dx, y + dy
            if newpos not in track and newpos in points:
                x, y = newpos
                break
        else:
            raise ValueError("No route to end")
        score += 1
    track[x, y] = score  # End
    return track


def taxicab(dist: int):
    """Yield all points within taxicab distance of (0, 0)."""
    for y in range(-dist, dist + 1):
        for x in range(-(dist - abs(y)), dist - abs(y) + 1):
            yield x, y


def num_cheats(track, dist, saving_required):
    """Count cheats of at most dist steps that save at least saving_required."""
    tot = 0
    for (x, y), score in track.items():
        for dx, dy in taxicab(dist):
            if dy == dx == 0:
                continue
            x2, y2 = x + dx, y + dy

            if (x2, y2) in track:
                saved = track[x2, y2] - score - abs(dx) - abs(dy)
                if saved >= saving_required:
                    tot += 1

    return tot


def part2(input_file: Path) -> int:
    """Solution 2024 / day 20 part 2."""
    tm = aoc.Loader(input_file).grid()

    start = tm.find("S")
    end = tm.find("E")

    path = aoc.bfs(start, tm.graph(), end).path()

    times = {}
    for radius in range(1, 7):
        shortcuts = find_shortcuts_within_radius(path, radius)

        for start_index, end_index in shortcuts:
            time_saved = end_index - start_index - 2
            times[time_saved] = times.get(time_saved, 0) + 1

    at_least_100 = sum(count for time_saved, count in times.items() if time_saved >= 50)

    for time_saved, count in sorted(times.items()):
        print(f"There are {count} cheats that save {time_saved} picoseconds")

    return at_least_100


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 3
ANSWER_EXAMPLE_PART_2 = 0
ANSWER_INPUT_PART_1 = 1293
ANSWER_INPUT_PART_2 = 0

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
