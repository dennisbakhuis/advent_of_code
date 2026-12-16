"""Class to hold and work with a rectangular map."""

from __future__ import annotations

from collections.abc import Callable, Container, Iterable, Iterator, Sequence
from typing import TYPE_CHECKING, Any, Self, overload

from ..search import components
from .coordinate import ORTHOGONAL, Coordinate
from .general_types import Point

_new = tuple.__new__


class Grid[T](dict[Coordinate, T]):
    """
    A rectangular map stored as a dictionary {Coordinate: value}.

    Being a dictionary, all the basic work is a plain dict operation, which is about ten
    times faster than going through methods:

    - read: grid[position], or grid.get(position, default) to read outside the map
    - check: position in grid (inside the map or not)
    - write: grid[position] = value
    - loop: grid.items(), in reading order (row by row)

    Any (x, y) tuple works as a key. The values are characters for a text map, but can be
    anything, for example integers with Grid.from_text(text, int).

    The size is fixed when the grid is made. Writing outside the map is allowed, but does
    not change width and height.

    Attributes
    ----------
    width : int
        Number of columns.
    height : int
        Number of rows.
    """

    if TYPE_CHECKING:

        def __getitem__(self, key: Point, /) -> T:
            """Return the value at a position."""
            ...

        def __setitem__(self, key: Point, value: T, /) -> None:
            """Set the value at a position."""
            ...

        @overload
        def get(self, key: Point, default: None = None, /) -> T | None: ...
        @overload
        def get(self, key: Point, default: T, /) -> T: ...
        @overload
        def get[D](self, key: Point, default: D, /) -> T | D: ...
        def get(self, key: Point, default: Any = None, /) -> Any:
            """Return the value at a position, or the default outside the map."""
            ...

    def __init__(self, rows: Iterable[Sequence[Any]] = (), fill: Any = " ") -> None:
        """
        Build the grid from rows of values.

        Parameters
        ----------
        rows : Iterable[Sequence], optional
            The rows from top to bottom, as strings or sequences of values.
        fill : optional
            Value to pad short rows with, by default a space.
        """
        lines: list[Sequence[Any]] = [row if isinstance(row, str) else list(row) for row in rows]
        self.height = len(lines)
        self.width = max(map(len, lines), default=0)
        super().__init__(
            (_new(Coordinate, (x, y)), row[x] if x < len(row) else fill)
            for y, row in enumerate(lines)
            for x in range(self.width)
        )

    @classmethod
    def from_text(cls, text: str, convert: Callable[[str], T] | None = None) -> Self:
        """
        Build a grid from multi-line text.

        Parameters
        ----------
        text : str
            The map, one row per line.
        convert : Callable, optional
            Function applied to every character, for example int for a height map, by
            default the characters are kept.

        Returns
        -------
        Grid
            The grid.
        """
        rows = text.splitlines()
        if convert is None:
            return cls(rows)
        return cls([convert(character) for character in row] for row in rows)

    @classmethod
    def filled(cls, width: int, height: int, fill: Any = ".") -> Self:
        """Build a grid of the given size with every cell set to fill."""
        return cls([fill] * width for _ in range(height))

    @classmethod
    def from_points(
        cls,
        points: Iterable[tuple[int, int]],
        mark: Any = "#",
        fill: Any = ".",
        width: int | None = None,
        height: int | None = None,
    ) -> Self:
        """
        Build a grid that marks the given points, mostly to print and look at them.

        Parameters
        ----------
        points : Iterable[tuple[int, int]]
            The points to mark; they should not be negative.
        mark : optional
            Value for the marked points, by default "#".
        fill : optional
            Value for the other cells, by default ".".
        width, height : int, optional
            Size of the grid, by default just large enough to fit all points.

        Returns
        -------
        Grid
            The grid with the points marked.
        """
        points = set(points)
        width = width or max((x for x, _ in points), default=-1) + 1
        height = height or max((y for _, y in points), default=-1) + 1
        return cls(
            [mark if (x, y) in points else fill for x in range(width)] for y in range(height)
        )

    @property
    def bounds(self) -> tuple[int, int, int, int]:
        """tuple[int, int, int, int]: The bounds of the grid as (min_x, min_y, max_x, max_y)."""
        return 0, 0, self.width - 1, self.height - 1

    def find(self, value: T) -> Coordinate:
        """
        Return the first position, in reading order, that holds the value.

        Raises
        ------
        ValueError
            If the value is not on the map.
        """
        for position, cell in self.items():
            if cell == value:
                return position

        raise ValueError(f"{value!r} is not in the grid.")

    def find_all(self, *values: T) -> set[Coordinate]:
        """
        Return all positions that hold one of the values.

        This gives a set, as the result is mostly used to look things up, like walls or
        obstacles, which is instant for a set.
        """
        if len(values) == 1:
            value = values[0]
            return {position for position, cell in self.items() if cell == value}

        return {position for position, cell in self.items() if cell in values}

    def groups(self, ignore: Container[T] = ".") -> dict[T, list[Coordinate]]:
        """
        Return the positions per value, for example the locations of every antenna type.

        Parameters
        ----------
        ignore : Container[T], optional
            Values to skip, by default ".". Use () to keep everything.

        Returns
        -------
        dict[T, list[Coordinate]]
            The positions per value, in reading order.
        """
        result: dict[T, list[Coordinate]] = {}
        for position, cell in self.items():
            if cell not in ignore:
                result.setdefault(cell, []).append(position)

        return result

    def neighbors(
        self,
        position: tuple[int, int],
        deltas: Iterable[tuple[int, int]] = ORTHOGONAL,
    ) -> list[Coordinate]:
        """
        Return the neighbours of a position that lie on the map.

        Parameters
        ----------
        position : tuple[int, int]
            The position to look around.
        deltas : Iterable[tuple[int, int]], optional
            The steps to take, by default the four orthogonal ones.

        Returns
        -------
        list[Coordinate]
            The neighbouring positions inside the grid.
        """
        x, y = position
        width, height = self.width, self.height
        return [
            _new(Coordinate, (x + dx, y + dy))
            for dx, dy in deltas
            if 0 <= x + dx < width and 0 <= y + dy < height
        ]

    def ray(
        self,
        position: tuple[int, int],
        direction: tuple[int, int],
        length: int | None = None,
    ) -> Iterator[Coordinate]:
        """
        Walk from a position in a straight line until leaving the map.

        The start position itself is the first one given. Useful for word searches, line
        of sight and repeating patterns.

        Parameters
        ----------
        position : tuple[int, int]
            Where to start.
        direction : tuple[int, int]
            The step to take each time.
        length : int, optional
            Maximum number of positions, by default until the edge of the map.

        Yields
        ------
        Coordinate
            The positions on the line.
        """
        x, y = position
        dx, dy = direction
        while (x, y) in self and length != 0:
            yield _new(Coordinate, (x, y))
            x, y = x + dx, y + dy
            if length is not None:
                length -= 1

    def graph(
        self,
        walls: Container[T] = "#",
        deltas: Iterable[tuple[int, int]] = ORTHOGONAL,
        edge: Callable[[Coordinate, Coordinate], bool] | None = None,
    ) -> dict[Coordinate, list[Coordinate]]:
        """
        Return the map as an adjacency mapping, ready for bfs and the other searches.

        Building the mapping once costs a little, but makes repeated searches on the same
        map faster than computing the neighbours over and over.

        Parameters
        ----------
        walls : Container[T], optional
            Values that cannot be entered, by default "#". A string works as a set of
            characters, for example "#O".
        deltas : Iterable[tuple[int, int]], optional
            The allowed steps, by default the four orthogonal ones.
        edge : Callable, optional
            edge(position, neighbor) returns True to allow a step, by default all steps
            between open cells are allowed. For example only climbing one at a time.

        Returns
        -------
        dict[Coordinate, list[Coordinate]]
            The open neighbours of every open cell.
        """
        deltas = tuple(deltas)
        open_cells = {position for position, cell in self.items() if cell not in walls}
        return {
            position: [
                neighbor
                for neighbor in Coordinate.neighbors(position, deltas)
                if neighbor in open_cells and (edge is None or edge(position, neighbor))
            ]
            for position in open_cells
        }

    def regions(
        self,
        deltas: Iterable[tuple[int, int]] = ORTHOGONAL,
    ) -> list[tuple[T, set[Coordinate]]]:
        """
        Return every connected area of equal values.

        Parameters
        ----------
        deltas : Iterable[tuple[int, int]], optional
            The steps that connect cells, by default the four orthogonal ones.

        Returns
        -------
        list[tuple[T, set[Coordinate]]]
            The value and positions of every region.
        """
        deltas = tuple(deltas)
        regions = []
        for value, positions in self.groups(ignore=()).items():
            for region in components(
                positions, lambda position: Coordinate.neighbors(position, deltas)
            ):
                regions.append((value, region))

        return regions

    def rows(self) -> list[list[T]]:
        """Return the rows from top to bottom."""
        return [[self[x, y] for x in range(self.width)] for y in range(self.height)]

    def columns(self) -> list[list[T]]:
        """Return the columns from left to right."""
        return [[self[x, y] for y in range(self.height)] for x in range(self.width)]

    def transpose(self) -> Self:
        """Return a new grid mirrored over the diagonal: rows become columns."""
        return type(self)(self.columns())

    def rotate(self, turns: int = 1) -> Self:
        """
        Return a new grid rotated clockwise.

        Parameters
        ----------
        turns : int, optional
            Number of quarter turns, by default 1. Negative turns go counter-clockwise.

        Returns
        -------
        Grid
            The rotated grid.
        """
        rows = self.rows()
        for _ in range(turns % 4):
            # Reading the rows bottom-up as columns turns the map clockwise.
            rows = [list(row) for row in zip(*rows[::-1], strict=True)]

        return type(self)(rows)

    def map[U](self, convert: Callable[[T], U]) -> Grid[U]:
        """Return a new grid with convert applied to every value."""
        return Grid([convert(cell) for cell in row] for row in self.rows())

    def copy(self) -> Self:
        """Return an independent copy of the grid."""
        clone = type(self).__new__(type(self))
        dict.update(clone, self)
        clone.width, clone.height = self.width, self.height
        return clone

    def key(self) -> tuple[T, ...]:
        """
        Return a hashable snapshot of all values.

        Use it to remember states in a set, or as key for find_cycle.
        """
        return tuple(self.values())

    def show(self) -> None:
        """Print the grid."""
        print(self)

    def __str__(self) -> str:
        """Return the grid as text, one line per row."""
        return "\n".join("".join(map(str, row)) for row in self.rows())

    def __repr__(self) -> str:
        """Return the type and size of the grid, as printing all cells is rarely useful."""
        return f"{type(self).__name__}({self.width}x{self.height})"
