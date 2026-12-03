"""Pure domain model and solver for the 9-letter word puzzle."""

import re
from collections import Counter
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Final

PUZZLE_LENGTH: Final[int] = 9
MIN_WORD_SIZE: Final[int] = 1
_LETTERS_PATTERN: Final[re.Pattern[str]] = re.compile(r"[a-z]{9}")


@dataclass(frozen=True, slots=True)
class Puzzle:
    """Immutable 9-letter word puzzle configuration and matcher.

    The first character of ``letters`` is mandatory in every valid word.
    """

    letters: str
    min_size: int
    mandatory: str = field(init=False)
    letter_counts: Mapping[str, int] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        if not _LETTERS_PATTERN.fullmatch(self.letters):
            raise ValueError("Puzzle must have exactly 9 lowercase alphabetic letters")
        if not (MIN_WORD_SIZE <= self.min_size <= PUZZLE_LENGTH):
            raise ValueError("min_size must be between 1 and 9")

        # Use object.__setattr__ because the dataclass is frozen.
        object.__setattr__(self, "mandatory", self.letters[0])
        object.__setattr__(
            self, "letter_counts", MappingProxyType(Counter(self.letters))
        )

    @property
    def all_letters(self) -> str:
        """Return the nine puzzle letters."""
        return self.letters

    def matches(self, word: str) -> bool:
        """Check if a word satisfies the puzzle constraints."""
        if not (self.min_size <= len(word) <= PUZZLE_LENGTH):
            return False
        if self.mandatory not in word:
            return False

        word_counts = Counter(word)
        return all(
            count <= self.letter_counts.get(char, 0)
            for char, count in word_counts.items()
        )


def solve(puzzle: Puzzle, dictionary: Iterable[str]) -> Iterator[str]:
    """Identify valid words from a dictionary that satisfy the puzzle."""
    return filter(puzzle.matches, dictionary)
