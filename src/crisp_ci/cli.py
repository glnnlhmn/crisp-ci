"""Path: src/crisp_ci/cli.py

Command-line entrypoint for the crisp-ci governance CLI.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from crisp_ci import __version__ as PACKAGE_VERSION

__all__ = ["build_parser", "main"]
__version__ = "0.1.0+build.2"


def build_parser() -> argparse.ArgumentParser:
    """Build the top-level argument parser for the crisp CLI."""
    parser = argparse.ArgumentParser(
        prog="crisp",
        description=(
            "Config-driven CLI for Git hooks, GitHub Actions CI workflows, and repo governance."
        ),
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {PACKAGE_VERSION}",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse CLI arguments and dispatch the requested command."""
    parser = build_parser()
    parser.parse_args(list(argv) if argv is not None else None)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
