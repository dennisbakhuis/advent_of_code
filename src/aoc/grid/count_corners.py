"""Function to count the corners of a set of coordinates."""

from collections.abc import Iterable

from ..types import DIAGONAL, Coordinate


def count_corners(
    coordinates: Iterable[Coordinate],
    style: str = "minecraft",
) -> int:
    """
    Count the corners of the shape formed by a set of filled unit squares.

    A closed shape has as many corners as straight sides, so this also counts the sides.
    Instead of walking around the outline, every cell checks its four diagonal directions:

    - outer corner: both orthogonal neighbours towards that diagonal are empty
    - inner corner: both are filled, but the diagonal cell itself is empty

    As every corner is found from exactly one cell, holes and separate groups need no
    special treatment: all their corners are counted too.

    Styles implemented:
    - "minecraft": Only corners formed by horizontal and vertical sides are counted.

    Parameters
    ----------
    coordinates : Iterable[Coordinate]
        The coordinates of the filled unit squares.
    style : str, optional
        The style of the grid, by default "minecraft".

    Returns
    -------
    int
        The number of corners.
    """
    if style != "minecraft":
        raise ValueError(f"Unknown style: {style}")

    cells = set(coordinates)
    corners = 0
    for x, y in cells:
        for dx, dy in DIAGONAL:
            beside = (x + dx, y) in cells
            above = (x, y + dy) in cells
            if beside == above and (not beside or (x + dx, y + dy) not in cells):
                corners += 1

    return corners
