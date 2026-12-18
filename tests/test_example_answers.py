"""Check that the answers in the data folder fit their example files."""

import tomllib

import pytest

import aoc

answer_files = sorted(aoc.DATA._data_path.glob("*/day*/answers.toml"))


def day_id(path) -> str:
    """Name a day by year and day, for example 2024-day18."""
    return f"{path.parent.parent.name}-{path.parent.name}"


@pytest.mark.parametrize("answer_file", answer_files, ids=day_id)
def test_answers_fit_examples(answer_file) -> None:
    """Test that the examples of every part exist and that every example file is used."""
    folder = answer_file.parent
    with answer_file.open("rb") as file:
        answers = tomllib.load(file)

    assert answers
    used = set()
    for part, table in answers.items():
        assert part in ("part1", "part2")
        assert set(table) <= {"input", "examples", "wip"}
        for entry in table.get("examples", []):
            assert (folder / entry["file"]).exists(), f"{part}: {entry['file']} does not exist"
            assert set(entry) <= {"file", "answer", "kwargs"}
            used.add(entry["file"])

    on_disk = {path.name for path in folder.glob("example*.txt")}
    assert on_disk <= used or not used, f"unused examples: {sorted(on_disk - used)}"
