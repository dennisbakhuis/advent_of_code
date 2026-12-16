"""Function to split nodes into connected groups."""

from __future__ import annotations

from collections.abc import Hashable, Iterable

from .arguments import Neighbors, as_function


def _orthogonal(point: tuple[int, int]) -> tuple[tuple[int, int], ...]:
    """Return the four orthogonal neighbours of a 2D point."""
    x, y = point
    return (x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)


def components[S: Hashable](
    nodes: Iterable[S], neighbors: Neighbors[S] | None = None
) -> list[set[S]]:
    """
    Split nodes into connected components (flood fill).

    Only the given nodes take part: a neighbour that is not one of the nodes is ignored.
    For a map this means passing the cells of interest, for example all cells with the same
    plant, and the groups come back as separate sets.

    Parameters
    ----------
    nodes : Iterable[S]
        The nodes to group.
    neighbors : Callable or Mapping, optional
        The neighbours of a node, by default the four orthogonal neighbours of a 2D point.
        Pass for example lambda c: c.neighbors(SURROUNDING) to also connect diagonally.

    Returns
    -------
    list[set[S]]
        One set per component, holding the original node objects.
    """
    step = _orthogonal if neighbors is None else as_function(neighbors)
    remaining = {node: node for node in nodes}
    groups = []

    while remaining:
        _, seed = remaining.popitem()
        group = {seed}
        stack = [seed]
        while stack:
            for candidate in step(stack.pop()):
                if candidate in remaining:
                    node = remaining.pop(candidate)
                    group.add(node)
                    stack.append(node)
        groups.append(group)

    return groups
