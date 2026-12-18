"""Object to hold AoC data files."""

import os
import re
from pathlib import Path
from typing import Any

_RELATIVE_BASE_PATH = Path(os.environ.get("AOC_BASE_PATH", Path(__file__).parent.parent))
_DATA_PATH = Path(os.environ.get("AOC_DATA_PATH", Path(__file__).parent.parent.parent / "data"))

_DAY_FOLDER = re.compile(r"^day(\d{2})$")


def day_folder(data_path: Path, year: int, day: int) -> Path:
    """Return the folder of a puzzle day, for example data/2024/day05."""
    return data_path / str(year) / f"day{int(day):02}"


class _DataPaths(dict):
    """
    Data file paths per (year, day).

    A day without data gives the path where its file is expected, instead of a KeyError.
    That way a fresh puzzle file can be imported (and tested) before the data is there.
    """

    def __init__(self, data_path: Path, filename: str):
        """Remember where missing files would be."""
        super().__init__()
        self._data_path = data_path
        self._filename = filename

    def __missing__(self, key: tuple[int, int]) -> Path:
        """Return the expected path of a day without data."""
        year, day = key
        return day_folder(self._data_path, year, day) / self._filename


class _ExamplePaths(dict):
    """Example paths per (year, day), an empty list for a day without examples."""

    def __missing__(self, key: tuple[int, int]) -> list[Path]:
        """Return no examples for a day without example files."""
        return []


class DataFiles:
    """
    Object to hold the AoC data files.

    Every puzzle has its own folder, data/<year>/day<DD>/, with input.txt, example.txt (or
    example_1.txt, example_2.txt, ... when a puzzle has more examples) and the puzzle text. The examples
    attribute always gives a list of paths per day: one path for a single example.
    The data path can be changed with the AOC_DATA_PATH environment variable, by default it
    is the data folder of this repository.
    """

    def __init__(self, data_path: Path = _DATA_PATH):
        """Initialize the object."""
        self._data_path = data_path
        self._get_input_files()
        self._get_example_files()
        self._get_examples()

    def _days(self):
        """Yield (year, day, folder) for every day folder."""
        for folder in sorted(self._data_path.glob("*/day*")):
            match = _DAY_FOLDER.match(folder.name)
            if folder.is_dir() and folder.parent.name.isdigit() and match:
                yield int(folder.parent.name), int(match.group(1)), folder

    def _get_input_files(self):
        """Get the input files."""
        self.input_files = _DataPaths(self._data_path, "input.txt")

        for year, day, folder in self._days():
            if (folder / "input.txt").exists():
                self.input_files[(year, day)] = folder / "input.txt"

    def _get_example_files(self):
        """Get the example files."""
        self.example_files: dict[tuple[int, int], Any] = _DataPaths(self._data_path, "example.txt")

        for year, day, folder in self._days():
            numbered = {
                int(path.stem.split("_")[1]): path for path in folder.glob("example_[0-9]*.txt")
            }
            if numbered:
                self.example_files[(year, day)] = dict(sorted(numbered.items()))
            elif (folder / "example.txt").exists():
                self.example_files[(year, day)] = folder / "example.txt"

    def _get_examples(self):
        """Get the examples as a sorted list of files per day."""
        self.examples: dict[tuple[int, int], list[Path]] = _ExamplePaths()

        for year, day, folder in self._days():
            numbered = sorted(
                folder.glob("example_[0-9]*.txt"), key=lambda path: int(path.stem.split("_")[1])
            )
            if numbered:
                self.examples[(year, day)] = numbered
            elif (folder / "example.txt").exists():
                self.examples[(year, day)] = [folder / "example.txt"]

    def show_data_files(self):
        """Show the data files."""
        print("Input files:")
        for key, value in self.input_files.items():
            print(key, value)

        print("\nExample files:")
        for key, value in self.example_files.items():  # type: ignore
            print(key, value)

        print("\nExamples per day:")
        for (year, day), paths in self.examples.items():
            print(f"{year} day {day}: {len(paths)} example{'s' if len(paths) != 1 else ''}")
