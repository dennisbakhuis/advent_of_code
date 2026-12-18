"""Download the puzzle input, puzzle text and candidate examples of Advent of Code days."""

import argparse
import logging
import os
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx
from bs4 import BeautifulSoup
from markdownify import markdownify

from ..data_files import _DATA_PATH, day_folder

BASE_URL = "https://adventofcode.com"
SESSION_FILE = Path.home() / ".config" / "aoc" / "session"
USER_AGENT = "aoc-fetch (personal archive of my own puzzle data, one request per file)"
PAUSE_SECONDS = 1.0

logging.getLogger("httpx").setLevel(logging.WARNING)


class FetchError(Exception):
    """Raised when a download fails in a way the user has to fix."""


def read_session() -> str:
    """
    Read the AoC session cookie.

    The AOC_SESSION environment variable is used first, then ~/.config/aoc/session.

    Returns
    -------
    str
        The value of the session cookie of adventofcode.com.
    """
    session = os.environ.get("AOC_SESSION", "").strip()
    if not session and SESSION_FILE.exists():
        session = SESSION_FILE.read_text().strip()
    if not session:
        raise FetchError(
            "No session cookie. Copy the 'session' cookie of adventofcode.com from your "
            f"browser into {SESSION_FILE} or the AOC_SESSION environment variable."
        )
    return session


def last_day(year: int) -> int:
    """Return the number of puzzle days of a year."""
    return 12 if year >= 2025 else 25


def unlocked_days(year: int, now: datetime | None = None) -> list[int]:
    """
    List the days of a year that are unlocked.

    Puzzles unlock at midnight US Eastern time on December 1st.

    Parameters
    ----------
    year : int
        The year of the event.
    now : datetime, optional
        The moment to check, by default the current time.

    Returns
    -------
    list[int]
        The unlocked days, in order.
    """
    now = now or datetime.now(ZoneInfo("America/New_York"))
    now = now.astimezone(ZoneInfo("America/New_York"))
    if now.year < year or (now.year == year and now.month < 12):
        return []
    if now.year > year:
        return list(range(1, last_day(year) + 1))
    return list(range(1, min(now.day, last_day(year)) + 1))


def parse_puzzle(html: str) -> tuple[list[str], list[list[str]]]:
    """
    Split a puzzle page into the text of its parts and the code blocks of each part.

    Parameters
    ----------
    html : str
        The html of the puzzle page.

    Returns
    -------
    tuple[list[str], list[list[str]]]
        The markdown of each available part, and per part its code blocks. The examples are
        among the code blocks, but so are walkthroughs and expected outputs.
    """
    articles = BeautifulSoup(html, "html.parser").select("article.day-desc")
    parts = [markdownify(str(article), heading_style="ATX").strip() + "\n" for article in articles]
    blocks = [[code.get_text() for code in article.select("pre > code")] for article in articles]
    return parts, blocks


class Fetcher:
    """Download the data of puzzle days into the data folder."""

    def __init__(self, session: str, data_path: Path = _DATA_PATH, pause: float = PAUSE_SECONDS):
        """Initialize the client with the session cookie."""
        self.data_path = data_path
        self.pause = pause
        self.client = httpx.Client(
            base_url=BASE_URL,
            cookies={"session": session},
            headers={"User-Agent": USER_AGENT},
            follow_redirects=True,
            timeout=30,
        )

    def get(self, path: str) -> str:
        """Download a page, with a pause so the server is never hammered."""
        time.sleep(self.pause)
        response = self.client.get(path)
        if response.status_code in (400, 401, 403):
            raise FetchError("The server refused the session cookie, it probably expired.")
        if response.status_code == 404:
            raise FetchError(f"{path} is not available (yet).")
        response.raise_for_status()
        return response.text

    def fetch_day(self, year: int, day: int, refresh: bool = False) -> list[str]:
        """
        Download what is missing for one day.

        Every code block of a new puzzle part is saved as a numbered example file
        (example_1.txt, example_2.txt, ...), continuing after the examples that exist. These
        are candidates: delete the ones that are no example and list the others per part in
        answers.toml.

        Parameters
        ----------
        year : int
            The year of the event.
        day : int
            The day of the puzzle.
        refresh : bool, optional
            Download the puzzle text again, for example after solving part one,
            by default False. Existing input and example files are never overwritten.

        Returns
        -------
        list[str]
            The names of the files that were written.
        """
        folder = day_folder(self.data_path, year, day)
        folder.mkdir(parents=True, exist_ok=True)
        written = []

        input_file = folder / "input.txt"
        if not input_file.exists():
            input_file.write_text(self.get(f"/{year}/day/{day}/input"))
            written.append(input_file.name)

        puzzles = [folder / "puzzle1.md", folder / "puzzle2.md"]
        if refresh or not all(path.exists() for path in puzzles):
            parts, blocks = parse_puzzle(self.get(f"/{year}/day/{day}"))
            for path, text, part_blocks in zip(puzzles, parts, blocks, strict=False):
                is_new = not path.exists()
                if refresh or is_new:
                    path.write_text(text)
                    written.append(path.name)
                if is_new:
                    written += self._save_examples(folder, part_blocks)

        return written

    @staticmethod
    def _save_examples(folder: Path, blocks: list[str]) -> list[str]:
        """Save code blocks as example files after the examples that exist."""
        if not blocks:
            return []

        single = folder / "example.txt"
        if single.exists():
            single.rename(folder / "example_1.txt")

        numbers = [int(path.stem.split("_")[1]) for path in folder.glob("example_[0-9]*.txt")]
        names = []
        for number, block in enumerate(blocks, start=max(numbers, default=0) + 1):
            (folder / f"example_{number}.txt").write_text(block)
            names.append(f"example_{number}.txt")
        return names


def main(arguments: list[str] | None = None) -> int:
    """
    Run the downloader from the command line.

    Examples are ``aoc-fetch 2024 5`` for one day, ``aoc-fetch 2024`` for all unlocked days
    of a year, and ``aoc-fetch`` for the current event.
    """
    parser = argparse.ArgumentParser(description="Download Advent of Code puzzle data.")
    parser.add_argument("year", type=int, nargs="?", help="year, default the current event")
    parser.add_argument("day", type=int, nargs="?", help="day, default all unlocked days")
    parser.add_argument("--refresh", action="store_true", help="download the puzzle text again")
    args = parser.parse_args(arguments)

    now = datetime.now(ZoneInfo("America/New_York"))
    year = args.year or (now.year if now.month == 12 else now.year - 1)
    days = [args.day] if args.day else unlocked_days(year)

    try:
        fetcher = Fetcher(read_session())
        for day in days:
            written = fetcher.fetch_day(year, day, args.refresh)
            print(f"{year} day {day:02}: {', '.join(written) if written else 'up to date'}")
    except FetchError as error:
        print(error)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
