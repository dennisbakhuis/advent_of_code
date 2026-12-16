"""AoC 2024 - Day 16."""

from pathlib import Path

import aoc  # AoC helpers
from aoc.search import SearchResult
from aoc.types import Coordinate, Direction

YEAR = 2024
DAY = 16

State = tuple[Coordinate, Direction]


def find_best_routes(input_file: Path) -> SearchResult[State]:
    """
    Find the cheapest routes through the maze for the reindeer.

    The state is the position together with the direction the reindeer faces. A step
    forward costs 1 and turning on the spot costs 1000, so the turns are just extra edges
    in the graph.

    Parameters
    ----------
    input_file : Path
        The maze.

    Returns
    -------
    SearchResult[State]
        The search with all cheapest routes to the end tile.
    """
    maze = aoc.Loader(input_file).grid()
    end = maze.find("E")

    def moves(state: State) -> list[tuple[State, int]]:
        position, direction = state
        next_moves = [
            ((position, direction.turn_left()), 1000),
            ((position, direction.turn_right()), 1000),
        ]
        if maze[position + direction] != "#":
            next_moves.append(((position + direction, direction), 1))

        return next_moves

    start = (maze.find("S"), Direction.EAST)
    return aoc.dijkstra(start, moves, lambda state: state[0] == end, all_paths=True)


def part1(input_file: Path) -> int:
    """Solution 2024 / day 16 part 1."""
    cost = find_best_routes(input_file).cost
    assert cost is not None
    return cost


def part2(input_file: Path) -> int:
    """Solution 2024 / day 16 part 2."""
    best_states = find_best_routes(input_file).best_states()
    tiles = {position for position, _ in best_states}

    return len(tiles)


example_file_1: Path = aoc.DATA.example_files[(YEAR, DAY)][1]
example_file_2: Path = aoc.DATA.example_files[(YEAR, DAY)][2]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 7036
ANSWER_EXAMPLE_PART_2 = 64
ANSWER_INPUT_PART_1 = 75416
ANSWER_INPUT_PART_2 = 476

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
