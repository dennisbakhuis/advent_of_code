"""Tests for the `Loader` class."""

from pathlib import Path

import pytest

from aoc import Grid, Loader


@pytest.fixture
def sample_file(tmp_path: Path) -> Path:
    """Create a file with indented lines, a blank line and trailing newlines."""
    p = tmp_path / "sample.txt"
    p.write_text("  line1\nline2\n\nline3 -4\n\n")
    return p


@pytest.fixture
def empty_file(tmp_path: Path) -> Path:
    """Create an empty file."""
    p = tmp_path / "empty.txt"
    p.write_text("")
    return p


def test_text_keeps_leading_white_space(sample_file: Path):
    """Test that only trailing newlines are removed."""
    assert Loader(sample_file).text() == "  line1\nline2\n\nline3 -4"


def test_text_accepts_string_path(sample_file: Path):
    """Test that a path can also be given as a string."""
    assert Loader(str(sample_file)).text().startswith("  line1")


def test_lines_keeps_blank_lines(sample_file: Path):
    """Test that blank lines and indentation are kept by default."""
    assert Loader(sample_file).lines() == ["  line1", "line2", "", "line3 -4"]


def test_lines_strip(sample_file: Path):
    """Test that strip removes the white space around each line."""
    assert Loader(sample_file).lines(strip=True) == ["line1", "line2", "", "line3 -4"]


def test_empty_file(empty_file: Path):
    """Test that an empty file gives empty results everywhere."""
    loader = Loader(empty_file)
    assert loader.text() == ""
    assert loader.lines() == []
    assert loader.blocks() == []
    assert loader.ints() == []
    assert loader.int_rows() == []
    assert len(loader.grid()) == 0


def test_blocks(sample_file: Path):
    """Test that blocks are split on blank lines."""
    assert Loader(sample_file).blocks() == ["  line1\nline2", "line3 -4"]


def test_ints(sample_file: Path):
    """Test that all integers of the file are returned in one list."""
    assert Loader(sample_file).ints() == [1, 2, 3, -4]
    assert Loader(sample_file).ints(signed=False) == [1, 2, 3, 4]


def test_int_rows(tmp_path: Path):
    """Test that integers are grouped per non-empty line."""
    p = tmp_path / "robots.txt"
    p.write_text("p=0,4 v=3,-3\n\np=6,3 v=-1,-3\n")
    assert Loader(p).int_rows() == [(0, 4, 3, -3), (6, 3, -1, -3)]


def test_grid(tmp_path: Path):
    """Test that the file is loaded as a Grid, optionally converting the characters."""
    p = tmp_path / "heights.txt"
    p.write_text("012\n345\n")

    characters = Loader(p).grid()
    assert isinstance(characters, Grid)
    assert characters[2, 1] == "5"

    numbers = Loader(p).grid(int)
    assert numbers[2, 1] == 5
    assert (numbers.width, numbers.height) == (3, 2)
