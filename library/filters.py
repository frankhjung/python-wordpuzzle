"""Backward-compatible validation helpers for the 9-letter word puzzle."""

from collections.abc import Sequence

from library.domain import Puzzle


def is_valid_letters(letters: str) -> bool:
    """Check whether letters consists of 9 lowercase ASCII characters.

    Parameters
    ----------
    letters : str
        Letters that words can be made from.

    Returns
    -------
    bool
        True if letters are valid, False otherwise.
    """
    try:
        Puzzle(letters=letters, min_size=4)
        return True
    except ValueError:
        return False


def is_valid_word(size: int, letters: Sequence[str], word: str) -> bool:
    """Check whether a word satisfies the puzzle size and letter rules.

    The mandatory character is the first letter in ``letters``.

    Parameters
    ----------
    size : int
        Minimum word size.
    letters : Sequence[str]
        Letters that words can be made from.
    word : str
        Dictionary word to check.

    Returns
    -------
    bool
        True if the word is valid, False otherwise.
    """
    try:
        puzzle = Puzzle(letters="".join(letters), min_size=size)
        return puzzle.matches(word)
    except ValueError:
        return False
