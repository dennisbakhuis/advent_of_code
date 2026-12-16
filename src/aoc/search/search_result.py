"""Class holding the outcome of a graph search."""

from __future__ import annotations

from collections.abc import Hashable
from dataclasses import dataclass


@dataclass(slots=True)
class SearchResult[S: Hashable]:
    """
    The outcome of bfs or dijkstra.

    Instead of building the full path to every state during the search, only the step that
    led to a state is stored. Paths are rebuilt on request by walking those steps back.

    Attributes
    ----------
    distances : dict[S, int]
        Cost of the cheapest route to every state that was reached.
    previous : dict[S, S]
        One optimal predecessor per reached state; start states have none.
    ends : list[S]
        The goal states that were reached at the optimal cost. This is a single state unless
        the search ran with all_paths=True.
    all_previous : dict[S, list[S]] or None
        Every optimal predecessor per state, only filled when all_paths=True.
    """

    distances: dict[S, int]
    previous: dict[S, S]
    ends: list[S]
    all_previous: dict[S, list[S]] | None = None

    @property
    def found(self) -> bool:
        """bool: Whether a goal state was reached."""
        return bool(self.ends)

    @property
    def end(self) -> S | None:
        """The goal state that was reached, or None."""
        return self.ends[0] if self.ends else None

    @property
    def cost(self) -> int | None:
        """The cost of the cheapest route to the goal, or None when it was not reached."""
        return self.distances[self.ends[0]] if self.ends else None

    def path(self, to: S | None = None) -> list[S]:
        """
        Rebuild one cheapest route.

        Parameters
        ----------
        to : S, optional
            The state to end at, by default the goal that was found.

        Returns
        -------
        list[S]
            The states from a start state up to and including the end state, or an empty
            list when the end state was not reached.
        """
        state = self.end if to is None else to
        if state is None or state not in self.distances:
            return []

        route = [state]
        while state in self.previous:
            state = self.previous[state]
            route.append(state)

        return route[::-1]

    def best_states(self) -> set[S]:
        """
        Return every state that lies on at least one cheapest route to a goal.

        This walks back from all goal states over all optimal predecessors, so it needs a
        search that ran with all_paths=True.

        Returns
        -------
        set[S]
            The states on any of the optimal routes, including start and goal states.

        Raises
        ------
        ValueError
            If the search did not record all predecessors.
        """
        if self.all_previous is None:
            raise ValueError("best_states() needs a search that ran with all_paths=True.")

        seen = set(self.ends)
        stack = list(self.ends)
        while stack:
            for state in self.all_previous.get(stack.pop(), ()):
                if state not in seen:
                    seen.add(state)
                    stack.append(state)

        return seen
