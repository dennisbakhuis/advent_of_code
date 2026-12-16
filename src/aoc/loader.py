"""Data loader class."""

from collections.abc import Callable
from pathlib import Path

from .parse import blocks, ints
from .types import Grid


class Loader:
    """
    Read a puzzle file in the shape the solution needs.

    Only trailing newlines are removed from the file. Leading spaces and blank lines are
    kept, as some puzzles depend on them, for example columns aligned with spaces.
    """

    def __init__(self, path: Path | str):
        """Initialize the loader for a file."""
        self.path = Path(path)

    def text(self) -> str:
        """Load the file as one string."""
        return self.path.read_text().rstrip("\n")

    def lines(self, strip: bool = False) -> list[str]:
        """
        Load the file as a list of lines.

        Parameters
        ----------
        strip : bool, optional
            Remove the white space around each line, by default False.

        Returns
        -------
        list[str]
            All lines, including blank ones.
        """
        text = self.text()
        if not text:
            return []

        lines = text.split("\n")
        return [line.strip() for line in lines] if strip else lines

    def blocks(self) -> list[str]:
        """Load the blocks that are separated by blank lines, each as one string."""
        return blocks(self.text())

    def ints(self, signed: bool = True) -> list[int]:
        """Load every integer in the file as one flat list (see aoc.parse.ints)."""
        return ints(self.text(), signed)

    def int_rows(self, signed: bool = True) -> list[tuple[int, ...]]:
        """
        Load the integers line by line.

        Parameters
        ----------
        signed : bool, optional
            Read a leading "-" as a minus sign, by default True.

        Returns
        -------
        list[tuple[int, ...]]
            One tuple per non-empty line, for example [(x, y, vx, vy), ...] for robots.
        """
        return [tuple(ints(line, signed)) for line in self.lines() if line.strip()]

    def grid[T](self, convert: Callable[[str], T] | None = None) -> Grid[T]:
        """
        Load the file as a Grid.

        Parameters
        ----------
        convert : Callable, optional
            Function applied to every character, for example int, by default the
            characters are kept.

        Returns
        -------
        Grid
            The map.
        """
        return Grid.from_text(self.text(), convert)
