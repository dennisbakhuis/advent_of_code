"""Tests for the DataFiles class."""

from io import StringIO
from pathlib import Path
from unittest.mock import patch

import pytest

from aoc import DataFiles


@pytest.fixture
def mock_data_structure(tmp_path: Path):
    """
    Create a mock directory structure with input and example files.

    Structure:
    tmp_path/
        2022/
            day01/
                input.txt
                example.txt
            day02/
                input.txt
                example_1.txt
                example_2.txt
        2023/
            day01/
                input.txt
                example.txt

    Returns
    -------
    Path
        The temporary base directory.
    """
    files = {
        (2022, 1): ("input.txt", "example.txt"),
        (2022, 2): ("input.txt", "example_1.txt", "example_2.txt"),
        (2023, 1): ("input.txt", "example.txt"),
    }
    for (year, day), names in files.items():
        folder = tmp_path / str(year) / f"day{day:02}"
        folder.mkdir(parents=True)
        for name in names:
            (folder / name).write_text(f"{name} for day {day}, {year}")

    return tmp_path


@pytest.fixture
def datafiles_instance(mock_data_structure):
    """
    Create a DataFiles instance with the provided mock data path.

    Returns
    -------
    DataFiles
        A DataFiles instance pointed to the mock directory structure.
    """
    return DataFiles(data_path=mock_data_structure)


def test_initialization(datafiles_instance):
    """
    Test DataFiles initialization.

    Ensures that input_files and example_files dictionaries are populated
    correctly upon initialization.
    """
    df = datafiles_instance
    # Check input files
    assert (2022, 1) in df.input_files
    assert (2022, 2) in df.input_files
    assert (2023, 1) in df.input_files

    # Check example files
    assert (2022, 1) in df.example_files
    assert (2022, 2) in df.example_files
    assert (2023, 1) in df.example_files


def test_input_files(datafiles_instance):
    """
    Test input_files dictionary.

    Ensures that the correct input files are found and indexed by (year, day).
    """
    df = datafiles_instance
    assert df.input_files[(2022, 1)].name == "input.txt"
    assert df.input_files[(2022, 2)].name == "input.txt"
    assert df.input_files[(2023, 1)].name == "input.txt"


def test_example_files_single(datafiles_instance):
    """
    Test example_files dictionary for cases with a single example file per day.

    Ensures that when only one example file is present, the value is a single Path.
    """
    df = datafiles_instance
    # For 2022, day 1 and for 2023, day 1 there's only one example file.
    assert isinstance(df.example_files[(2022, 1)], Path)
    assert df.example_files[(2022, 1)].name == "example.txt"
    assert isinstance(df.example_files[(2023, 1)], Path)
    assert df.example_files[(2023, 1)].name == "example.txt"


def test_example_files_multiple(datafiles_instance):
    """
    Test example_files dictionary for cases with multiple example files per day.

    Ensures that when multiple example files are present, the value is a dict mapping integers to Paths.
    """
    df = datafiles_instance
    assert isinstance(df.example_files[(2022, 2)], dict)
    example_dict = df.example_files[(2022, 2)]
    assert 1 in example_dict
    assert 2 in example_dict
    assert example_dict[1].name == "example_1.txt"
    assert example_dict[2].name == "example_2.txt"


def test_no_data_files(tmp_path):
    """
    Test initialization when no data files are found.

    Ensures that empty dictionaries are created if no matching files exist.
    """
    df = DataFiles(data_path=tmp_path)
    assert df.input_files == {}
    assert df.example_files == {}


def test_show_data_files(datafiles_instance):
    """
    Test the show_data_files method.

    Ensures that input and example files are printed correctly.
    """
    df = datafiles_instance
    with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
        df.show_data_files()
        output = mock_stdout.getvalue()
    # Just check a few strings to ensure correct printing
    assert "Input files:" in output
    assert "(2022, 1)" in output
    assert "input.txt" in output
    assert "Example files:" in output
    assert "(2022, 2)" in output
    assert "example_2.txt" in output


def test_missing_day_gives_expected_path(datafiles_instance):
    """Test that a day without data gives the path where the file is expected."""
    df = datafiles_instance
    assert df.input_files[(2022, 9)] == df._data_path / "2022" / "day09" / "input.txt"
    assert df.example_files[(2022, 9)].name == "example.txt"


def test_examples_single(datafiles_instance):
    """Test that a single example file gives a list with one path."""
    paths = datafiles_instance.examples[(2022, 1)]
    assert [path.name for path in paths] == ["example.txt"]


def test_examples_multiple_sorted_numerically(tmp_path):
    """Test that numbered examples are sorted by number, not by name."""
    folder = tmp_path / "2026" / "day03"
    folder.mkdir(parents=True)
    for number in (10, 2, 1):
        (folder / f"example_{number}.txt").write_text("x")

    df = DataFiles(data_path=tmp_path)
    assert [path.name for path in df.examples[(2026, 3)]] == [
        "example_1.txt",
        "example_2.txt",
        "example_10.txt",
    ]


def test_examples_missing_day_is_empty(datafiles_instance):
    """Test that a day without examples gives an empty list."""
    assert datafiles_instance.examples[(2022, 9)] == []


def test_show_data_files_counts_examples(datafiles_instance):
    """Test that the number of examples per day is printed."""
    with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
        datafiles_instance.show_data_files()
    output = mock_stdout.getvalue()
    assert "2022 day 1: 1 example" in output
    assert "2022 day 2: 4 examples" not in output
    assert "2022 day 2: 2 examples" in output
