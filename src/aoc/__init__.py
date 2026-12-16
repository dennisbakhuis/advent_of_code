"""
Helpers for AoC.

The building blocks most puzzles need are available directly from aoc:

- reading: Loader, DATA, ints, digits, blocks
- points and maps: Coordinate, Direction, Grid and the steps ORTHOGONAL, DIAGONAL,
  SURROUNDING
- searching: bfs, dijkstra, components, count_paths
- grouping: DisjointSet
- repeating: find_cycle, state_after

The more specific helpers live in the submodules geometry, grid, number and tools.
"""

from . import geometry, grid, number, parse, search, tools, types
from .data_files import DataFiles
from .loader import Loader
from .parse import blocks, digits, ints
from .search import SearchResult, bfs, components, count_paths, dijkstra
from .tools import find_cycle, state_after
from .types import DIAGONAL, ORTHOGONAL, SURROUNDING, Coordinate, Direction, DisjointSet, Grid

DATA = DataFiles()


__all__ = [
    "DATA",
    "DIAGONAL",
    "ORTHOGONAL",
    "SURROUNDING",
    "Coordinate",
    "DataFiles",
    "Direction",
    "DisjointSet",
    "Grid",
    "Loader",
    "SearchResult",
    "bfs",
    "blocks",
    "components",
    "count_paths",
    "digits",
    "dijkstra",
    "find_cycle",
    "geometry",
    "grid",
    "ints",
    "number",
    "parse",
    "search",
    "state_after",
    "tools",
    "types",
]
