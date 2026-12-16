"""Function to split text into blocks separated by blank lines."""

import re

_BLANK_LINES = re.compile(r"\n(?:[ \t]*\n)+")


def blocks(text: str) -> list[str]:
    """
    Split text into the blocks that are separated by one or more blank lines.

    Many inputs have two parts, like a map and a list of moves, or rules and updates. Each
    block is kept as a single string, so it can go straight into ints() or Grid.from_text().

    Parameters
    ----------
    text : str
        The full text.

    Returns
    -------
    list[str]
        The blocks, without the blank lines between them.
    """
    return [block for block in _BLANK_LINES.split(text.strip("\n")) if block.strip()]
