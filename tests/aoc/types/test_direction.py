"""Tests for Direction class."""

import copy

import pytest

from aoc.types import Coordinate, Direction


def test_members_are_clockwise():
    """Test that iterating gives the four directions clockwise, starting with up."""
    assert list(Direction) == [Direction.UP, Direction.RIGHT, Direction.DOWN, Direction.LEFT]


def test_synonyms():
    """Test that the compass names are the same members as the Cartesian ones."""
    assert Direction.NORTH is Direction.UP
    assert Direction.EAST is Direction.RIGHT
    assert Direction.SOUTH is Direction.DOWN
    assert Direction.WEST is Direction.LEFT


def test_is_a_coordinate():
    """Test that a direction is a Coordinate that equals and hashes like its step."""
    assert isinstance(Direction.UP, Coordinate)
    assert Direction.UP == (0, -1)
    assert hash(Direction.UP) == hash((0, -1))
    assert {(0, -1): "up"}[Direction.UP] == "up"
    assert Direction.RIGHT.x == 1


def test_move_by_adding():
    """Test that moving is adding the direction to a position."""
    assert Coordinate(2, 2) + Direction.NORTH == (2, 1)
    assert (2, 2) + Direction.EAST == (3, 2)
    assert Coordinate(2, 2) + Direction.DOWN * 3 == (2, 5)


def test_lookup_from_step():
    """Test that a direction can be found from the step between two positions."""
    assert Direction(Coordinate(4, 4) - Coordinate(4, 5)) is Direction.UP
    assert Direction((-1, 0)) is Direction.LEFT


def test_turn_left():
    """Test that the turn_left method returns the correct direction."""
    assert Direction.NORTH.turn_left() is Direction.WEST
    assert Direction.EAST.turn_left() is Direction.NORTH
    assert Direction.DOWN.turn_left() is Direction.EAST


def test_turn_right():
    """Test that the turn_right method returns the correct direction."""
    assert Direction.NORTH.turn_right() is Direction.EAST
    assert Direction.WEST.turn_right() is Direction.NORTH
    assert Direction.DOWN.turn_right() is Direction.WEST


def test_opposite():
    """Test that opposite points the other way."""
    for direction in Direction:
        assert direction.opposite() == -direction
    assert Direction.UP.opposite() is Direction.DOWN


@pytest.mark.parametrize(
    "label,expected",
    [
        ("^", Direction.UP),
        (">", Direction.RIGHT),
        ("v", Direction.DOWN),
        ("<", Direction.LEFT),
        ("U", Direction.UP),
        ("L", Direction.LEFT),
        ("N", Direction.NORTH),
        ("W", Direction.WEST),
    ],
)
def test_from_label(label, expected):
    """Test the default labels."""
    assert Direction.from_label(label) is expected


def test_from_label_custom_mapping():
    """Test that a custom mapping replaces the default labels."""
    mapping = {"0": Direction.RIGHT, "1": Direction.DOWN}
    assert Direction.from_label("1", mapping) is Direction.DOWN
    with pytest.raises(KeyError):
        Direction.from_label("^", mapping)


def test_from_label_unknown():
    """Test that an unknown label raises a KeyError."""
    with pytest.raises(KeyError):
        Direction.from_label("x")


def test_string_forms():
    """Test the representation and the string of a direction."""
    assert repr(Direction.NORTH) == "Direction.UP"
    assert str(Direction.LEFT) == "LEFT"


def test_copy_keeps_member():
    """Test that copying a direction gives the same member."""
    assert copy.deepcopy(Direction.UP) is Direction.UP
