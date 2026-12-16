"""Functions to measure a polygon on integer coordinates."""

from collections.abc import Sequence
from math import gcd


def _edges(vertices: Sequence[Sequence[int]]):
    """Yield every edge as a pair of vertices, including the one closing the loop."""
    return zip(vertices, [*vertices[1:], vertices[0]], strict=True)


def polygon_area(vertices: Sequence[Sequence[int]]) -> float:
    """
    Return the area enclosed by a polygon, using the shoelace formula.

    The shoelace formula sums the cross product of every edge. It works for any simple
    polygon, also when it is not convex.

    Parameters
    ----------
    vertices : Sequence[Sequence[int]]
        The corners of the polygon, in order (either way round). The first one does not need
        to be repeated at the end.

    Returns
    -------
    float
        The area, measured between the vertex points.
    """
    twice_area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in _edges(vertices))
    return abs(twice_area) / 2


def boundary_points(vertices: Sequence[Sequence[int]]) -> int:
    """
    Return the number of integer points on the edges of a polygon.

    Each edge from (x1, y1) to (x2, y2) holds gcd(|dx|, |dy|) points when the start point
    is left out, so summing over the edges counts every corner once.

    Parameters
    ----------
    vertices : Sequence[Sequence[int]]
        The corners of the polygon, in order.

    Returns
    -------
    int
        The number of points on the boundary.
    """
    return sum(abs(gcd(x2 - x1, y2 - y1)) for (x1, y1), (x2, y2) in _edges(vertices))


def interior_points(vertices: Sequence[Sequence[int]]) -> int:
    """
    Return the number of integer points strictly inside a polygon.

    Uses Pick's theorem, area = inside + boundary / 2 - 1, turned around. Add
    boundary_points() to get the cells of a dug-out loop including its edge.

    Parameters
    ----------
    vertices : Sequence[Sequence[int]]
        The corners of the polygon, in order.

    Returns
    -------
    int
        The number of points inside, the boundary excluded.
    """
    return round(polygon_area(vertices) - boundary_points(vertices) / 2 + 1)
