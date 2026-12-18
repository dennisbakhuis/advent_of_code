"""
Test the examples of all Advent of Code puzzles.

Every part runs on its example data and is compared with the stored answer. Set the
environment variable AOC_CHECK_INPUTS=1 to also check the answers on the real inputs.
"""

import os
from pathlib import Path

import pytest

from aoc.tools.runner import run_puzzle

python_puzzles = sorted(Path("src").glob("20*/python/day*.py"))


def puzzle_id(path: Path) -> str:
    """Name a puzzle by year and day, for example 2024-18, so one day can be selected."""
    return f"{path.parent.parent.name}-{path.stem.removeprefix('day_')}"


kinds = ("example", "input") if os.environ.get("AOC_CHECK_INPUTS") else ("example",)


@pytest.mark.parametrize("part", [1, 2])
@pytest.mark.parametrize("puzzle_path", python_puzzles, ids=puzzle_id)
def test_puzzle(puzzle_path: Path, part: int) -> None:
    """Test one part of a puzzle; parts without a stored answer only need to run, parts marked wip may fail."""
    for outcome in run_puzzle(puzzle_path, parts=(part,), kinds=kinds):
        assert outcome.status in ("ok", "unchecked", "wip"), (
            f"{outcome.puzzle} part {outcome.part} ({outcome.kind}): "
            f"{outcome.error or outcome.answer!r}, expected {outcome.expected!r}"
        )
