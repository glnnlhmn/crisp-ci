"""Path: tests/test_crisp_ci/test_smoke.py

Smoke tests verifying crisp_ci package bootstrap and version metadata.
"""

from __future__ import annotations

import pytest

import crisp_ci

__version__ = "0.1.0+build.1"


# ==========================================================================
# GROUP 1: Smoke & Primary Entrypoints
# Note: High-level package import and metadata sanity checks.
# ==========================================================================


@pytest.mark.smoke
def test_import_crisp_ci_exposes_version() -> None:
    """Verify crisp_ci imports cleanly and exposes a non-empty __version__ string."""
    assert isinstance(crisp_ci.__version__, str)
    assert crisp_ci.__version__.startswith("0.1.0")
