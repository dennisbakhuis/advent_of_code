"""Function to create a point of any dimension."""

from collections.abc import Iterable

from ..types import Coordinate

Point = tuple[int, ...]


def point(values: Iterable[int]) -> Point:
    """
    Create a point from its components.

    The geometry functions work in any dimension. To stay consistent with the rest of the
    library, a 2D point becomes a Coordinate and any other dimension a plain tuple.

    Parameters
    ----------
    values : Iterable[int]
        The components of the point.

    Returns
    -------
    Coordinate or tuple[int, ...]
        The point.
    """
    values = tuple(values)
    return Coordinate(*values) if len(values) == 2 else values
