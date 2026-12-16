"""Function to find the smallest box around a set of points."""

from collections.abc import Iterable, Sequence

from .point import Point, point


def bounding_box(points: Iterable[Sequence[int]]) -> tuple[Point, Point]:
    """
    Return the smallest box that contains all points, in any dimension.

    Parameters
    ----------
    points : Iterable[Sequence[int]]
        The points; there must be at least one.

    Returns
    -------
    lowest : Coordinate or tuple[int, ...]
        The minimum per axis.
    highest : Coordinate or tuple[int, ...]
        The maximum per axis (inclusive).
    """
    axes = list(zip(*points, strict=True))
    if not axes:
        raise ValueError("Cannot compute the bounding box of no points.")

    return point(map(min, axes)), point(map(max, axes))
