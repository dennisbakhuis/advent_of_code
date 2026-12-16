"""Tests for the parse functions `ints`, `digits` and `blocks`."""

from aoc import blocks, digits, ints


def test_ints_with_signs():
    """Test that minus signs are read, also next to other characters."""
    assert ints("p=-3,4 v=2,-1") == [-3, 4, 2, -1]


def test_ints_range_is_not_negative():
    """Test that a dash right after a digit separates two numbers."""
    assert ints("3-5 10-12") == [3, 5, 10, 12]


def test_ints_unsigned():
    """Test that unsigned ignores every dash."""
    assert ints("x=-3", signed=False) == [3]


def test_ints_none():
    """Test text without numbers."""
    assert ints("no numbers here") == []


def test_digits():
    """Test that every digit becomes a separate integer."""
    assert digits("23a4\n05") == [2, 3, 4, 0, 5]


def test_blocks():
    """Test splitting on one or more blank lines, also with white space on them."""
    assert blocks("a\nb\n\nc\n \n\nd\n") == ["a\nb", "c", "d"]


def test_blocks_empty():
    """Test that empty text gives no blocks."""
    assert blocks("\n\n") == []
