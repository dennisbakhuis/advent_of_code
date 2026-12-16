"""Shared argument handling for the search functions."""

from __future__ import annotations

from collections.abc import Callable, Hashable, Iterable, Mapping
from typing import Any

type Neighbors[S] = Callable[[S], Iterable[Any]] | Mapping[Any, Iterable[Any]]
type Goal[S] = S | Callable[[S], bool] | None

NO_TARGET = object()


def as_function[S: Hashable](neighbors: Neighbors[S]) -> Callable[[S], Iterable[Any]]:
    """
    Turn the neighbors argument into a function.

    Parameters
    ----------
    neighbors : Callable or Mapping
        A function state -> next states, or an adjacency mapping {state: next states}.
        States missing from a mapping have no neighbours.

    Returns
    -------
    Callable
        A function giving the neighbours of a state.
    """
    if isinstance(neighbors, Mapping):
        get = neighbors.get
        return lambda state: get(state, ())

    return neighbors


def split_goal[S: Hashable](goal: Goal[S]) -> tuple[Any, Callable[[S], bool] | None]:
    """
    Split a goal into a target state and a predicate.

    Comparing with one target state is a lot faster than calling a function for every state,
    so both forms are kept apart. At most one of them is active.

    Parameters
    ----------
    goal : S, Callable or None
        A target state, a function that returns True for goal states, or None.

    Returns
    -------
    target : S or NO_TARGET
        The state to stop at.
    is_goal : Callable or None
        The predicate to stop at.
    """
    if goal is None:
        return NO_TARGET, None
    if callable(goal):
        return NO_TARGET, goal
    return goal, None


def as_sources[S: Hashable](start: S | list[S] | set[S]) -> list[S]:
    """
    Return the start states.

    A list or a set means the search starts from all of them at once. A tuple is never
    split, as most states are tuples.
    """
    return list(start) if isinstance(start, (list, set, frozenset)) else [start]
