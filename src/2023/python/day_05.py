"""AoC 2023 - Day 5."""

from pathlib import Path

import aoc  # AoC helpers

YEAR = 2023
DAY = 5


def parse_seeds_and_mappings(input_file: Path) -> tuple[list[int], list[list[tuple[int, ...]]]]:
    """Parse the seeds and mappings from the input file."""
    seeds_block, *mapping_blocks = aoc.Loader(input_file).blocks()

    seeds = aoc.ints(seeds_block)
    mappings = [
        [tuple(aoc.ints(line)) for line in block.splitlines()[1:]] for block in mapping_blocks
    ]

    return seeds, mappings


def part1(input_file: Path) -> int:
    """Solution 2023 / day 5 part 1."""
    seeds, mappings = parse_seeds_and_mappings(input_file)

    location_numbers = []
    for seed in seeds:
        for mapping in mappings:
            value_to_set = int(seed)
            for destination_start, source_start, length in mapping:
                if source_start <= seed < source_start + length:
                    delta = seed - source_start
                    value_to_set = destination_start + delta
                    break
            seed = value_to_set

        location_numbers.append(seed)

    return min(location_numbers)


def part2(input_file: Path) -> int:
    """
    Solution 2023 / day 5 part 2.

    The seed ranges are far too large to map seed by seed, so whole ranges are mapped. A
    range is cut into the part that overlaps a mapping (which is shifted) and the parts
    that do not (which try the next line of the mapping).
    """
    seeds, mappings = parse_seeds_and_mappings(input_file)
    ranges = aoc.number.ranges

    current_ranges = [
        range(start, start + length) for start, length in zip(seeds[0::2], seeds[1::2], strict=True)
    ]
    for mapping in mappings:
        mapped_ranges = []
        for destination_start, source_start, length in mapping:
            source_range = range(source_start, source_start + length)
            for current_range in current_ranges:
                overlap = ranges.intersect(current_range, source_range)
                if overlap:
                    mapped_ranges.append(ranges.shift(overlap, destination_start - source_start))

            current_ranges = [
                piece
                for current_range in current_ranges
                for piece in ranges.subtract(current_range, source_range)
            ]
        current_ranges += mapped_ranges

    return min(location_range.start for location_range in current_ranges)


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 35
ANSWER_EXAMPLE_PART_2 = 46
ANSWER_INPUT_PART_1 = 282277027
ANSWER_INPUT_PART_2 = 11554135

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
