"""Tests for the number functions `crt`, `first_true` and the ranges module."""

import pytest

from aoc.number import crt, first_true
from aoc.number.ranges import intersect, merge, shift, span, subtract


def test_crt_coprime():
    """Test the classic example: 2 mod 3, 3 mod 5, 2 mod 7."""
    assert crt([2, 3, 2], [3, 5, 7]) == (23, 105)


def test_crt_not_coprime():
    """Test moduli that share a factor."""
    solution, period = crt([3, 5], [4, 6])
    assert period == 12
    assert solution % 4 == 3 and solution % 6 == 5


def test_crt_no_solution():
    """Test contradicting congruences."""
    with pytest.raises(ValueError):
        crt([1, 2], [4, 6])


def test_first_true():
    """Test the binary search on a monotone condition."""
    assert first_true(0, 1000, lambda n: n * n >= 500) == 23
    assert first_true(0, 10, lambda n: True) == 0
    assert first_true(0, 10, lambda n: False) == 10


def test_span():
    """Test that span includes both ends."""
    assert list(span(3, 5)) == [3, 4, 5]


def test_intersect():
    """Test overlapping and separate ranges."""
    assert intersect(range(10), range(5, 15)) == range(5, 10)
    assert not intersect(range(5), range(5, 10))


def test_subtract():
    """Test the pieces left after removing another range."""
    assert subtract(range(10), range(3, 5)) == [range(3), range(5, 10)]
    assert subtract(range(10), range(5)) == [range(5, 10)]
    assert subtract(range(10), range(20, 30)) == [range(10)]
    assert subtract(range(3, 5), range(10)) == []


def test_shift():
    """Test moving a range."""
    assert shift(range(5, 10), -5) == range(5)


def test_merge():
    """Test merging overlapping and touching ranges, and counting the result."""
    merged = merge([range(10, 15), range(3, 6), range(5, 8), range(8, 9), range(20, 20)])
    assert merged == [range(3, 9), range(10, 15)]
    assert sum(map(len, merged)) == 11
