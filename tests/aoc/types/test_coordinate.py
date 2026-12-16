"""Tests for Coordinate class."""

import copy
import pickle

from aoc.types import DIAGONAL, ORTHOGONAL, SURROUNDING, Coordinate


def test_is_a_tuple():
    """Test that a coordinate equals, hashes and unpacks like a plain tuple."""
    c = Coordinate(3, 4)
    assert c == (3, 4)
    assert hash(c) == hash((3, 4))
    assert (3, 4) in {c}
    x, y = c
    assert (x, y) == (c.x, c.y) == (3, 4)


def test_arithmetic_returns_coordinates():
    """Test that arithmetic works with tuples on either side and gives coordinates."""
    c = Coordinate(1, 2)
    for result in (c + (3, 4), (3, 4) + c, c - (1, 1), (5, 5) - c, c * 2, 2 * c, -c):
        assert isinstance(result, Coordinate)

    assert c + (3, 4) == (4, 6)
    assert (3, 4) + c == (4, 6)
    assert c - (1, 1) == (0, 1)
    assert (5, 5) - c == (4, 3)
    assert c * 3 == 3 * c == (3, 6)
    assert -c == (-1, -2)


def test_adding_a_tuple_never_concatenates():
    """Test that tuple + Coordinate is a vector addition, not a 4-tuple."""
    assert len((1, 1) + Coordinate(2, 2)) == 2


def test_wrap_around():
    """Test that modulo wraps a coordinate around a (width, height) area."""
    assert Coordinate(-1, 12) % (10, 7) == (9, 5)


def test_neighbors_default_orthogonal():
    """Test that neighbors gives the four orthogonal neighbours, clockwise from up."""
    assert Coordinate(5, 5).neighbors() == [(5, 4), (6, 5), (5, 6), (4, 5)]
    assert Coordinate(5, 5).neighbors() == Coordinate(5, 5).neighbors(ORTHOGONAL)


def test_neighbors_custom_deltas():
    """Test that other deltas give other neighbourhoods."""
    c = Coordinate(0, 0)
    assert set(c.neighbors(DIAGONAL)) == {(1, -1), (1, 1), (-1, 1), (-1, -1)}
    assert len(set(c.neighbors(SURROUNDING))) == 8
    assert c.neighbors([(2, 1)]) == [(2, 1)]


def test_manhattan():
    """Test the Manhattan distance to the origin and to another point."""
    assert Coordinate(3, -4).manhattan() == 7
    assert Coordinate(1, 1).manhattan((4, 5)) == 7


def test_turns():
    """Test that turning rotates the vector with the y-axis pointing down."""
    up = Coordinate(0, -1)
    assert up.turn_right() == (1, 0)
    assert up.turn_left() == (-1, 0)
    assert up.turn_right().turn_right().turn_right().turn_right() == up


def test_copy_and_pickle():
    """Test that copying and pickling keep the coordinate."""
    c = Coordinate(1, 2)
    assert copy.deepcopy(c) == c
    assert isinstance(copy.copy(c), Coordinate)
    assert pickle.loads(pickle.dumps(c)) == c


def test_repr():
    """Test the short representation."""
    assert repr(Coordinate(1, -2)) == "<1, -2>"
