"""Remove borders from a set of coordinates on a rectangular grid."""

from collections.abc import Iterable

from ..types import Bounds, Coordinate


def remove_borders(
    coordinates: Iterable[Coordinate], shrink_factor: int = 1, bounds: Bounds | None = None
) -> set[Coordinate]:
    """
    Remove the outer rectangular border from a set of coordinates.

    Parameters
    ----------
    coordinates : Iterable[Coordinate]
        An iterable of (x, y) tuples representing points on a rectangular grid.
    shrink_factor : int
        The number of outer border layers to remove.
    bounds : tuple[int, int, int, int], optional
        A tuple defining the bounds (min_x, min_y, max_x, max_y) of the rectangular
        region to remove as a border. If provided, `shrink_factor` is ignored.

    Returns
    -------
    set[Coordinate]
        A new set of coordinates after removing the specified outer borders.
    """
    coordinates_set = set(coordinates)

    if not coordinates_set:
        return set()

    if bounds:
        min_x, min_y, max_x, max_y = bounds
    else:
        min_x = min(x for x, y in coordinates_set)
        max_x = max(x for x, y in coordinates_set)
        min_y = min(y for x, y in coordinates_set)
        max_y = max(y for x, y in coordinates_set)

    for _ in range(shrink_factor):
        if min_x >= max_x or min_y >= max_y:
            break

        border = set()
        for x in range(min_x, max_x + 1):
            border.add(Coordinate(x, min_y))
            border.add(Coordinate(x, max_y))
        for y in range(min_y, max_y + 1):
            border.add(Coordinate(min_x, y))
            border.add(Coordinate(max_x, y))

        coordinates_set -= border

        min_x += 1
        max_x -= 1
        min_y += 1
        max_y -= 1

    return coordinates_set
