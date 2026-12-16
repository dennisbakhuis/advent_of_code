"""Functions to detect cycles in repeated state changes."""

from __future__ import annotations

from collections.abc import Callable, Hashable
from typing import NamedTuple


class Cycle[S](NamedTuple):
    """
    A cycle found by find_cycle.

    Attributes
    ----------
    start : int
        The step at which the repeating part starts.
    length : int
        The number of steps after which the states repeat.
    states : list[S]
        The states from step 0 up to, but not including, the first repeat.
    """

    start: int
    length: int
    states: list[S]

    def state_at(self, step: int) -> S:
        """
        Return the state after any number of steps.

        Once inside the cycle only the position in the cycle matters, so a billion steps is
        just an index in states.
        """
        if step < len(self.states):
            return self.states[step]

        return self.states[self.start + (step - self.start) % self.length]


def find_cycle[S](
    step: Callable[[S], S],
    start: S,
    key: Callable[[S], Hashable] | None = None,
) -> Cycle[S]:
    """
    Apply step over and over until a state comes back.

    Parameters
    ----------
    step : Callable[[S], S]
        Computes the next state from the current one. It must return a new state and not
        change the old one, as all states are kept.
    start : S
        The state at step 0.
    key : Callable[[S], Hashable], optional
        Turns a state into something hashable to recognise it, by default the state itself.
        For a Grid use Grid.key.

    Returns
    -------
    Cycle[S]
        Where the cycle starts, how long it is and the states seen so far.
    """
    seen: dict[Hashable, int] = {}
    states: list[S] = []
    state = start
    while True:
        fingerprint = state if key is None else key(state)
        if fingerprint in seen:
            first = seen[fingerprint]
            return Cycle(first, len(states) - first, states)

        seen[fingerprint] = len(states)
        states.append(state)
        state = step(state)


def state_after[S](
    step: Callable[[S], S],
    start: S,
    steps: int,
    key: Callable[[S], Hashable] | None = None,
) -> S:
    """
    Return the state after a (huge) number of steps.

    The states are computed one by one until either the number of steps is reached or a
    state comes back. In the second case the answer is picked from the cycle directly.

    Parameters
    ----------
    step : Callable[[S], S]
        Computes the next state, see find_cycle.
    start : S
        The state at step 0.
    steps : int
        The number of steps to take.
    key : Callable[[S], Hashable], optional
        Turns a state into something hashable, by default the state itself.

    Returns
    -------
    S
        The state after the given number of steps.
    """
    seen: dict[Hashable, int] = {}
    states: list[S] = []
    state = start
    for index in range(steps):
        fingerprint = state if key is None else key(state)
        if fingerprint in seen:
            first = seen[fingerprint]
            return states[first + (steps - first) % (index - first)]

        seen[fingerprint] = index
        states.append(state)
        state = step(state)

    return state
