"""Binary search for the first value where a condition holds."""

from collections.abc import Callable


def first_true(low: int, high: int, predicate: Callable[[int], bool]) -> int:
    """
    Return the smallest integer in [low, high) for which the predicate is True.

    The predicate must be False up to some point and True from there on, for example "the
    exit is blocked after this many bytes have fallen". Instead of trying every value, the
    range is halved each time, so a billion values take only 30 checks.

    Parameters
    ----------
    low : int
        The first value to consider.
    high : int
        One past the last value to consider.
    predicate : Callable[[int], bool]
        The condition to check.

    Returns
    -------
    int
        The first value for which the predicate holds, or high when it never does.
    """
    while low < high:
        middle = (low + high) // 2
        if predicate(middle):
            high = middle
        else:
            low = middle + 1

    return low
