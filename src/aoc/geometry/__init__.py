"""Geometry helpers for points of any dimension."""

from .bounding_box import bounding_box
from .diamond import diamond
from .line import line
from .manhattan import manhattan
from .offsets import neighbors, offsets
from .point import point
from .polygon import boundary_points, interior_points, polygon_area

__all__ = [
    "boundary_points",
    "bounding_box",
    "diamond",
    "interior_points",
    "line",
    "manhattan",
    "neighbors",
    "offsets",
    "point",
    "polygon_area",
]
