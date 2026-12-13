"""Path: tests/test_crisp_ci/test_cli.py

Tests for the crisp_ci.cli entrypoint and argument parser.
"""

from __future__ import annotations

import runpy
import sys

import pytest

from crisp_ci import __version__ as PACKAGE_VERSION
from crisp_ci import cli

__version__ = "0.1.0+build.3"


# ==========================================================================
# GROUP 1: Smoke & Primary Entrypoints
# Note: End-to-end verification of the installed crisp CLI entrypoint.
# ==========================================================================


@pytest.mark.smoke
def test_cli_main_prints_help_when_no_subcommand_given(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Verify invoking main([]) prints usage help and returns exit code 0."""
    exit_code = cli.main([])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "usage: crisp" in captured.out


# ==========================================================================
# GROUP 2: Core Logic & Happy Paths
# Note: Flag handling and module execution paths for crisp_ci.cli.
# ==========================================================================


@pytest.mark.unit
def test_cli_version_flag_outputs_package_version(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Verify passing --version prints the package version and exits cleanly."""
    with pytest.raises(SystemExit) as exc_info:
        cli.main(["--version"])
    captured = capsys.readouterr()
    assert exc_info.value.code == 0
    assert PACKAGE_VERSION in captured.out


@pytest.mark.unit
def test_cli_dunder_main_exits_with_zero(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Verify executing crisp_ci.cli as __main__ exits cleanly with code 0."""
    monkeypatch.setattr(sys, "argv", ["crisp"])
    monkeypatch.delitem(sys.modules, "crisp_ci.cli", raising=False)
    with pytest.raises(SystemExit) as exc_info:
        runpy.run_module("crisp_ci.cli", run_name="__main__")
    captured = capsys.readouterr()
    assert exc_info.value.code == 0
    assert "usage: crisp" in captured.out
