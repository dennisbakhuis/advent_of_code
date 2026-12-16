"""Function to compute the Manhattan distance in any dimension."""

from collections.abc import Sequence


def manhattan(first: Sequence[int], second: Sequence[int] | None = None) -> int:
    """
    Return the Manhattan (taxicab) distance between two points of any dimension.

    Parameters
    ----------
    first : Sequence[int]
        The first point.
    second : Sequence[int], optional
        The second point, by default the origin.

    Returns
    -------
    int
        The sum of the absolute differences per axis.
    """
    if second is None:
        return sum(map(abs, first))

    return sum(abs(a - b) for a, b in zip(first, second, strict=True))
