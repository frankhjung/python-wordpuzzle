"""CLI integration tests for the wordpuzzle entry point."""

from pathlib import Path

import pytest

from wordpuzzle import _get_version_from_pyproject, main


def test_cli_valid_run(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    dictionary = tmp_path / "words.txt"
    dictionary.write_text(
        "codrives\napple\ncat\ndiscover\nvaricosed\n",
        encoding="utf-8",
    )

    main(["-d", str(dictionary), "-s", "8", "-l", "cadevrsoi"])

    captured = capsys.readouterr()
    assert captured.out.splitlines() == ["codrives", "discover", "varicosed"]
    assert captured.err == ""


def test_cli_invalid_letters_exits(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    dictionary = tmp_path / "words.txt"
    dictionary.write_text("codrives\n", encoding="utf-8")

    with pytest.raises(SystemExit) as exc_info:
        main(["-d", str(dictionary), "-l", "abc"])

    assert exc_info.value.code != 0
    captured = capsys.readouterr()
    assert "exactly 9 lowercase alphabetic letters" in captured.err


def test_cli_missing_dictionary_exits(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    missing = tmp_path / "nonexistent.txt"

    with pytest.raises(SystemExit) as exc_info:
        main(["-d", str(missing), "-l", "cadevrsoi"])

    assert exc_info.value.code != 0
    captured = capsys.readouterr()
    assert "Cannot open dictionary" in captured.err


def test_cli_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])

    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == _get_version_from_pyproject()
