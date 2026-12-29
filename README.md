# Word Puzzle Python Solver

This is a Python implementation of the 9-letter word puzzle:

- [Nine Letter Word][nine-letter-word]
- [Your Word Life][your-word-life]

![Example nine-letter word puzzle grid](./nineletterword.png)

Here we use a subset of the British dictionary from the
[wbritish][wbritish] package ([wbritish-huge][wbritish-huge-site]).

## Quick Start

To show program options, run the script or the installed `wordpuzzle`
entry point with `-h`:

```bash
uv run python wordpuzzle.py -h
uv run wordpuzzle -h
```

Find all dictionary words of length 8 or more using the letters
`cadevrsoi` (where the first letter `c` is mandatory):

```bash
uv run python wordpuzzle.py -s 8 -l cadevrsoi
```

Expected output:

```text
codrives
covaried
covaries
discover
divorces
idocrase
varicose
varicosed
```

## Tools Used

The tools required to build and test this project are managed via
[uv][uv-docs] and defined in [pyproject.toml](./pyproject.toml):

- [bandit][bandit-docs] — Static analysis security testing (SAST) tool
- [hypothesis][hypothesis-docs] —
  [QuickCheck][quickcheck-wiki]-style property-based testing library
- [pdoc][pdoc-docs] — API documentation generator
- [pytest][pytest-docs] — Unit testing framework with
  [test coverage][pytest-cov-docs]
- [ruff][ruff-repo] — Code formatter and linter
- [ty][ty-docs] — Static type checker
- [uv][uv-docs] — Python environment and dependency manager

## Dictionary

This project requires a dictionary of valid words. By default, the
project uses a subset of the British dictionary from
[wbritish-huge][wbritish-huge-site]. Since this is a large file, and
we need at most 9-letter words, we can create a smaller dictionary
using:

```bash
grep -E '^[[:lower:]]{1,9}$' /usr/share/dict/british-english-huge \
  > dictionary
```

## Environment Setup

This project requires Python 3.11+ and [uv][uv-docs]. To initialise the
development environment:

```bash
uv sync
```

This creates a virtual environment and installs all dependencies from
[pyproject.toml](./pyproject.toml).

List installed packages and their versions (or run `make packages`):

```bash
uv pip list
```

## Make Targets

Use `make help` to display coloured targets and CLI usage:

| Target     | Description                                                 |
| ---------- | ----------------------------------------------------------- |
| `default`  | Run `check` and `test` (runs when invoking `make`)          |
| `all`      | Run `default` and `run`                                     |
| `help`     | Show coloured Make targets and CLI help                     |
| `check`    | Run `tags`, `style`, `lint`, and `ty`                       |
| `tags`     | Generate `tags` for Vim if `ctags` is installed             |
| `style`    | Format code with `ruff`                                     |
| `lint`     | Lint and auto-fix code with `ruff`                          |
| `ty`       | Check static typing with `ty`                               |
| `security` | Run `bandit` security scan on `library` and `wordpuzzle.py` |
| `test`     | Run `pytest` with coverage check (`>= 90%`)                 |
| `doc`      | Generate test reports and `pdoc` HTML docs in `public/`     |
| `run`      | Run solver against test letters (`-s 7 -l cadevrsoi`)       |
| `packages` | List installed package versions                             |
| `version`  | Show application version                                    |
| `update`   | Check outdated packages and upgrade via `uv`                |
| `clean`    | Remove generated caches, coverage, and build artefacts      |

## Development Workflow

### Format

To format code using [ruff][ruff-repo] (or `make style`):

```bash
uv run ruff format
```

### Lint

Lint source files using [ruff][ruff-repo] (or `make lint`):

```bash
uv run ruff check
```

### Type Check

Check static types using [ty][ty-docs] (or `make ty`):

```bash
uv run ty check
```

### Security

Run a security scan using [bandit][bandit-docs] (or `make security`):

```bash
uv run bandit --recursive library wordpuzzle.py
```

### Test

Test using [pytest][pytest-docs] (or `make test`). Note that
[pyproject.toml](./pyproject.toml) already configures
`testpaths = ["tests"]` and coverage reporting for `library`:

```bash
uv run pytest -v
```

### Run

Run the application directly (or use `make run`):

```bash
uv run python wordpuzzle.py -s 7 -l cadevrsoi
```

### Documentation

Preview live HTML API documentation using [pdoc][pdoc-docs]:

```bash
uv run pdoc library
```

