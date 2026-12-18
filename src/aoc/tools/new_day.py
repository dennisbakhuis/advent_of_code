"""Create the boilerplate for a new puzzle day: solution file, data folder and answers file."""

import argparse
from pathlib import Path

from ..data_files import _DATA_PATH, _RELATIVE_BASE_PATH, day_folder
from .fetch import Fetcher, FetchError, read_session

TEMPLATE = Path(__file__).parent.parent.parent / "templates" / "python_template.py"

ANSWERS_HEADER = """\
# The examples each part runs and the answers, filled in as you solve the day:
#   examples = [{ file = "example_1.txt", answer = 16, kwargs = { size = 7 } }]
# An example without an answer runs unchecked. Add input = <answer> once the site accepts it.
# wip = true marks a part as work in progress: a wrong answer is shown but the tests still
# pass. Remove it when the part is solved.
"""


def create_solution(year: int, day: int, src_path: Path, template: Path) -> Path | None:
    """
    Create the solution file of a day from the template.

    Parameters
    ----------
    year : int
        The year of the event.
    day : int
        The day of the puzzle.
    src_path : Path
        The folder with the year folders, by default the src folder.
    template : Path
        The template file with the 'YEAR' and 'DAY' placeholders.

    Returns
    -------
    Path or None
        The new file, None when it already exists (it is never overwritten).
    """
    path = src_path / str(year) / "python" / f"day_{day:02}.py"
    if path.exists():
        return None

    text = template.read_text().replace("\"'YEAR'\"", str(year)).replace("\"'DAY'\"", str(day))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def create_answers(folder: Path) -> Path | None:
    """
    Create the answers file of a day with every example file listed unchecked.

    Returns
    -------
    Path or None
        The new file, None when it already exists (it is never overwritten).
    """
    path = folder / "answers.toml"
    if path.exists():
        return None

    examples = sorted(
        folder.glob("example*.txt"),
        key=lambda file: int(file.stem.rpartition("_")[2]) if "_" in file.stem else 0,
    )
    listed = "".join(f'    {{ file = "{file.name}" }},\n' for file in examples)
    part1 = f"examples = [\n{listed}]" if listed else "examples = []"
    path.write_text(
        f"{ANSWERS_HEADER}\n[part1]\nwip = true\n{part1}\n\n[part2]\nwip = true\nexamples = []\n"
    )
    return path


def new_day(
    year: int,
    day: int,
    fetch: bool = True,
    src_path: Path = _RELATIVE_BASE_PATH,
    data_path: Path = _DATA_PATH,
    template: Path = TEMPLATE,
) -> list[str]:
    """
    Set up a new day: solution file, puzzle data and an answers file.

    Existing files are never overwritten, so running it again for a started day is safe.

    Parameters
    ----------
    year : int
        The year of the event.
    day : int
        The day of the puzzle.
    fetch : bool, optional
        Download the input and puzzle text, by default True. A failed download is reported
        and the rest is still created.
    src_path : Path, optional
        The folder with the year folders, by default the src folder.
    data_path : Path, optional
        The folder with the data of all years, by default the data folder.
    template : Path, optional
        The solution template.

    Returns
    -------
    list[str]
        What was created, for example ["src/2026/python/day_03.py", "answers.toml"].
    """
    folder = day_folder(data_path, year, day)
    folder.mkdir(parents=True, exist_ok=True)
    created = []

    if fetch:
        try:
            created += Fetcher(read_session(), data_path).fetch_day(year, day)
        except FetchError as error:
            print(f"Nothing downloaded: {error}")

    solution = create_solution(year, day, src_path, template)
    if solution:
        created.append(str(solution.relative_to(src_path.parent)))

    answers = create_answers(folder)
    if answers:
        created.append(answers.name)

    return created


def main(arguments: list[str] | None = None) -> int:
    """
    Run from the command line: aoc-new 2026 3.

    Returns
    -------
    int
        Exit code, always 0 (a failed download is only a warning).
    """
    parser = argparse.ArgumentParser(description="Create the boilerplate of a new puzzle day.")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("--no-fetch", action="store_true", help="do not download anything")
    options = parser.parse_args(arguments)

    created = new_day(options.year, options.day, fetch=not options.no_fetch)
    print(f"{options.year} day {options.day:02}: {', '.join(created) if created else 'up to date'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
