"""Run puzzle files and check them against their stored answers."""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import time
import tomllib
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
        "example", "example N" for a puzzle with several examples, or "input".
    answer : Any
        What the part returned.
    expected : Any
        The stored answer, None when there is none.
    seconds : float
        How long the part took.
    error : str
        The error message when the part crashed, otherwise empty.
    wip : bool
        The part is marked as work in progress in answers.toml.
    """

    puzzle: str
    part: int
    kind: str
    answer: Any
    expected: Any
    seconds: float
    error: str = ""
    wip: bool = False

    @property
    def status(self) -> str:
        """
        str: "ok", "WRONG", "ERROR", "unchecked" or "wip".

        An answer is unchecked when there is no stored answer. A part marked as work in
        progress reports "wip" instead of "WRONG" or "ERROR", so it does not fail the tests.
        """
        if self.error or (self.expected is not None and self.answer != self.expected):
            return "wip" if self.wip else ("ERROR" if self.error else "WRONG")
        return "unchecked" if self.expected is None else "ok"


def load_puzzle(path: Path) -> ModuleType:
    """Import a puzzle file as a module."""
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {path}.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_answers(folder: Path) -> dict[str, Any] | None:
    """
    Load the answers of a day from its data folder.

    Parameters
    ----------
    folder : Path
        The data folder of the day, for example data/2026/day02.

    Returns
    -------
    dict or None
        The contents of answers.toml, None when the day has no such file.
    """
    path = folder / "answers.toml"
    if not path.exists():
        return None
    with path.open("rb") as file:
        return tomllib.load(file)


def _example_runs(module: ModuleType, part: int) -> list[tuple[str, Path, dict[str, Any], Any]]:
    """
    List the example runs of a part as (label, file, keyword arguments, expected answer).

    The examples of a part are listed in answers.toml in the data folder of the day:

        [part1]
        input = 74
        examples = [{ file = "example_1.txt", answer = 16, kwargs = { size = 7 } }]

    A part only runs the examples listed for it. An example without an answer runs without
    being checked. A day without an answers file runs every example file unchecked.
    """
    files = getattr(module, "example_files", [])
    if not files:
        return []

    answers = load_answers(files[0].parent)
    if answers is None:
        return [(_label(file, files), file, {}, None) for file in files]

    entries = answers.get(f"part{part}", {}).get("examples", [])
    return [
        (
            _label(files[0].parent / entry["file"], files),
            files[0].parent / entry["file"],
            entry.get("kwargs", {}),
            entry.get("answer"),
        )
        for entry in entries
    ]


def _label(file: Path, files: list[Path]) -> str:
    """Name an example run: "example" for a single example, otherwise "example 2" etc."""
    return "example" if len(files) == 1 else file.stem.replace("_", " ")


def run_puzzle(
    path: Path,
    parts: tuple[int, ...] = (1, 2),
    kinds: tuple[str, ...] = ("example", "input"),
) -> list[Outcome]:
    """
    Run the parts of one puzzle file on its example and input data.

    The puzzle file follows the template: part1 and part2 take the data file. The answers and
    the example files per part are in answers.toml in the data folder of the day. Some puzzles
    use different numbers for the example (a smaller map, fewer steps). Those are keyword
    arguments of the part with the real value as default, and the example values are the
    kwargs of that example in answers.toml.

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
    input_file = getattr(module, "input_file", None)
    folder_answers = load_answers(input_file.parent) if input_file else None
    for part in parts:
        wip = bool((folder_answers or {}).get(f"part{part}", {}).get("wip", False))
        for kind in kinds:
            if kind == "example":
                runs = _example_runs(module, part)
            else:
                expected = (folder_answers or {}).get(f"part{part}", {}).get("input")
                runs = [("input", input_file, {}, expected)]

            for label, file, kwargs, expected in runs:
                answer, error = None, ""
                started = time.perf_counter()
                try:
                    # Puzzles like to print; keep the overview readable.
                    with contextlib.redirect_stdout(io.StringIO()):
                        answer = getattr(module, f"part{part}")(file, **kwargs)
                except Exception as problem:  # noqa: BLE001
                    error = f"{type(problem).__name__}: {problem}"
                seconds = time.perf_counter() - started
                outcomes.append(Outcome(name, part, label, answer, expected, seconds, error, wip))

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
        outcomes = run_puzzle(path, parts, kinds)
        for outcome in outcomes:
            failures += outcome.status in ("WRONG", "ERROR")
            detail = outcome.error or repr(outcome.answer)
            if outcome.expected is not None and outcome.answer != outcome.expected:
                detail += f" (expected {outcome.expected!r})"
            print(
                f"{outcome.puzzle}  part {outcome.part}  {outcome.kind:<7}  "
                f"{outcome.status:<9}  {outcome.seconds:8.3f}s  {detail}"
            )

        if len(kinds) == 2:
            for part in parts:
                part_outcomes = [outcome for outcome in outcomes if outcome.part == part]
                solved = part_outcomes and all(outcome.status == "ok" for outcome in part_outcomes)
                if solved and part_outcomes[0].wip:
                    print(
                        f"{part_outcomes[0].puzzle}  part {part}  all ok: "
                        "remove wip = true from answers.toml"
                    )

    return 1 if failures else 0
