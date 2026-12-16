"""Tests for the `dijkstra` function."""

from aoc import Coordinate, Direction, Grid, dijkstra

WEIGHTED = {
    "a": [("b", 1), ("c", 5)],
    "b": [("c", 1), ("d", 7)],
    "c": [("d", 1)],
    "d": [],
}

REINDEER = """\
#######
#....E#
#.###.#
#S....#
#######"""


def test_cheapest_route():
    """Test that the cheapest route is found, not the shortest in steps."""
    result = dijkstra("a", WEIGHTED, "d")
    assert result.cost == 3
    assert result.path() == ["a", "b", "c", "d"]


def test_without_goal():
    """Test that without a goal the cheapest cost to every state is computed."""
    assert dijkstra("a", WEIGHTED).distances == {"a": 0, "b": 1, "c": 2, "d": 3}


def test_cost_function():
    """Test bare neighbours with a separate cost function."""
    heights = Grid.from_text("19\n11", int)
    result = dijkstra(
        Coordinate(0, 0),
        heights.neighbors,
        (1, 0),
        cost=lambda _, position: heights[position],
    )
    assert result.cost == 9
    result = dijkstra(Coordinate(0, 0), heights.neighbors, (1, 1), cost=lambda _, p: heights[p])
    assert result.cost == 2


def test_heuristic_gives_same_cost():
    """Test that A* with an admissible heuristic finds the same cost."""
    grid = Grid.filled(20, 20)
    end = Coordinate(19, 0)
    plain = dijkstra(Coordinate(0, 0), grid.neighbors, end, cost=lambda a, b: 1)
    astar = dijkstra(
        Coordinate(0, 0),
        grid.neighbors,
        end,
        cost=lambda a, b: 1,
        heuristic=lambda position: position.manhattan(end),
    )
    assert plain.cost == astar.cost == 19
    assert len(astar.distances) < len(plain.distances)


def reindeer_moves(maze: Grid):
    """Return a neighbour function for (position, direction) with costly turns."""

    def moves(state: tuple[Coordinate, Direction]):
        position, direction = state
        ahead = position + direction
        if maze[ahead] != "#":
            yield (ahead, direction), 1
        yield (position, direction.turn_left()), 1000
        yield (position, direction.turn_right()), 1000

    return moves


def test_state_with_direction_and_all_paths():
    """Test a (position, direction) search where turning costs 1000."""
    maze = Grid.from_text(REINDEER)
    end = maze.find("E")
    result = dijkstra(
        (maze.find("S"), Direction.EAST),
        reindeer_moves(maze),
        lambda state: state[0] == end,
        all_paths=True,
    )
    assert result.cost == 1006
    tiles = {position for position, _ in result.best_states()}
    assert len(tiles) == 7


def test_all_paths_collects_equal_routes():
    """Test that every route with the optimal cost is kept."""
    graph = {"s": [("a", 2), ("b", 1)], "a": [("g", 1)], "b": [("g", 2), ("x", 1)], "x": []}
    result = dijkstra("s", graph, "g", all_paths=True)
    assert result.cost == 3
    assert result.best_states() == {"s", "a", "b", "g"}


def test_unorderable_states_do_not_crash():
    """Test that states which cannot be compared still work, thanks to the tie counter."""
    graph = {1j: [(2j, 1), (3j, 1)], 2j: [(4j, 1)], 3j: [(4j, 1)], 4j: []}
    assert dijkstra(1j, graph, 4j, all_paths=True).cost == 2
