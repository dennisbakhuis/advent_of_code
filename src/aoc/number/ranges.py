"""
Functions to work with ranges of integers.

These use the built-in range, so start is included and stop is not, just like
range(start, stop). Use span(low, high) when the puzzle gives both ends included. A range
is falsy when it is empty and len() gives the number of integers in it, which makes
counting fresh ingredients or mapped seeds a one-liner.
"""

from collections.abc import Iterable


def span(low: int, high: int) -> range:
    """Return the range that includes both low and high."""
    return range(low, high + 1)


def intersect(first: range, second: range) -> range:
    """Return the part two ranges have in common, which is empty when they do not overlap."""
    return range(max(first.start, second.start), min(first.stop, second.stop))


def subtract(first: range, second: range) -> list[range]:
    """
    Return the parts of first that are not in second.

    Returns
    -------
    list[range]
        Zero, one or two ranges: the pieces left of and right of second.
    """
    if not intersect(first, second):
        return [first] if first else []

    pieces = [range(first.start, second.start), range(second.stop, first.stop)]
    return [piece for piece in pieces if piece]


def shift(interval: range, offset: int) -> range:
    """Return the range moved by offset."""
    return range(interval.start + offset, interval.stop + offset)


def merge(intervals: Iterable[range]) -> list[range]:
    """
    Merge ranges that overlap or touch.

    The ranges are sorted on their start; each one either extends the last merged range or
    starts a new one.

    Returns
    -------
    list[range]
        Sorted ranges without overlap, covering the same integers.
    """
    merged: list[range] = []
    for interval in sorted((r for r in intervals if r), key=lambda r: r.start):
        if merged and interval.start <= merged[-1].stop:
            merged[-1] = range(merged[-1].start, max(merged[-1].stop, interval.stop))
        else:
            merged.append(interval)

    return merged
