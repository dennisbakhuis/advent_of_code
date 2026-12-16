"""Function to get all integers from a piece of text."""

import re

_SIGNED = re.compile(r"(?<!\d)-?\d+")
_UNSIGNED = re.compile(r"\d+")


def ints(text: str, signed: bool = True) -> list[int]:
    """
    Return every integer in the text, ignoring everything around them.

    Most puzzle lines are just numbers with some decoration ("p=-3,4 v=2,-1",
    "Button A: X+94, Y+34"), so grabbing all integers is usually all the parsing needed.

    A "-" is only a minus sign when it does not directly follow a digit. That way ranges
    like "3-5" give [3, 5] instead of [3, -5], while "x=-3" still gives [-3].

    Parameters
    ----------
    text : str
        Any text.
    signed : bool, optional
        Read a leading "-" as a minus sign, by default True. With False every "-" is
        ignored.

    Returns
    -------
    list[int]
        The integers in order of appearance.
    """
    pattern = _SIGNED if signed else _UNSIGNED
    return [int(number) for number in pattern.findall(text)]