Generate static test reports, coverage reports, and HTML API
documentation into `public/` using `make doc`, or write API docs
directly with:

```bash
uv run pdoc library -o public
```

View inline module documentation using [pydoc][pydoc-docs]:

```bash
uv run python -m pydoc wordpuzzle
uv run python -m pydoc library
uv run python -m pydoc library.domain
uv run python -m pydoc library.filters
```

### Upgrading Outdated Packages

List outdated packages using:

```bash
uv pip list --outdated
```

To upgrade all packages to their latest versions (or run `make update`):

```bash
uv sync --upgrade
```

Alternatively, edit [pyproject.toml](./pyproject.toml) and run
`uv sync`.

## Architecture

This project follows a **pure core, effectful shell** architecture:

- [`library/__init__.py`](./library/__init__.py) — Public package exports
  for the pure domain model and validation helpers.
- [`library/domain.py`](./library/domain.py) — Pure core containing the
  immutable `Puzzle` domain model and lazy `solve` function.
- [`library/filters.py`](./library/filters.py) — Backward-compatible
  validation helpers (`is_valid_letters` and `is_valid_word`) wrapping
  the domain model.
- [`wordpuzzle.py`](./wordpuzzle.py) — Effectful shell handling CLI
  arguments, dictionary file streaming via `pathlib.Path`, and output.
- [`tests/`](./tests/) — Unit, Hypothesis property-based, and CLI
  integration tests.
- [`Makefile`](./Makefile) — Task runner for formatting, linting, type
  checking, security scanning, testing, documentation, and cleanup.

## Run with Docker

To run using the Docker image, ensure a dictionary is present (a
default dictionary is already included in the workspace). If you need
to download a custom dictionary, you can run:

```bash
curl -L \
  https://raw.githubusercontent.com/dwyl/english-words/master/words.txt \
  -o dictionary
```

Then run the application using GNU Make:

```bash
docker run --rm -t -v "$PWD":/opt/workspace -u "$(id -u):$(id -g)" \
  frankhjung/python:latest make run
```

This invokes the `run` target, which executes the application using the
default dictionary.

## References

- [Glossary][glossary-md]
- [Hypothesis][hypothesis-works]
- [Pytest][pytest-docs]
- [Python 3 Tutorial][python-3-tutorial]
- [Python Code Style][python-code-style]
- [uv][uv-docs]

## Other Implementations

- [Clojure][clojure-puzzle]
- [Go][go-puzzle]
- [Haskell][haskell-puzzle]
- [Java][java-puzzle]
- [Kotlin][kotlin-puzzle]
- [Python][python-puzzle]

## Licence

[GNU GPLv3 licence](./LICENSE)

[bandit-docs]: https://bandit.readthedocs.io/
[clojure-puzzle]: https://gitlab.com/frankhjung1/clojure-wordpuzzle
[glossary-md]: ./GLOSSARY.md
[go-puzzle]: https://gitlab.com/frankhjung1/go-wordpuzzle
[haskell-puzzle]: https://gitlab.com/frankhjung1/haskell-wordpuzzle
[hypothesis-docs]: https://hypothesis.readthedocs.io/
[hypothesis-works]: https://hypothesis.works/
[java-puzzle]: https://gitlab.com/frankhjung1/java-wordpuzzle
[kotlin-puzzle]: https://gitlab.com/frankhjung1/kotlin-wordpuzzle
[nine-letter-word]: http://nineletterword.tompaton.com/adevcrsoi/
[pdoc-docs]: https://pdoc.dev/
[pydoc-docs]: https://docs.python.org/3/library/pydoc.html
[pytest-cov-docs]: https://pytest-cov.readthedocs.io/en/latest/
[pytest-docs]: https://docs.pytest.org/
[python-3-tutorial]: https://docs.python.org/3/tutorial/
[python-code-style]:
  https://github.com/google/styleguide/blob/gh-pages/pyguide.md
[python-puzzle]: https://gitlab.com/frankhjung1/python-wordpuzzle
[quickcheck-wiki]: https://en.wikipedia.org/wiki/QuickCheck
[ruff-repo]: https://github.com/astral-sh/ruff
[ty-docs]: https://docs.astral.sh/ty/
[uv-docs]: https://docs.astral.sh/uv/
[wbritish]: https://packages.debian.org/sid/text/wbritish
[wbritish-huge-site]: http://wordlist.sourceforge.net/
[your-word-life]: http://www.yourwiselife.com.au/games/9-letter-word/
