"""Run puzzle files and check them against their stored answers."""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import time
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType
from typing import Any

from ..data_files import _RELATIVE_BASE_PATH


@dataclass(slots=True)
class Outcome:
    """
    The result of one part of a puzzle on one data file.

    Attributes
    ----------
    puzzle : str
        Name of the puzzle, for example "2024-18".
    part : int
        The part, 1 or 2 (0 when the file could not be imported).
    kind : str
        "example" or "input".
    answer : Any
        What the part returned.
    expected : Any
        The stored answer, None when there is none.
    seconds : float
        How long the part took.
    error : str
        The error message when the part crashed, otherwise empty.
    """

    puzzle: str
    part: int
    kind: str
    answer: Any
    expected: Any
    seconds: float
    error: str = ""

    @property
    def status(self) -> str:
        """
        str: "ok", "WRONG", "ERROR" or "unchecked".

        An answer is unchecked when there is no stored answer, or when it is still the 0
        placeholder from the template.
        """
        if self.error:
            return "ERROR"
        if self.expected is None or self.expected == 0:
            return "unchecked"
        return "ok" if self.answer == self.expected else "WRONG"


def load_puzzle(path: Path) -> ModuleType:
    """Import a puzzle file as a module."""
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {path}.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_puzzle(
    path: Path,
    parts: tuple[int, ...] = (1, 2),
    kinds: tuple[str, ...] = ("example", "input"),
) -> list[Outcome]:
    """
    Run the parts of one puzzle file on its example and input data.

    The puzzle file follows the template: part1 and part2 take the data file, and the
    answers are stored in ANSWER_EXAMPLE_PART_1 etc. Some puzzles use different numbers for
    the example (a smaller map, fewer steps). Those are keyword arguments of the part with
    the real value as default, and the example values go in EXAMPLE_KWARGS_PART_1 and
    EXAMPLE_KWARGS_PART_2, for example {"width": 7, "height": 7}.

    Parameters
    ----------
    path : Path
        The puzzle file.
    parts : tuple[int, ...], optional
        The parts to run, by default both.
    kinds : tuple[str, ...], optional
        The data to run on, by default ("example", "input").

    Returns
    -------
    list[Outcome]
        One outcome per part and kind of data.
    """
    name = f"{path.parent.parent.name}-{path.stem.removeprefix('day_')}"
    try:
        module = load_puzzle(path)
    # A broken puzzle is reported as an error, it should not stop the other puzzles.
    except Exception as error:  # noqa: BLE001
        return [Outcome(name, 0, "import", None, None, 0.0, f"{type(error).__name__}: {error}")]

    outcomes = []
    for part in parts:
        for kind in kinds:
            if kind == "example":
                file = getattr(module, f"example_file_{part}", None) or getattr(
                    module, "example_file", None
                )
                kwargs = getattr(module, f"EXAMPLE_KWARGS_PART_{part}", {})
            else:
                file, kwargs = getattr(module, "input_file", None), {}

            expected = getattr(module, f"ANSWER_{kind.upper()}_PART_{part}", None)
            answer, error = None, ""
            started = time.perf_counter()
            try:
                # Puzzles like to print; keep the overview readable.
                with contextlib.redirect_stdout(io.StringIO()):
                    answer = getattr(module, f"part{part}")(file, **kwargs)
            except Exception as problem:  # noqa: BLE001
                error = f"{type(problem).__name__}: {problem}"
            seconds = time.perf_counter() - started
            outcomes.append(Outcome(name, part, kind, answer, expected, seconds, error))

    return outcomes


def find_puzzles(selection: list[str], base_path: Path = _RELATIVE_BASE_PATH) -> list[Path]:
    """
    Find the puzzle files for a selection from the command line.

    Parameters
    ----------
    selection : list[str]
        ["2024", "18"] for one day, ["2024"] for a year, ["all"] (or nothing) for every
        puzzle, or paths to puzzle files.
    base_path : Path, optional
        The folder with the year folders, by default the src folder.

    Returns
    -------
    list[Path]
        The puzzle files, sorted.
    """
    if selection and selection[0].endswith(".py"):
        return [Path(item) for item in selection]

    year = "20*" if not selection or selection[0] == "all" else selection[0]
    day = f"day_{int(selection[1]):02}.py" if len(selection) > 1 else "day_*.py"
    return sorted(base_path.glob(f"{year}/python/{day}"))


def main(arguments: list[str] | None = None) -> int:
    """
    Run puzzles from the command line and print a line per part.

    Usage: python -m aoc 2024 18 [--part 1] [--example | --input]

    Returns
    -------
    int
        Exit code: 1 when an answer is wrong or a part crashed, otherwise 0.
    """
    parser = argparse.ArgumentParser(prog="aoc", description="Run and time AoC solutions.")
    parser.add_argument("selection", nargs="*", help='"YEAR DAY", "YEAR", "all" or file paths')
    parser.add_argument("-p", "--part", type=int, choices=(1, 2), help="only run this part")
    parser.add_argument("-e", "--example", action="store_true", help="only the example data")
    parser.add_argument("-i", "--input", action="store_true", help="only the input data")
    options = parser.parse_args(arguments)

    parts = (options.part,) if options.part else (1, 2)
    if options.example:
        kinds = ("example",)
    elif options.input:
        kinds = ("input",)
    else:
        kinds = ("example", "input")

    failures = 0
    for path in find_puzzles(options.selection):
        for outcome in run_puzzle(path, parts, kinds):
            failures += outcome.status in ("WRONG", "ERROR")
            detail = outcome.error or repr(outcome.answer)
            if outcome.status == "WRONG":
                detail += f" (expected {outcome.expected!r})"
            print(
                f"{outcome.puzzle}  part {outcome.part}  {outcome.kind:<7}  "
                f"{outcome.status:<9}  {outcome.seconds:8.3f}s  {detail}"
            )

    return 1 if failures else 0
