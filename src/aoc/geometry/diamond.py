"""Function to get all 2D offsets within a Manhattan distance."""

from ..types import Coordinate


def diamond(radius: int, minimum: int = 1) -> list[Coordinate]:
    """
    Return all 2D offsets whose Manhattan length is between minimum and radius.

    The offsets form a diamond shape around the origin. Use them as deltas, for example to
    find every cell within reach of a cheat or the area covered by a sensor.

    Parameters
    ----------
    radius : int
        The largest Manhattan length.
    minimum : int, optional
        The smallest Manhattan length, by default 1 (which leaves out the origin).

    Returns
    -------
    list[Coordinate]
        The offsets, row by row.
    """
    return [
        Coordinate(dx, dy)
        for dy in range(-radius, radius + 1)
        for dx in range(abs(dy) - radius, radius - abs(dy) + 1)
        if abs(dx) + abs(dy) >= minimum
    ]
