"""AoC 2026 - Day 3."""

from collections import defaultdict
from itertools import combinations
from pathlib import Path

import aoc  # AoC helpers

YEAR = 2026
DAY = 3


def find_squares(
    tree_locations: set[aoc.Coordinate],
    axis_aligned_only: bool = True,
) -> list[tuple[aoc.Coordinate]]:
    """
    Find all sets of coordinates that form squares.

    First we pair all coordinates into lines, calculate the mid point and the squared distance.
    Squares share the same midpoint and distance for two diagonals that are perpendicular.

    Some tricks here:
      - combinations() only returns if a combination can be made so if a (midpoint,distance) only has one diagonal, it igonres it.
      - frozenset makes sure that order of does not matter and drop duplicates of coordinate combinations.
    """
    diagonals = defaultdict(list)
    for p1, p2 in combinations(tree_locations, 2):
        (x1, y1), (x2, y2) = p1, p2
        midpoint = (x1 + x2, y1 + y2)
        distance = (x1 - x2) ** 2 + (y1 - y2) ** 2
        diagonals[(midpoint, distance)].append((p1, p2))

    squares = set()
    for pairs in diagonals.values():
        for (a, b), (c, d) in combinations(pairs, 2):
            v1 = (a[0] - b[0], a[1] - b[1])
            v2 = (c[0] - d[0], c[1] - d[1])
            if v1[0] * v2[0] + v1[1] * v2[1] == 0 and (
                not axis_aligned_only
                or (len({a[0], b[0], c[0], d[0]}) == 2 and len({a[1], b[1], c[1], d[1]}) == 2)
            ):
                squares.add(frozenset((a, b, c, d)))

    return [tuple(square) for square in squares]


def part1(input_file: Path) -> int:
    """Solution 2026 / day 3 part 1."""
    tree_locations = aoc.Loader(input_file).grid().find_all("#")
    squares = find_squares(tree_locations)
    return len(squares)


def part2(input_file: Path) -> int:
    """Solution 2026 / day 3 part 2."""
    tree_locations = aoc.Loader(input_file).grid().find_all("#")
    squares = find_squares(tree_locations, axis_aligned_only=False)
    return len(squares)


example_files: list[Path] = aoc.DATA.examples[(YEAR, DAY)]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
