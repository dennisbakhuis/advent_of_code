"""Tests for the new day script."""

from pathlib import Path

from aoc.tools.new_day import create_answers, new_day

TEMPLATE = "YEAR = \"'YEAR'\"\nDAY = \"'DAY'\"\n"


def make_paths(tmp_path: Path) -> tuple[Path, Path, Path]:
    """Create a src folder, a data folder and a template."""
    template = tmp_path / "template.py"
    template.write_text(TEMPLATE)
    return tmp_path / "src", tmp_path / "data", template


def test_new_day_creates_solution_and_answers(tmp_path: Path):
    """Test that the solution gets its year and day and the answers file is created."""
    src, data, template = make_paths(tmp_path)

    created = new_day(2026, 3, fetch=False, src_path=src, data_path=data, template=template)

    assert (src / "2026" / "python" / "day_03.py").read_text() == "YEAR = 2026\nDAY = 3\n"
    assert (data / "2026" / "day03" / "answers.toml").exists()
    assert created[-1] == "answers.toml"


def test_new_day_never_overwrites(tmp_path: Path):
    """Test that a started day keeps its solution and answers."""
    src, data, template = make_paths(tmp_path)
    new_day(2026, 3, fetch=False, src_path=src, data_path=data, template=template)
    solution = src / "2026" / "python" / "day_03.py"
    answers = data / "2026" / "day03" / "answers.toml"
    solution.write_text("my solution")
    answers.write_text("[part1]\ninput = 1\n")

    created = new_day(2026, 3, fetch=False, src_path=src, data_path=data, template=template)

    assert created == []
    assert solution.read_text() == "my solution"
    assert answers.read_text() == "[part1]\ninput = 1\n"


def test_answers_list_existing_examples_in_order(tmp_path: Path):
    """Test that every example file is listed unchecked, sorted by number."""
    for name in ("example_10.txt", "example_2.txt", "example_1.txt"):
        (tmp_path / name).write_text("x")

    create_answers(tmp_path)
    text = (tmp_path / "answers.toml").read_text()

    assert text.index("example_1.txt") < text.index("example_2.txt") < text.index("example_10.txt")
    assert "answer =" not in text.split("[part1]")[1]


def test_answers_without_examples(tmp_path: Path):
    """Test that a day without example files gets empty example lists."""
    create_answers(tmp_path)
    text = (tmp_path / "answers.toml").read_text()
    assert text.count("examples = []") == 2
