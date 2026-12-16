"""Tests for DisjointSet class."""

from typing import Any

from aoc.types import DisjointSet


def test_starts_separate():
    """Test that every item starts in a group of its own."""
    groups = DisjointSet("abc")
    assert len(groups) == 3
    assert not groups.connected("a", "b")


def test_union_and_connected():
    """Test that union merges groups, also indirectly."""
    groups = DisjointSet(range(5))
    assert groups.union(0, 1) is True
    assert groups.union(2, 3) is True
    assert groups.union(1, 3) is True
    assert groups.union(0, 2) is False
    assert groups.connected(0, 3)
    assert not groups.connected(0, 4)
    assert len(groups) == 2


def test_sizes():
    """Test the size of one group and of all groups."""
    groups = DisjointSet(range(6))
    groups.union(0, 1)
    groups.union(1, 2)
    groups.union(3, 4)
    assert groups.size(2) == 3
    assert groups.sizes() == [3, 2, 1]


def test_items_added_on_first_use():
    """Test that unknown items are added automatically."""
    groups: DisjointSet[Any] = DisjointSet()
    groups.union((0, 0, 0), (1, 1, 1))
    assert groups.connected((1, 1, 1), (0, 0, 0))
    assert groups.find("new") == "new"
    assert len(groups) == 2


def test_groups():
    """Test that groups returns every group as a set."""
    groups = DisjointSet("abcd")
    groups.union("a", "c")
    assert sorted(map(sorted, groups.groups())) == [["a", "c"], ["b"], ["d"]]
