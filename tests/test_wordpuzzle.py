"""Property-based and unit tests for word puzzle validation and solving."""

from collections import Counter
from string import ascii_lowercase, printable

from hypothesis import assume, given
from hypothesis.strategies import integers, lists, permutations, text

from library.domain import Puzzle, solve
from library.filters import is_valid_letters, is_valid_word

ALPHABET = list(ascii_lowercase)
LETTERS = list("cadevrsoi")
MANDATORY = LETTERS[0]
SIZE = 4
BAD_LETTERS = list(set(ALPHABET).difference(set(LETTERS)))

PUZZLE_LETTERS = text(min_size=9, max_size=9, alphabet=ascii_lowercase)
WORD_SIZES = integers(min_value=1, max_value=9)


@given(text(min_size=1, max_size=SIZE - 1, alphabet=ascii_lowercase))
def test_too_few_letters(letters: str) -> None:
    assert not is_valid_letters(letters)


@given(PUZZLE_LETTERS)
def test_max_valid_letters(letters: str) -> None:
    assert is_valid_letters(letters)


@given(text(min_size=10, max_size=30, alphabet=ascii_lowercase))
def test_too_many_letters(letters: str) -> None:
    assert not is_valid_letters(letters)


@given(text(min_size=8, max_size=8, alphabet=printable))
def test_not_valid_letters_printables(letters: str) -> None:
    assert not is_valid_letters(MANDATORY.upper() + letters)


@given(text(min_size=8, max_size=8, alphabet=LETTERS))
def test_not_valid_letters_mixedcase(letters: str) -> None:
    assert not is_valid_letters(MANDATORY.upper() + letters)


@given(text(min_size=1, max_size=SIZE - 1, alphabet=LETTERS))
def test_not_valid_word_too_short(word: str) -> None:
    assert not is_valid_word(SIZE, LETTERS, word)


@given(text(min_size=10, alphabet=LETTERS))
def test_not_valid_word_too_long(word: str) -> None:
    assert not is_valid_word(SIZE, LETTERS, word)


@given(permutations(LETTERS).map("".join))
def test_max_valid_word(word: str) -> None:
    assert is_valid_word(SIZE, LETTERS, word)


@given(text(min_size=SIZE, alphabet=BAD_LETTERS))
def test_not_valid_words(word: str) -> None:
    assert not is_valid_word(SIZE, LETTERS, word)


def test_is_valid_word_invalid_letters() -> None:
    assert not is_valid_word(SIZE, ["a", "b", "c"], "word")


@given(
    letters=PUZZLE_LETTERS,
    min_size=WORD_SIZES,
    words=lists(text(min_size=0, max_size=12, alphabet=ascii_lowercase)),
)
def test_solve_invariants(letters: str, min_size: int, words: list[str]) -> None:
    """Every word yielded by solve must satisfy all puzzle constraints."""
    puzzle = Puzzle(letters=letters, min_size=min_size)
    puzzle_counts = Counter(puzzle.letters)
    results = list(solve(puzzle, words))

    for word in results:
        assert puzzle.min_size <= len(word) <= 9
        assert puzzle.mandatory in word
        assert Counter(word) <= puzzle_counts


@given(
    letters=PUZZLE_LETTERS,
    min_size=WORD_SIZES,
    indices=lists(integers(min_value=1, max_value=8), min_size=1, max_size=9),
)
def test_rejects_words_missing_mandatory(
    letters: str, min_size: int, indices: list[int]
) -> None:
    """Words lacking the mandatory first letter must be rejected."""
    puzzle = Puzzle(letters=letters, min_size=min_size)
    non_mandatory = [letters[i] for i in indices if letters[i] != puzzle.mandatory]
    assume(non_mandatory)
    word = "".join(non_mandatory)
    assert not puzzle.matches(word)


@given(
    letters=PUZZLE_LETTERS,
    min_size=WORD_SIZES,
    idx=integers(min_value=0, max_value=8),
)
def test_rejects_excess_letter_frequency(letters: str, min_size: int, idx: int) -> None:
    """Words exceeding any letter's multiplicity in the puzzle must fail."""
    puzzle = Puzzle(letters=letters, min_size=min_size)
    target_char = letters[idx]
    excess_count = letters.count(target_char) + 1
    assume(excess_count <= 9)
    word = target_char * excess_count
    if puzzle.mandatory not in word and len(word) < 9:
        word = puzzle.mandatory + word
    assert not puzzle.matches(word)
