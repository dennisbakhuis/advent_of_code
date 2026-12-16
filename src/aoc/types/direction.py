"""Class to work with directions."""

from __future__ import annotations

from enum import Enum

from .coordinate import Coordinate


class Direction(Coordinate, Enum):
    """
    The four orthogonal directions, in Cartesian and compass names.

    Every member is a Coordinate holding its (dx, dy) step, so moving is just an addition
    and a member can be used anywhere a coordinate or a plain tuple is expected:

    >>> Coordinate(3, 3) + Direction.UP
    <3, 2>
    >>> Direction.UP == (0, -1)
    True

    The y-axis points down, so UP is (0, -1). Iterating over the class gives the members
    clockwise, starting with UP. A member can also be looked up from its step, for example
    Direction(end - start).

    Attributes
    ----------
    UP, NORTH : Direction
        Step (0, -1).
    RIGHT, EAST : Direction
        Step (1, 0).
    DOWN, SOUTH : Direction
        Step (0, 1).
    LEFT, WEST : Direction
        Step (-1, 0).
    """

    UP = (0, -1)
    RIGHT = (1, 0)
    DOWN = (0, 1)
    LEFT = (-1, 0)

    # Compass synonyms
    NORTH = UP
    EAST = RIGHT
    SOUTH = DOWN
    WEST = LEFT

    __hash__ = tuple.__hash__

    def __repr__(self) -> str:
        """Return the member name, e.g. Direction.UP."""
        return f"Direction.{self.name}"

    def __str__(self) -> str:
        """Return the bare member name, e.g. UP."""
        return self.name

    def turn_right(self) -> Direction:
        """Return the direction after a quarter turn clockwise."""
        return _TURN_RIGHT[self]

    def turn_left(self) -> Direction:
        """Return the direction after a quarter turn counter-clockwise."""
        return _TURN_LEFT[self]

    def opposite(self) -> Direction:
        """Return the direction pointing the other way."""
        return _OPPOSITE[self]

    @classmethod
    def from_label(cls, label: str, mapping: dict[str, Direction] | None = None) -> Direction:
        """
        Get a direction from a single character label.

        By default the arrows (^ > v <), the letters U R D L and the compass letters
        N E S W are understood, as those are the ones that show up in the puzzles.

        Parameters
        ----------
        label : str
            The character, for example "^" or "R".
        mapping : dict[str, Direction], optional
            Custom labels, by default the ones described above.

        Returns
        -------
        Direction
            The direction belonging to the label.

        Raises
        ------
        KeyError
            If the label is unknown.
        """
        try:
            return (mapping or _LABELS)[label]
        except KeyError as error:
            raise KeyError(f"Unknown direction label: {label!r}") from error


_TURN_RIGHT = {direction: Direction(Coordinate.turn_right(direction)) for direction in Direction}
_TURN_LEFT = {direction: Direction(Coordinate.turn_left(direction)) for direction in Direction}
_OPPOSITE = {direction: Direction(-direction) for direction in Direction}

_LABELS: dict[str, Direction] = {
    **dict(zip("^>v<", Direction, strict=True)),
    **dict(zip("URDL", Direction, strict=True)),
    **dict(zip("NESW", Direction, strict=True)),
}
