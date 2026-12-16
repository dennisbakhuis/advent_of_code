"""Functions to find holes in a set of coordinates."""

from collections.abc import Iterable

from ..search import components
from ..types import Coordinate


def find_holes(
    coordinates: Iterable[Coordinate],
) -> set[Coordinate]:
    """
    Find all "holes" (enclosed empty cells) within a given set of coordinates.

    The empty cells inside the bounding box are split into connected groups. A group that
    touches the edge of the box can leak to the outside, every other group is a hole.

    Parameters
    ----------
    coordinates : Iterable[Coordinate]
        The occupied cells.

    Returns
    -------
    set[Coordinate]
        The empty cells that are completely surrounded by occupied cells.
    """
    cells = set(coordinates)
    if not cells:
        return set()

    min_x = min(x for x, _ in cells)
    max_x = max(x for x, _ in cells)
    min_y = min(y for _, y in cells)
    max_y = max(y for _, y in cells)

    empty = {
        Coordinate(x, y)
        for x in range(min_x, max_x + 1)
        for y in range(min_y, max_y + 1)
        if (x, y) not in cells
    }

    holes = set()
    for group in components(empty):
        touches_edge = any(x in (min_x, max_x) or y in (min_y, max_y) for x, y in group)
        if not touches_edge:
            holes |= group

    return holes
