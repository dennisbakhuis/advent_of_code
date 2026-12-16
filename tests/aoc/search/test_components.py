"""Tests for the `components` function."""

from aoc import SURROUNDING, Coordinate, components


def test_orthogonal_by_default():
    """Test that 2D points connect orthogonally by default."""
    groups = components([(0, 0), (0, 1), (1, 1), (3, 3), (4, 4)])
    assert sorted(map(len, groups)) == [1, 1, 3]


def test_diagonal_neighbours():
    """Test that a neighbour function can also connect diagonally."""
    points = [Coordinate(0, 0), Coordinate(1, 1), Coordinate(3, 3)]
    groups = components(points, lambda point: point.neighbors(SURROUNDING))
    assert sorted(map(len, groups)) == [1, 2]


def test_keeps_original_nodes():
    """Test that the groups hold the original node objects."""
    points = [Coordinate(0, 0), Coordinate(1, 0)]
    (group,) = components(points)
    assert all(isinstance(point, Coordinate) for point in group)


def test_mapping_and_ignored_neighbours():
    """Test a mapping and that neighbours outside the nodes are ignored."""
    graph = {"a": ["b", "x"], "b": ["a"], "c": ["x"]}
    groups = components("abc", graph)
    assert sorted(map(sorted, groups)) == [["a", "b"], ["c"]]


def test_empty():
    """Test that no nodes give no groups."""
    assert components([]) == []
