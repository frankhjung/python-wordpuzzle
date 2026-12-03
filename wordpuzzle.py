#!/usr/bin/env python3
"""Solve the 9-letter word puzzle."""

import argparse
import sys
import tomllib
from collections.abc import Sequence
from pathlib import Path

from library.domain import Puzzle, solve


def _get_version_from_pyproject() -> str:
    """Return project version from pyproject.toml."""
    pyproject_path = Path(__file__).parent / "pyproject.toml"
    try:
        with pyproject_path.open("rb") as f:
            data = tomllib.load(f)
        version = data.get("project", {}).get("version", "0.0.0")
        return str(version)
    except (FileNotFoundError, tomllib.TOMLDecodeError):
        return "0.0.0"


def main(argv: Sequence[str] | None = None) -> None:
    """Solve the word puzzle from command-line arguments."""
    version = _get_version_from_pyproject()

    parser = argparse.ArgumentParser(
        prog=Path(sys.argv[0]).name,
        usage="%(prog)s [options]",
        description="Solve 9 letter word puzzle.",
        epilog="© 2019-2026 Frank Jung mailto:frankhjung at linux.com",
    )
    parser.add_argument(
        "-d",
        "--dictionary",
        help="dictionary to use in word search (default: dictionary)",
        type=Path,
        default=Path("dictionary"),
    )
    parser.add_argument(
        "-s",
        "--size",
        help="minimum word size (default: 4). Valid sizes are from 1 to 9.",
        type=int,
        choices=range(1, 10),
        metavar="SIZE",
        default=4,
    )
    parser.add_argument(
        "-l",
        "--letters",
        help="9 lowercase letters to make words (first letter is mandatory)",
        type=str,
        required=True,
    )
    parser.add_argument(
        "--version", help="show version", action="version", version=version
    )

    args = parser.parse_args(argv)

    try:
        puzzle = Puzzle(letters=args.letters, min_size=args.size)
    except ValueError as e:
        parser.error(str(e))

    # Use rstrip() to strip trailing newlines from each dictionary entry.
    try:
        with args.dictionary.open(encoding="utf-8") as dict_file:
            dictionary = (line.rstrip() for line in dict_file)
            for word in solve(puzzle, dictionary):
                print(word)
    except OSError as e:
        parser.error(f"Cannot open dictionary: {e}")


if __name__ == "__main__":
    main()
