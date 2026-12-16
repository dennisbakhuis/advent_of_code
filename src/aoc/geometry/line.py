"""Function to get the points on a straight line."""

from collections.abc import Sequence

from .point import Point, point


def line(start: Sequence[int], end: Sequence[int]) -> list[Point]:
    """
    Return all points from start to end, both included, in any dimension.

    Every step moves -1, 0 or +1 on each axis. This covers horizontal, vertical and 45
    degree lines, which is what the puzzles use (vents, rock paths, numbers on a map).

    Parameters
    ----------
    start : Sequence[int]
        The first point.
    end : Sequence[int]
        The last point.

    Returns
    -------
    list[Coordinate or tuple[int, ...]]
        The points on the line, in order.

    Raises
    ------
    ValueError
        If the line is not straight or diagonal at 45 degrees.
    """
    deltas = [b - a for a, b in zip(start, end, strict=True)]
    length = max(map(abs, deltas), default=0)
    if any(delta not in (0, length, -length) for delta in deltas):
        raise ValueError(f"No straight or 45 degree line from {start} to {end}.")

    steps = [(delta > 0) - (delta < 0) for delta in deltas]
    return [
        point(a + step * i for a, step in zip(start, steps, strict=True)) for i in range(length + 1)
    ]
