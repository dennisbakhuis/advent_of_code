"""Tests for Grid class."""

import pytest

from aoc import bfs
from aoc.types import DIAGONAL, SURROUNDING, Coordinate, Grid

MAZE = """\
#####
#S..#
#.#E#
#####"""


@pytest.fixture
def maze() -> Grid:
    """Return a small maze."""
    return Grid.from_text(MAZE)


def test_from_text(maze: Grid):
    """Test the size and the cells of a grid made from text."""
    assert (maze.width, maze.height) == (5, 4)
    assert len(maze) == 20
    assert maze[1, 1] == "S"
    assert maze[Coordinate(3, 2)] == "E"
    assert all(isinstance(position, Coordinate) for position in maze)


def test_from_text_convert():
    """Test that characters can be converted while loading."""
    heights = Grid.from_text("01\n23", int)
    assert heights[1, 1] == 3


def test_short_rows_are_padded():
    """Test that short rows are padded with the fill value."""
    grid = Grid(["ab", "c"], fill=".")
    assert grid.width == 2
    assert grid[1, 1] == "."


def test_dict_operations(maze: Grid):
    """Test reading outside, membership and writing."""
    assert maze.get((-1, 0), "~") == "~"
    assert (4, 3) in maze
    assert (5, 3) not in maze
    maze[2, 1] = "#"
    assert maze[2, 1] == "#"


def test_filled_and_from_points():
    """Test the two other ways to create a grid."""
    assert str(Grid.filled(3, 2)) == "...\n..."
    assert str(Grid.from_points([(0, 0), (2, 1)])) == "#..\n..#"
    assert Grid.from_points([(0, 0)], width=3, height=2).width == 3


def test_bounds(maze: Grid):
    """Test the bounds as (min_x, min_y, max_x, max_y)."""
    assert maze.bounds == (0, 0, 4, 3)


def test_find(maze: Grid):
    """Test that find gives the first position holding a value."""
    assert maze.find("S") == (1, 1)
    assert maze.find("#") == (0, 0)
    with pytest.raises(ValueError):
        maze.find("X")


def test_find_all(maze: Grid):
    """Test that find_all gives a set with the positions of one or more values."""
    assert maze.find_all(".") == {(1, 2), (2, 1), (3, 1)}
    assert maze.find_all("S", "E") == {(1, 1), (3, 2)}
    assert maze.find_all("X") == set()


def test_groups():
    """Test that groups collects the positions per value."""
    grid = Grid.from_text("a.b\n.a.")
    assert grid.groups() == {"a": [(0, 0), (1, 1)], "b": [(2, 0)]}
    assert set(grid.groups(ignore=())) == {"a", "b", "."}


def test_neighbors_stay_inside(maze: Grid):
    """Test that only neighbours on the map are returned."""
    assert set(maze.neighbors((0, 0))) == {(1, 0), (0, 1)}
    assert set(maze.neighbors((0, 0), SURROUNDING)) == {(1, 0), (0, 1), (1, 1)}
    assert maze.neighbors((0, 0), DIAGONAL) == [(1, 1)]


def test_ray(maze: Grid):
    """Test walking in a straight line until the edge or a maximum length."""
    assert list(maze.ray((1, 1), (1, 0))) == [(1, 1), (2, 1), (3, 1), (4, 1)]
    assert list(maze.ray((1, 1), (1, 1), length=2)) == [(1, 1), (2, 2)]
    assert list(maze.ray((9, 9), (1, 0))) == []


def test_graph(maze: Grid):
    """Test that the graph links the open cells and works with bfs."""
    graph = maze.graph()
    assert set(graph) == {(1, 1), (2, 1), (3, 1), (1, 2), (3, 2)}
    assert set(graph[Coordinate(1, 1)]) == {(2, 1), (1, 2)}
    assert bfs(maze.find("S"), graph, maze.find("E")).cost == 3


def test_graph_with_edge_rule():
    """Test that an edge rule removes steps, for example only climbing by one."""
    heights = Grid.from_text("0123\n9994", int)
    graph = heights.graph(walls=(), edge=lambda a, b: heights[b] == heights[a] + 1)
    assert bfs(Coordinate(0, 0), graph, Coordinate(3, 1)).cost == 4
    assert graph[Coordinate(2, 0)] == [(3, 0)]


def test_regions():
    """Test that equal values that touch form one region."""
    grid = Grid.from_text("AAB\nBAB")
    regions = sorted((value, sorted(positions)) for value, positions in grid.regions())
    assert regions == [
        ("A", [(0, 0), (1, 0), (1, 1)]),
        ("B", [(0, 1)]),
        ("B", [(2, 0), (2, 1)]),
    ]


def test_rows_columns_transpose():
    """Test the row and column views and the transpose."""
    grid = Grid.from_text("ab\ncd\nef")
    assert grid.rows() == [["a", "b"], ["c", "d"], ["e", "f"]]
    assert grid.columns() == [["a", "c", "e"], ["b", "d", "f"]]
    assert str(grid.transpose()) == "ace\nbdf"


def test_rotate():
    """Test quarter turns in both directions."""
    grid = Grid.from_text("ab\ncd\nef")
    assert str(grid.rotate()) == "eca\nfdb"
    assert grid.rotate(4) == grid
    assert grid.rotate(-1) == grid.rotate(3)
    assert grid.rotate(2).rotate(2) == grid


def test_map():
    """Test that map converts every value into a new grid."""
    assert Grid.from_text("12\n34").map(int)[1, 1] == 4


def test_copy_is_independent(maze: Grid):
    """Test that a copy keeps size and type, and changes do not leak back."""
    clone = maze.copy()
    clone[1, 1] = "."
    assert maze[1, 1] == "S"
    assert isinstance(clone, Grid)
    assert (clone.width, clone.height) == (maze.width, maze.height)


def test_key(maze: Grid):
    """Test that key is a hashable snapshot that follows the content."""
    before = maze.key()
    assert hash(before) == hash(maze.copy().key())
    maze[2, 1] = "#"
    assert maze.key() != before


def test_str_and_repr(maze: Grid):
    """Test that str prints the map and repr only the size."""
    assert str(maze) == MAZE
    assert repr(maze) == "Grid(5x4)"
