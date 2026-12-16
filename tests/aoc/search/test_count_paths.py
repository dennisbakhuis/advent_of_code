"""Tests for the `count_paths` function."""

import pytest

from aoc import count_paths


def test_diamond_graph():
    """Test the two routes around a diamond."""
    graph = {"a": ["b", "c"], "b": ["d"], "c": ["d"]}
    assert count_paths("a", graph, "d") == 2


def test_dead_ends_count_zero():
    """Test that routes that never reach the goal do not count."""
    graph = {"a": ["b", "c"], "b": ["goal"], "c": ["stuck"]}
    assert count_paths("a", graph, "goal") == 1


def test_goal_predicate_and_function_neighbors():
    """Test a function as neighbours and a predicate as goal."""
    assert count_paths(0, lambda n: [n + 1, n + 2] if n < 10 else [], lambda n: n == 10) == 89


def test_large_answer_is_fast():
    """Test that remembered counts keep a long chain of splits fast."""
    assert count_paths(0, lambda n: [n + 1, n + 2] if n < 200 else [], 200) > 10**40


def test_cycle_raises():
    """Test that a cycle is detected instead of looping forever."""
    with pytest.raises(ValueError):
        count_paths("a", {"a": ["b"], "b": ["a", "c"]}, "c")
