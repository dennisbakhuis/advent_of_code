"""AoC 2023 - Day 1."""

from pathlib import Path

import aoc  # AoC helpers

YEAR = 2023
DAY = 1


DIGIT_VALUES = {
    "zero": "0",
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
}


def get_first_digit(
    line: str,
    backwards: bool = False,
    use_words: bool = False,
) -> str:
    """Get the first digit."""
    line_to_use = line[::-1] if backwards else line

    buffer = "....."
    for character in line_to_use:
        buffer += character

        if character.isdigit():
            return character

        if use_words and not backwards:
            if any(word in buffer for word in DIGIT_VALUES):
                for name, digit in DIGIT_VALUES.items():
                    if name in buffer:
                        return digit
        elif use_words and any(word[::-1] in buffer for word in DIGIT_VALUES):
            for name, digit in DIGIT_VALUES.items():
                if name[::-1] in buffer:
                    return digit

    raise ValueError(f"No digit found in {line!r}.")


def part1(input_file: Path, use_words: bool = False) -> int:
    """Solution day 1 part 1."""
    lines = aoc.Loader(input_file).lines()

    digits = [
        int(
            get_first_digit(line, use_words=use_words)
            + get_first_digit(line, backwards=True, use_words=use_words)
        )
        for line in lines
    ]

    return sum(digits)


def part2(input_file: Path) -> int:
    """Solution day 1 part 2."""
    return part1(input_file, use_words=True)


example_file_1: Path = aoc.DATA.example_files[(YEAR, DAY)][1]
example_file_2: Path = aoc.DATA.example_files[(YEAR, DAY)][2]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 142
ANSWER_EXAMPLE_PART_2 = 281
ANSWER_INPUT_PART_1 = 54634
ANSWER_INPUT_PART_2 = 53855

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
