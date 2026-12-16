"""Function to count all routes through a graph without cycles."""

from __future__ import annotations

from collections.abc import Hashable

from .arguments import Goal, Neighbors, as_function, split_goal


def count_paths[S: Hashable](start: S, neighbors: Neighbors[S], goal: Goal[S]) -> int:
    """
    Count the distinct routes from start to a goal in a graph without cycles.

    The number of routes from a state is the sum of the routes from its neighbours, and a
    goal state counts as one route. Every state is solved once and remembered, so this
    stays fast even when the answer has twenty digits. It is a depth-first search with an
    explicit stack, so long graphs do not hit the recursion limit.

    Parameters
    ----------
    start : S
        The state where every route begins.
    neighbors : Callable or Mapping
        neighbors(state) gives the states reachable in one step.
    goal : S or Callable
        Routes end at this state, or at any state for which goal(state) is True.

    Returns
    -------
    int
        The number of distinct routes.

    Raises
    ------
    ValueError
        If the graph reachable from start contains a cycle.
    """
    step = as_function(neighbors)
    target, is_goal = split_goal(goal)
    counts: dict[S, int] = {}
    following: dict[S, list[S]] = {}
    busy: set[S] = set()
    stack = [(start, False)]

    while stack:
        state, expanded = stack.pop()
        if expanded:
            busy.discard(state)
            counts[state] = sum(counts[nxt] for nxt in following.pop(state))
            continue
        if state in counts:
            continue
        if state in busy:
            raise ValueError(f"The graph has a cycle through {state!r}.")
        if state == target or (is_goal is not None and is_goal(state)):
            counts[state] = 1
            continue

        # Come back to this state once all its neighbours are counted.
        busy.add(state)
        following[state] = list(step(state))
        stack.append((state, True))
        stack.extend((nxt, False) for nxt in following[state] if nxt not in counts)

    return counts[start]
