"""Tests for the puzzle downloader."""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx
import pytest

from aoc.tools.fetch import Fetcher, FetchError, parse_puzzle, read_session, unlocked_days

EASTERN = ZoneInfo("America/New_York")

PAGE_ONE = """
<main><article class="day-desc"><h2>--- Day 1: Test ---</h2>
<p>Given <em>this</em>:</p><pre><code>1 2
3 4
</code></pre></article></main>
"""

PAGE_TWO = PAGE_ONE.replace(
    "</main>",
    '<article class="day-desc"><h2 id="part2">--- Part Two ---</h2><p>More.</p></article></main>',
)


def make_fetcher(tmp_path: Path, pages: dict[str, tuple[int, str]], calls: list[str]) -> Fetcher:
    """Create a fetcher that answers from a dictionary instead of the network."""

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request.url.path)
        status, text = pages[request.url.path]
        return httpx.Response(status, text=text)

    fetcher = Fetcher("secret", data_path=tmp_path, pause=0)
    fetcher.client = httpx.Client(
        base_url="https://adventofcode.com", transport=httpx.MockTransport(handler)
    )
    return fetcher


def test_parse_puzzle():
    """Test that the parts and the example are found in a puzzle page."""
    parts, example = parse_puzzle(PAGE_TWO)
    assert len(parts) == 2
    assert parts[0].startswith("## --- Day 1: Test ---")
    assert "*this*" in parts[0]
    assert "Part Two" in parts[1]
    assert example == "1 2\n3 4\n"


def test_parse_puzzle_without_example():
    """Test a page with a single part and no code block."""
    parts, example = parse_puzzle('<article class="day-desc"><p>Hi</p></article>')
    assert len(parts) == 1
    assert example is None


@pytest.mark.parametrize(
    ("moment", "expected"),
    [
        (datetime(2024, 11, 30, 23, 59, tzinfo=EASTERN), 0),
        (datetime(2024, 12, 1, 0, 0, tzinfo=EASTERN), 1),
        (datetime(2024, 12, 9, 12, 0, tzinfo=EASTERN), 9),
        (datetime(2024, 12, 31, 12, 0, tzinfo=EASTERN), 25),
        (datetime(2025, 12, 20, 12, 0, tzinfo=EASTERN), 12),
        (datetime(2025, 3, 1, tzinfo=EASTERN), 25),
    ],
)
def test_unlocked_days(moment: datetime, expected: int):
    """Test the days that are unlocked at a moment."""
    year = 2025 if expected == 12 else 2024
    assert len(unlocked_days(year, moment)) == expected


def test_fetch_day(tmp_path: Path):
    """Test that a day is downloaded once and an existing file is left alone."""
    pages = {
        "/2024/day/1/input": (200, "data\n"),
        "/2024/day/1": (200, PAGE_TWO),
    }
    calls: list[str] = []
    fetcher = make_fetcher(tmp_path, pages, calls)

    written = fetcher.fetch_day(2024, 1)
    folder = tmp_path / "2024" / "day01"
    assert sorted(written) == ["example.txt", "input.txt", "puzzle1.md", "puzzle2.md"]
    assert (folder / "input.txt").read_text() == "data\n"
    assert (folder / "example.txt").read_text() == "1 2\n3 4\n"

    calls.clear()
    assert fetcher.fetch_day(2024, 1) == []
    assert calls == []


def test_fetch_day_part_two_later(tmp_path: Path):
    """Test that part two is picked up on a later run once it is available."""
    pages = {"/2024/day/1/input": (200, "data\n"), "/2024/day/1": (200, PAGE_ONE)}
    fetcher = make_fetcher(tmp_path, pages, [])
    assert "puzzle2.md" not in fetcher.fetch_day(2024, 1)

    pages["/2024/day/1"] = (200, PAGE_TWO)
    assert fetcher.fetch_day(2024, 1) == ["puzzle2.md"]


def test_fetch_day_bad_session(tmp_path: Path):
    """Test that a refused cookie gives a readable error."""
    fetcher = make_fetcher(tmp_path, {"/2024/day/1/input": (400, "log in")}, [])
    with pytest.raises(FetchError, match="expired"):
        fetcher.fetch_day(2024, 1)


def test_read_session(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """Test reading the cookie from the environment, and failing without one."""
    monkeypatch.setattr("aoc.tools.fetch.SESSION_FILE", tmp_path / "missing")
    monkeypatch.delenv("AOC_SESSION", raising=False)
    with pytest.raises(FetchError):
        read_session()
    monkeypatch.setenv("AOC_SESSION", " abc ")
    assert read_session() == "abc"
