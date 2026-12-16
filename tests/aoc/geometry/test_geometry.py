"""Tests for the geometry functions."""

import pytest

from aoc import Coordinate
from aoc.geometry import (
    boundary_points,
    bounding_box,
    diamond,
    interior_points,
    line,
    manhattan,
    neighbors,
    offsets,
    point,
    polygon_area,
)


def test_point_type_depends_on_dimension():
    """Test that 2D points become a Coordinate and others a plain tuple."""
    assert isinstance(point([1, 2]), Coordinate)
    assert type(point([1, 2, 3])) is tuple


def test_manhattan():
    """Test the distance in several dimensions."""
    assert manhattan((1, -2)) == 3
    assert manhattan((1, 2, 3), (4, 0, 3)) == 5


@pytest.mark.parametrize(
    "dimensions,diagonals,count",
    [(2, False, 4), (2, True, 8), (3, False, 6), (3, True, 26), (4, False, 8)],
)
def test_offsets_count(dimensions, diagonals, count):
    """Test the number of neighbour steps per dimension."""
    assert len(offsets(dimensions, diagonals)) == count


def test_neighbors_3d():
    """Test the six face neighbours of a cube."""
    assert set(neighbors((0, 0, 0))) == {
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0),
        (0, -1, 0),
        (0, 0, 1),
        (0, 0, -1),
    }


def test_bounding_box():
    """Test the minimum and maximum per axis."""
    assert bounding_box([(1, 5), (3, -2), (2, 2)]) == ((1, -2), (3, 5))
    assert bounding_box([(1, 2, 3)]) == ((1, 2, 3), (1, 2, 3))
    with pytest.raises(ValueError):
        bounding_box([])


def test_diamond():
    """Test the offsets within a Manhattan distance."""
    assert set(diamond(1)) == {(0, -1), (-1, 0), (1, 0), (0, 1)}
    assert len(diamond(2)) == 12
    assert len(diamond(2, minimum=2)) == 8
    assert (0, 0) in diamond(1, minimum=0)


def test_line():
    """Test horizontal, vertical, diagonal and 3D lines."""
    assert line((0, 0), (3, 0)) == [(0, 0), (1, 0), (2, 0), (3, 0)]
    assert line((2, 2), (2, 0)) == [(2, 2), (2, 1), (2, 0)]
    assert line((0, 2), (2, 0)) == [(0, 2), (1, 1), (2, 0)]
    assert line((1, 1, 1), (1, 1, 3)) == [(1, 1, 1), (1, 1, 2), (1, 1, 3)]
    assert line((4, 4), (4, 4)) == [(4, 4)]
    with pytest.raises(ValueError):
        line((0, 0), (2, 1))


def test_polygon():
    """Test area, boundary and interior of a rectangle and a triangle."""
    rectangle = [(0, 0), (6, 0), (6, 5), (0, 5)]
    assert polygon_area(rectangle) == 30
    assert boundary_points(rectangle) == 22
    assert interior_points(rectangle) == 20

    triangle = [(0, 0), (4, 0), (0, 4)]
    assert polygon_area(triangle) == 8
    assert polygon_area(triangle[::-1]) == 8
    assert interior_points(triangle) == 3
