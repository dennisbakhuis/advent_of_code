"""Coordinate type class."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Self

_new = tuple.__new__


class Coordinate(tuple):
    """
    A 2D point or vector that is also a plain (x, y) tuple.

    Because it is a tuple, a Coordinate equals, hashes and sorts exactly like (x, y). That
    means dictionaries and sets can be filled with either and looked up with the other.
    Arithmetic accepts any pair on either side and always gives back a Coordinate:

    >>> Coordinate(1, 2) + (3, 4)
    <4, 6>
    >>> (3, 4) - Coordinate(1, 2)
    <2, 2>

    The y-axis points down, like the rows in a puzzle input. There is no type checking in
    the constructor, as points are created millions of times in a search.
    """

    __slots__ = ()

    def __new__(cls, x: int, y: int) -> Self:
        """Create a coordinate from its x and y component."""
        return _new(cls, (x, y))

    def __getnewargs__(self) -> tuple[int, int]:
        """Return the arguments for __new__, so copy and pickle work."""
        return self[0], self[1]

    @property
    def x(self) -> int:
        """int: The x-coordinate (column)."""
        return self[0]

    @property
    def y(self) -> int:
        """int: The y-coordinate (row)."""
        return self[1]

    def __add__(self, other: tuple[int, int]) -> Coordinate:
        """Add two coordinates component-wise."""
        x, y = other
        return _new(Coordinate, (self[0] + x, self[1] + y))

    __radd__ = __add__

    def __sub__(self, other: tuple[int, int]) -> Coordinate:
        """Subtract another coordinate component-wise."""
        x, y = other
        return _new(Coordinate, (self[0] - x, self[1] - y))

    def __rsub__(self, other: tuple[int, int]) -> Coordinate:
        """Subtract this coordinate from a plain tuple."""
        x, y = other
        return _new(Coordinate, (x - self[0], y - self[1]))

    def __mul__(self, scalar: int) -> Coordinate:
        """Scale both components by an integer."""
        return _new(Coordinate, (self[0] * scalar, self[1] * scalar))

    def __rmul__(self, scalar: int) -> Coordinate:
        """Scale both components by an integer, with the integer on the left."""
        return _new(Coordinate, (self[0] * scalar, self[1] * scalar))

    def __neg__(self) -> Coordinate:
        """Flip the vector."""
        return _new(Coordinate, (-self[0], -self[1]))

    def __mod__(self, size: tuple[int, int]) -> Coordinate:
        """
        Wrap the coordinate around a (width, height) area.

        Handy for maps that wrap around the edges, for example robots that walk off one
        side and come back on the other.
        """
        width, height = size
        return _new(Coordinate, (self[0] % width, self[1] % height))

    def __repr__(self) -> str:
        """Return a short string representation of the coordinate."""
        return f"<{self[0]}, {self[1]}>"

    def neighbors(self, deltas: Iterable[tuple[int, int]] | None = None) -> list[Coordinate]:
        """
        Return the coordinates that are one delta away.

        Parameters
        ----------
        deltas : Iterable[tuple[int, int]], optional
            Offsets to apply, by default the four orthogonal ones (ORTHOGONAL). Use DIAGONAL,
            SURROUNDING or any custom set (knight moves, jumps of two, ...) for other shapes.

        Returns
        -------
        list[Coordinate]
            One coordinate per delta, in the order of the deltas.
        """
        x, y = self
        if deltas is None:
            # Written out as this is by far the most common call in a search.
            return [
                _new(Coordinate, (x, y - 1)),
                _new(Coordinate, (x + 1, y)),
                _new(Coordinate, (x, y + 1)),
                _new(Coordinate, (x - 1, y)),
            ]
        return [_new(Coordinate, (x + dx, y + dy)) for dx, dy in deltas]

    def manhattan(self, other: tuple[int, int] = (0, 0)) -> int:
        """
        Return the Manhattan (taxicab) distance to another point.

        Parameters
        ----------
        other : tuple[int, int], optional
            The other point, by default the origin.

        Returns
        -------
        int
            The number of orthogonal steps between both points.
        """
        return abs(self[0] - other[0]) + abs(self[1] - other[1])

    def turn_right(self) -> Coordinate:
        """
        Rotate the vector a quarter turn clockwise.

        With y pointing down, (x, y) becomes (-y, x): up (0, -1) turns into right (1, 0).
        """
        return _new(Coordinate, (-self[1], self[0]))

    def turn_left(self) -> Coordinate:
        """Rotate the vector a quarter turn counter-clockwise: (x, y) becomes (y, -x)."""
        return _new(Coordinate, (self[1], -self[0]))


ORTHOGONAL: tuple[Coordinate, ...] = (
    Coordinate(0, -1),
    Coordinate(1, 0),
    Coordinate(0, 1),
    Coordinate(-1, 0),
)
"""The four orthogonal steps, clockwise starting with up."""

DIAGONAL: tuple[Coordinate, ...] = (
    Coordinate(1, -1),
    Coordinate(1, 1),
    Coordinate(-1, 1),
    Coordinate(-1, -1),
)
"""The four diagonal steps, clockwise starting with up-right."""

SURROUNDING: tuple[Coordinate, ...] = ORTHOGONAL + DIAGONAL
"""All eight steps to the surrounding cells."""
