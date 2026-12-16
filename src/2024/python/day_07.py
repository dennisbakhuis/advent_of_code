"""AoC 2024 - Day 7."""

import operator
from collections.abc import Callable, Sequence
from itertools import product
from pathlib import Path

import aoc  # AoC helpers

YEAR = 2024
DAY = 7


def calculate_product_of_operators(values: list[int], operators: Sequence[Callable]) -> list[int]:
    """
    Calculate all possible results by applying combinations of operators between a list of values.

    Parameters
    ----------
    values : list[int]
        A list of integer values to be operated upon.
    operators : Sequence[Callable]
        A list of callable operators (e.g., functions like `operator.add`,
        `operator.sub`) to apply between the values.

    Returns
    -------
    list[int]
        A list of results obtained by applying all combinations of the
        operators between the values. If an operation results in a
        division by zero, that combination is skipped.
    """
    operator_combinations = product(operators, repeat=len(values) - 1)
    answers = []
    for combination in operator_combinations:
        result = values[0]
        for i, op in enumerate(combination):
            try:
                result = op(result, values[i + 1])
            except ZeroDivisionError:
                result = None
                break
        if result is not None:
            answers.append(result)

    return answers


def part1(data_file: Path) -> int:
    """Find missing operators."""
    lines = aoc.Loader(data_file).lines()
    equations = {
        int(line.split(":")[0]): [int(x) for x in line.split(":")[1].split()] for line in lines
    }

    operators = (operator.add, operator.mul)

    sum_of_results_has_solution = 0
    for solution, values in equations.items():
        answers = calculate_product_of_operators(values, operators)

        if solution in answers:
            sum_of_results_has_solution += solution

    return sum_of_results_has_solution


def concatenate(a: int, b: int) -> int:
    """Concatenate two integers."""
    return int(str(a) + str(b))


def part2(data_file: Path) -> int:
    """Find missing operators including concatenate."""
    lines = aoc.Loader(data_file).lines()
    equations = {
        int(line.split(":")[0]): [int(x) for x in line.split(":")[1].split()] for line in lines
    }

    operators = (operator.add, operator.mul, concatenate)

    sum_of_results_has_solution = 0
    for solution, values in equations.items():
        answers = calculate_product_of_operators(values, operators)

        if solution in answers:
            sum_of_results_has_solution += solution

    return sum_of_results_has_solution


example_file: Path = aoc.DATA.example_files[(YEAR, DAY)]  # type: ignore
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 3749
ANSWER_EXAMPLE_PART_2 = 11387
ANSWER_INPUT_PART_1 = 12940396350192
ANSWER_INPUT_PART_2 = 106016735664498

if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
