"""Functions to find the neighbours of a point in any dimension."""

from collections.abc import Sequence
from functools import cache
from itertools import product

from .point import Point, point


@cache
def offsets(dimensions: int = 2, diagonals: bool = False) -> tuple[Point, ...]:
    """
    Return the steps to all neighbours of a point.

    Without diagonals only one axis changes per step, which gives 2 * dimensions steps
    (4 in 2D, 6 in 3D). With diagonals every combination of -1, 0 and 1 is allowed, which
    gives 3 ** dimensions - 1 steps (8 in 2D, 26 in 3D). The result is cached.

    Parameters
    ----------
    dimensions : int, optional
        The number of axes, by default 2.
    diagonals : bool, optional
        Include the diagonal steps, by default False.

    Returns
    -------
    tuple[Coordinate or tuple[int, ...], ...]
        The steps.
    """
    limit = dimensions if diagonals else 1
    return tuple(
        point(delta)
        for delta in product((-1, 0, 1), repeat=dimensions)
        if 0 < sum(map(abs, delta)) <= limit
    )


def neighbors(position: Sequence[int], diagonals: bool = False) -> list[Point]:
    """
    Return the neighbours of a point of any dimension, for example a cube in 3D.

    Parameters
    ----------
    position : Sequence[int]
        The point.
    diagonals : bool, optional
        Include the diagonal neighbours, by default False.

    Returns
    -------
    list[Coordinate or tuple[int, ...]]
        The neighbouring points.
    """
    return [
        point(a + b for a, b in zip(position, delta, strict=True))
        for delta in offsets(len(position), diagonals)
    ]
