"""Unit tests for the pure domain model and solver."""

from dataclasses import FrozenInstanceError
from typing import Any, cast

import pytest

from library.domain import Puzzle, solve


def test_puzzle_valid() -> None:
    p = Puzzle(letters="cadevrsoi", min_size=4)
    assert p.mandatory == "c"
    assert p.all_letters == "cadevrsoi"
    assert p.min_size == 4


def test_puzzle_invalid_length() -> None:
    with pytest.raises(ValueError, match="exactly 9 lowercase alphabetic letters"):
        Puzzle(letters="abc", min_size=4)


def test_puzzle_rejects_trailing_newline() -> None:
    with pytest.raises(ValueError, match="exactly 9 lowercase alphabetic letters"):
        Puzzle(letters="cadevrsoi\n", min_size=4)


def test_puzzle_rejects_non_ascii_lowercase() -> None:
    with pytest.raises(ValueError, match="exactly 9 lowercase alphabetic letters"):
        Puzzle(letters="cadevrsoé", min_size=4)


@pytest.mark.parametrize("bad_size", [-1, 0, 10])
def test_puzzle_invalid_size(bad_size: int) -> None:
    with pytest.raises(ValueError, match="between 1 and 9"):
        Puzzle(letters="cadevrsoi", min_size=bad_size)


def test_puzzle_boundary_sizes() -> None:
    min_puzzle = Puzzle(letters="cadevrsoi", min_size=1)
    assert min_puzzle.matches("c")
    assert not min_puzzle.matches("")

    max_puzzle = Puzzle(letters="cadevrsoi", min_size=9)
    assert max_puzzle.matches("varicosed")
    assert not max_puzzle.matches("discover")


def test_puzzle_is_immutable() -> None:
    p = Puzzle(letters="cadevrsoi", min_size=4)
    with pytest.raises(FrozenInstanceError):
        cast(Any, p).min_size = 5

    mutable_view = cast(dict[str, int], p.letter_counts)
    with pytest.raises(TypeError):
        mutable_view["c"] = 99


def test_puzzle_duplicate_letter_counts() -> None:
    unique = Puzzle(letters="cadevrsoi", min_size=4)
    assert not unique.matches("cccc")

    repeated = Puzzle(letters="caddvrsoi", min_size=4)
    assert repeated.matches("cadd")
    assert not repeated.matches("caddd")


def test_puzzle_rejects_missing_mandatory_letter() -> None:
    p = Puzzle(letters="cadevrsoi", min_size=4)
    assert not p.matches("oversaid")


def test_solve_simple() -> None:
    p = Puzzle(letters="cadevrsoi", min_size=4)
    dictionary = ["codrives", "apple", "cat", "covaried"]
    results = list(solve(p, dictionary))
    assert "codrives" in results
    assert "covaried" in results
    assert "apple" not in results  # No 'c'
    assert "cat" not in results  # Too short


def test_solve_returns_lazy_iterator() -> None:
    p = Puzzle(letters="cadevrsoi", min_size=8)
    stream = (w for w in ["codrives", "apple", "varicosed"])
    result_iter = solve(p, stream)
    assert iter(result_iter) is result_iter
    assert next(result_iter) == "codrives"
    assert next(result_iter) == "varicosed"
    with pytest.raises(StopIteration):
        next(result_iter)
