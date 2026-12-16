"""Tests for the cycle functions `find_cycle` and `state_after`."""

from aoc import Grid, find_cycle, state_after


def next_number(n: int) -> int:
    """Go 0 -> 1 -> 2 -> 3 -> 4 -> 2 -> ..., a tail of two and a cycle of three."""
    return n + 1 if n < 4 else 2


def test_find_cycle():
    """Test where the cycle starts and how long it is."""
    cycle = find_cycle(next_number, 0)
    assert (cycle.start, cycle.length) == (2, 3)
    assert cycle.states == [0, 1, 2, 3, 4]


def test_state_at():
    """Test that state_at agrees with simply stepping, also far ahead."""
    cycle = find_cycle(next_number, 0)
    state = 0
    for step in range(20):
        assert cycle.state_at(step) == state
        state = next_number(state)
    assert cycle.state_at(10**12) == 2 + (10**12 - 2) % 3


def test_state_after():
    """Test skipping ahead, and stopping before a cycle is found."""
    assert state_after(next_number, 0, 3) == 3
    assert state_after(next_number, 0, 10**12) == find_cycle(next_number, 0).state_at(10**12)
    assert state_after(lambda n: n + 1, 0, 50) == 50


def test_key_for_unhashable_states():
    """Test a key function for states like a Grid."""

    def shift_right(grid: Grid) -> Grid:
        """Rotate every row one cell to the right."""
        return Grid(row[-1:] + row[:-1] for row in grid.rows())

    cycle = find_cycle(shift_right, Grid.from_text("#.."), key=Grid.key)
    assert (cycle.start, cycle.length) == (0, 3)
