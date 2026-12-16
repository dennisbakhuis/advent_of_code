"""Function to get all single digits from a piece of text."""


def digits(text: str) -> list[int]:
    """
    Return every digit in the text as a separate integer.

    For inputs like "2333133121414131402" where every character is a number on its own.

    Parameters
    ----------
    text : str
        Any text.

    Returns
    -------
    list[int]
        The digits in order of appearance.
    """
    return [int(character) for character in text if character.isdigit()]
