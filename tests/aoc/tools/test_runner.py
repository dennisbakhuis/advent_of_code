"""Tests for the puzzle runner."""

from pathlib import Path

import pytest

from aoc.tools.runner import find_puzzles, main, run_puzzle

PUZZLE = """
from pathlib import Path

example_file = Path(__file__).parent / "example.txt"
input_file = Path(__file__).parent / "input.txt"

EXAMPLE_KWARGS_PART_2 = {"factor": 2}


def part1(input_file: Path) -> int:
    return len(input_file.read_text())


def part2(input_file: Path, factor: int = 10) -> int:
    return len(input_file.read_text()) * factor


ANSWER_EXAMPLE_PART_1 = 3
ANSWER_EXAMPLE_PART_2 = 6
ANSWER_INPUT_PART_1 = 999
ANSWER_INPUT_PART_2 = 0
"""


@pytest.fixture
def puzzle(tmp_path: Path) -> Path:
    """Write a tiny puzzle file with its data in the layout of the repository."""
    folder = tmp_path / "2099" / "python"
    folder.mkdir(parents=True)
    (folder / "example.txt").write_text("abc")
    (folder / "input.txt").write_text("abcde")
    path = folder / "day_01.py"
    path.write_text(PUZZLE)
    return path


def test_run_puzzle(puzzle: Path):
    """Test the status of every part, including example keyword arguments."""
    outcomes = {(o.part, o.kind): o for o in run_puzzle(puzzle)}
    assert outcomes[1, "example"].status == "ok"
    assert outcomes[2, "example"].answer == 6
    assert outcomes[2, "example"].status == "ok"
    assert outcomes[1, "input"].status == "WRONG"
    assert outcomes[2, "input"].answer == 50
    assert outcomes[2, "input"].status == "unchecked"
    assert outcomes[1, "example"].puzzle == "2099-01"


def test_run_puzzle_import_error(tmp_path: Path):
    """Test that a puzzle that cannot be imported gives one error outcome."""
    path = tmp_path / "day_02.py"
    path.write_text("raise KeyError('no data')")
    (outcome,) = run_puzzle(path)
    assert outcome.status == "ERROR"
    assert "KeyError" in outcome.error


def test_find_puzzles(puzzle: Path):
    """Test selecting a day, a year, everything and explicit files."""
    base = puzzle.parents[2]
    assert find_puzzles(["2099", "1"], base) == [puzzle]
    assert find_puzzles(["2099"], base) == [puzzle]
    assert find_puzzles([], base) == [puzzle]
    assert find_puzzles([str(puzzle)]) == [puzzle]


def test_main_exit_code(puzzle: Path, capsys):
    """Test that main prints a line per part and fails on a wrong answer."""
    assert main([str(puzzle), "--example"]) == 0
    assert main([str(puzzle), "--input", "--part", "1"]) == 1
    output = capsys.readouterr().out
    assert "WRONG" in output
    assert output.count("\n") == 3
