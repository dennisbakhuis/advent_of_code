"""Dijkstra (and A*) search over any kind of state."""

from __future__ import annotations

from collections.abc import Callable, Hashable
from heapq import heapify, heappop, heappush
from itertools import count

from .arguments import Goal, Neighbors, as_function, as_sources, split_goal
from .search_result import SearchResult


def dijkstra[S: Hashable](
    start: S | list[S] | set[S],
    neighbors: Neighbors[S],
    goal: Goal[S] = None,
    *,
    cost: Callable[[S, S], int] | None = None,
    heuristic: Callable[[S], int] | None = None,
    all_paths: bool = False,
) -> SearchResult[S]:
    """
    Find the cheapest routes when steps have different (non-negative) costs.

    Like bfs, a state can be anything hashable. Things like "turning costs 1000" or "you can
    only go straight for three blocks" are modelled by putting the direction or the run
    length in the state, for example (position, direction).

    There are two ways to give the step costs:
    - neighbors(state) yields (next_state, step_cost) pairs, or
    - neighbors(state) yields bare states and cost(state, next_state) gives the cost.

    With a heuristic the search becomes A*. The heuristic must never overestimate the
    remaining cost, for example the Manhattan distance to the goal on a grid.

    Parameters
    ----------
    start : S, list[S] or set[S]
        The state to start from. A list or set starts from all of them at cost 0.
    neighbors : Callable or Mapping
        The reachable states per state, see above.
    goal : S or Callable, optional
        Stop at this state, or at the first state for which goal(state) is True. By default
        there is no goal and the cheapest cost to every reachable state is computed.
    cost : Callable, optional
        cost(state, next_state) when neighbors yields bare states, by default None.
    heuristic : Callable, optional
        Lower bound of the remaining cost from a state to the goal, by default None.
    all_paths : bool, optional
        Record every optimal predecessor and every goal state at the optimal cost, by
        default False. Needed for SearchResult.best_states().

    Returns
    -------
    SearchResult[S]
        Costs, predecessors and the goal state(s) found.
    """
    step = as_function(neighbors)
    target, is_goal = split_goal(goal)
    sources = as_sources(start)

    distances = dict.fromkeys(sources, 0)
    previous: dict[S, S] = {}
    all_previous: dict[S, list[S]] | None = {} if all_paths else None
    ends: list[S] = []

    # The counter breaks ties, so two states are never compared with each other. States
    # like Enums or complex numbers cannot be ordered and would crash the heap otherwise.
    tie = count()
    heap = [(heuristic(state) if heuristic else 0, next(tie), 0, state) for state in sources]
    heapify(heap)
    best = None

    while heap:
        priority, _, distance, state = heappop(heap)
        if distance > distances[state]:
            continue
        if best is not None and priority > best:
            break

        if state == target or (is_goal is not None and is_goal(state)):
            ends.append(state)
            if not all_paths:
                break
            best = priority
            continue

        for item in step(state):
            if cost is None:
                following, weight = item
            else:
                following, weight = item, cost(state, item)

            new_distance = distance + weight
            known = distances.get(following)
            if known is None or new_distance < known:
                distances[following] = new_distance
                previous[following] = state
                if all_paths:
                    all_previous[following] = [state]
                priority = new_distance + heuristic(following) if heuristic else new_distance
                heappush(heap, (priority, next(tie), new_distance, following))
            elif all_paths and new_distance == known:
                all_previous[following].append(state)

    return SearchResult(distances, previous, ends, all_previous)
