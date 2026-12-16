"""AoC 2023 - Day 7."""

import re
from collections import Counter
from pathlib import Path

import aoc  # AoC helpers

YEAR = 2023
DAY = 7


def get_hands(input_file: Path) -> dict[str, int]:
    """Get hands from input file."""
    lines = aoc.Loader(input_file).lines()

    hands = {hand: int(bid) for line in lines for hand, bid in re.findall(r"(\w{5}) (\d+)", line)}

    return hands


def hand_sorter(
    hand: str,
    card_order: str,
    jokers: bool = False,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Sort key for hands."""
    if jokers and "J" in hand:
        highest = max(
            (card for card in hand if card != "J"),
            key=lambda c: card_order.index(c),
            default="2",
        )

        if hand.count("J") < 5:
            replacement = Counter(hand.replace("J", "")).most_common(1)[0][0]
        else:
            replacement = highest
        hand = hand.replace("J", replacement)

    counts = tuple(sorted(Counter(hand).values(), reverse=True))
    indices = tuple(card_order.index(c) for c in hand)
    return (counts, indices)


def part1(input_file: Path) -> int:
    """Solution 2023 / day 7 part 1."""
    hands = get_hands(input_file)

    card_order = "23456789TJQKA"
    sorted_hands = sorted(hands.keys(), key=lambda hand: hand_sorter(hand, card_order))

    total_winnings = sum(hands[h] * (i + 1) for i, h in enumerate(sorted_hands))

    return total_winnings


def original_sort_key(hand):
    """Sort key for a hand with jokers transformed into the best card."""
    joker_transform = True
    card_order = "J23456789TQKA"

    if joker_transform and "J" in hand:
        highest_card = max(
            (card for card in hand if card != "J"), key=lambda c: card_order.index(c), default="2"
        )
        hand = hand.replace(
            "J",
            Counter(hand.replace("J", "")).most_common(1)[0][0]
            if hand.count("J") < 5
            else highest_card,
        )
    return (
        tuple(sorted(Counter(hand).values(), reverse=True)),
        tuple(card_order.index(c) for c in hand),
    )


def part2(input_file: Path) -> int:
    """Solution 2023 / day 7 part 2."""
    hands = get_hands(input_file)

    card_order = "J23456789TQKA"
    sorted_hands = sorted(hands.keys(), key=lambda hand: hand_sorter(hand, card_order, True))

    total_winnings = sum(hands[h] * (i + 1) for i, h in enumerate(sorted_hands))

    return total_winnings


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 6440
ANSWER_EXAMPLE_PART_2 = 5905
ANSWER_INPUT_PART_1 = 248569531
ANSWER_INPUT_PART_2 = 250382098

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
