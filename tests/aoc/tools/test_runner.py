"""Tests for the puzzle runner."""

from pathlib import Path

import pytest

from aoc.tools.runner import find_puzzles, main, run_puzzle

PUZZLE = """
from pathlib import Path

example_files = [Path(__file__).parent / "example.txt"]
input_file = Path(__file__).parent / "input.txt"


def part1(input_file: Path) -> int:
    return len(input_file.read_text())


def part2(input_file: Path, factor: int = 10) -> int:
    return len(input_file.read_text()) * factor
"""

ANSWERS = """
[part1]
input = 999
examples = [{ file = "example.txt", answer = 3 }]

[part2]
examples = [{ file = "example.txt", answer = 6, kwargs = { factor = 2 } }]
"""


@pytest.fixture
def puzzle(tmp_path: Path) -> Path:
    """Write a tiny puzzle file with its data in the layout of the repository."""
    folder = tmp_path / "2099" / "python"
    folder.mkdir(parents=True)
    (folder / "example.txt").write_text("abc")
    (folder / "answers.toml").write_text(ANSWERS)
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


def make_puzzle(tmp_path: Path, body: str, answers: str | None, examples: dict[str, str]) -> Path:
    """Write a puzzle with the given example files and an optional answers.toml."""
    folder = tmp_path / "2099" / "python"
    folder.mkdir(parents=True)
    for name, content in examples.items():
        (folder / name).write_text(content)
    (folder / "input.txt").write_text("abcde")
    if answers is not None:
        (folder / "answers.toml").write_text(answers)
    path = folder / "day_02.py"
    path.write_text(
        "from pathlib import Path\n"
        f"names = {list(examples)!r}\n"
        "example_files = [Path(__file__).parent / name for name in names]\n"
        "input_file = Path(__file__).parent / 'input.txt'\n"
        "def part1(input_file, **kwargs):\n"
        "    return len(input_file.read_text()) + kwargs.get('extra', 0)\n" + body
    )
    return path


def test_each_part_runs_its_own_examples(tmp_path: Path):
    """Test that a part runs only the examples listed for it, with their own kwargs."""
    answers = """
[part1]
examples = [
    { file = "example_1.txt", answer = 2 },
    { file = "example_2.txt", answer = 13, kwargs = { extra = 10 } },
]
"""
    path = make_puzzle(
        tmp_path, "", answers, {"example_1.txt": "ab", "example_2.txt": "abc", "example_3.txt": "a"}
    )

    outcomes = run_puzzle(path, parts=(1,), kinds=("example",))

    assert [(o.kind, o.answer, o.status) for o in outcomes] == [
        ("example 1", 2, "ok"),
        ("example 2", 13, "ok"),
    ]


def test_example_without_answer_is_unchecked(tmp_path: Path):
    """Test that an example listed without an answer runs but is not checked."""
    path = make_puzzle(
        tmp_path, "", '[part1]\nexamples = [{ file = "example.txt" }]\n', {"example.txt": "abc"}
    )

    (outcome,) = run_puzzle(path, parts=(1,), kinds=("example",))

    assert (outcome.answer, outcome.status) == (3, "unchecked")


def test_zero_is_a_real_answer(tmp_path: Path):
    """Test that an expected answer of 0 is checked and not seen as a placeholder."""
    path = make_puzzle(
        tmp_path,
        "",
        '[part1]\nexamples = [{ file = "example.txt", answer = 0 }]\n',
        {"example.txt": "abc"},
    )

    (outcome,) = run_puzzle(path, parts=(1,), kinds=("example",))

    assert outcome.status == "WRONG"


def test_day_without_answers_runs_every_example(tmp_path: Path):
    """Test that without answers.toml every example runs unchecked."""
    path = make_puzzle(tmp_path, "", None, {"example_1.txt": "ab", "example_2.txt": "abc"})

    outcomes = run_puzzle(path, parts=(1,), kinds=("example",))

    assert [(o.kind, o.status) for o in outcomes] == [
        ("example 1", "unchecked"),
        ("example 2", "unchecked"),
    ]


def test_wip_part_does_not_fail(tmp_path: Path):
    """Test that a wrong answer or a crash in a part marked wip is reported as wip."""
    answers = '[part1]\nwip = true\nexamples = [{ file = "example.txt", answer = 99 }]\n'
    path = make_puzzle(tmp_path, "", answers, {"example.txt": "abc"})

    (outcome,) = run_puzzle(path, parts=(1,), kinds=("example",))

    assert (outcome.answer, outcome.status) == (3, "wip")
    assert main([str(path), "--example"]) == 0


def test_main_reminds_to_remove_wip(tmp_path: Path, capsys):
    """Test that a wip part that is completely ok gets a reminder to remove the flag."""
    answers = '[part1]\nwip = true\ninput = 5\nexamples = [{ file = "example.txt", answer = 3 }]\n'
    path = make_puzzle(tmp_path, "", answers, {"example.txt": "abc"})

    assert main([str(path), "--part", "1"]) == 0

    assert "remove wip = true" in capsys.readouterr().out
