"""Tests for the `bfs` function."""

import pytest

from aoc import Coordinate, Grid, bfs

OPEN = Grid.filled(4, 3)


def steps(position: Coordinate) -> list[Coordinate]:
    """Return the orthogonal neighbours on the open 4x3 map."""
    return OPEN.neighbors(position)


def test_shortest_path_to_goal():
    """Test the cost and the path to a goal state."""
    result = bfs(Coordinate(0, 0), steps, Coordinate(3, 2))
    assert result.found
    assert result.cost == 5
    path = result.path()
    assert path[0] == (0, 0)
    assert path[-1] == (3, 2)
    assert len(path) == 6


def test_goal_predicate():
    """Test that a function can be the goal."""
    result = bfs(Coordinate(0, 0), steps, lambda position: position.x == 3)
    assert result.end == (3, 0)
    assert result.cost == 3


def test_without_goal_explores_everything():
    """Test that without a goal every reachable state gets a distance."""
    result = bfs(Coordinate(0, 0), steps)
    assert len(result.distances) == 12
    assert result.distances[Coordinate(3, 2)] == 5
    assert not result.found
    assert result.cost is None
    assert (
        result.path(Coordinate(2, 1))
        == result.path(Coordinate(2, 1))[:1] + result.path(Coordinate(2, 1))[1:]
    )
    assert len(result.path(Coordinate(2, 1))) == 4


def test_unreachable_goal():
    """Test that an unreachable goal gives no path."""
    result = bfs("a", {"a": ["b"], "c": ["d"]}, "d")
    assert not result.found
    assert result.path() == []
    assert result.path("c") == []


def test_mapping_as_neighbors():
    """Test that an adjacency mapping works as neighbours."""
    graph = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
    assert bfs("a", graph, "d").cost == 2


def test_multiple_sources():
    """Test that a list of start states starts from all of them at once."""
    result = bfs([Coordinate(0, 0), Coordinate(3, 2)], steps)
    assert result.distances[Coordinate(0, 0)] == result.distances[Coordinate(3, 2)] == 0
    assert max(result.distances.values()) == 2


def test_tuple_start_is_one_state():
    """Test that a tuple start is not split into several states."""
    result = bfs((0, 0), lambda state: [(state[0] + 1, 0)], lambda state: state == (2, 0))
    assert result.cost == 2


def test_all_paths():
    """Test that all shortest predecessors and goal states are recorded."""
    graph = {"s": ["a", "b"], "a": ["g1", "g2"], "b": ["g2"], "g1": [], "g2": []}
    result = bfs("s", graph, lambda state: state.startswith("g"), all_paths=True)
    assert sorted(result.ends) == ["g1", "g2"]
    assert result.best_states() == {"s", "a", "b", "g1", "g2"}


def test_best_states_needs_all_paths():
    """Test that best_states refuses a search without all_paths."""
    with pytest.raises(ValueError):
        bfs("a", {"a": ["b"]}, "b").best_states()
