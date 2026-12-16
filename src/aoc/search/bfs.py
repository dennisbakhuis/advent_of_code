"""Breadth-first search over any kind of state."""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable

from .arguments import Goal, Neighbors, as_function, as_sources, split_goal
from .search_result import SearchResult


def bfs[S: Hashable](
    start: S | list[S] | set[S],
    neighbors: Neighbors[S],
    goal: Goal[S] = None,
    *,
    all_paths: bool = False,
) -> SearchResult[S]:
    """
    Breadth-first search where every step costs 1.

    A state can be anything hashable: a Coordinate on a map, a (position, direction) tuple,
    a string, a frozenset of opened valves, etc. The search only needs a function that tells
    which states can be reached in one step, which keeps it independent of grids.

    Parameters
    ----------
    start : S, list[S] or set[S]
        The state to start from. A list or set starts from all of them at distance 0.
    neighbors : Callable or Mapping
        neighbors(state) gives the states reachable in one step. An adjacency mapping
        {state: [states]}, for example from Grid.graph(), works as well.
    goal : S or Callable, optional
        Stop at this state, or at the first state for which goal(state) is True. By default
        there is no goal and everything reachable is explored.
    all_paths : bool, optional
        Record every shortest predecessor and every goal state at the shortest distance,
        by default False. Needed for SearchResult.best_states().

    Returns
    -------
    SearchResult[S]
        Distances, predecessors and the goal state(s) found.
    """
    step = as_function(neighbors)
    target, is_goal = split_goal(goal)
    sources = as_sources(start)

    distances = dict.fromkeys(sources, 0)
    previous: dict[S, S] = {}
    all_previous: dict[S, list[S]] | None = {} if all_paths else None
    ends: list[S] = []
    queue = deque(sources)
    limit = None

    while queue:
        state = queue.popleft()
        distance = distances[state]
        if limit is not None and distance > limit:
            break

        if state == target or (is_goal is not None and is_goal(state)):
            ends.append(state)
            if not all_paths:
                break
            # Keep going to collect the other goal states at the same distance.
            limit = distance
            continue

        distance += 1
        for following in step(state):
            known = distances.get(following)
            if known is None:
                distances[following] = distance
                previous[following] = state
                queue.append(following)
                if all_paths:
                    all_previous[following] = [state]
            elif all_paths and known == distance:
                all_previous[following].append(state)

    return SearchResult(distances, previous, ends, all_previous)
