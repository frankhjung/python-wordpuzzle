# Glossary

Key domain and architectural terms used throughout the Word Puzzle
Python Solver (see [README.md](./README.md)).

## Dictionary

A UTF-8 newline-delimited collection of candidate lowercase words (by
default, a filtered subset of `wbritish-huge` containing words of 1 to
9 lowercase ASCII letters) streamed to the [solver](#solver).

## Letter Counts

An immutable frequency map (`Mapping[str, int]` via `MappingProxyType`)
recording how many times each letter appears in a [puzzle](#puzzle). A
[valid word](#valid-word) cannot use any letter more times than it
appears in this map.

## Mandatory Letter

The first letter of the nine-letter [puzzle](#puzzle) input
(`Puzzle.mandatory`). Every [valid word](#valid-word) must include this
letter at least once.

## Minimum Word Size

The shortest acceptable word length (`Puzzle.min_size`), an integer from
1 to 9 inclusive (defaulting to 4 in the CLI).

## Pure Core, Effectful Shell

Architectural pattern separating pure, immutable domain logic
(`library/domain.py`) from side-effecting CLI argument parsing, file
I/O, and standard output (`wordpuzzle.py`).

## Puzzle

An immutable nine-letter word puzzle configuration
(`library.domain.Puzzle`) defined by exactly nine lowercase ASCII
letters (`a`–`z`, duplicates allowed) and a
[minimum word size](#minimum-word-size).

## Solver

A pure, lazy function (`library.domain.solve`) that streams candidate
words from a [dictionary](#dictionary) and yields each
[valid word](#valid-word) matching a [puzzle](#puzzle).

## Valid Word

A candidate word satisfying all constraints of a [puzzle](#puzzle):
length between the [minimum word size](#minimum-word-size) and 9
inclusive, contains the [mandatory letter](#mandatory-letter), and each
character occurs no more times than in the puzzle's
[letter counts](#letter-counts).
