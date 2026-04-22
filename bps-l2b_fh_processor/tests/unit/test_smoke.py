# SPDX-License-Identifier: MIT
# Project: BIOMASS Processing Suite (BPS)
# Copyright (c) 2025, ARESYS S.r.l.
# Developed under contract with the European Space Agency (ESA)

"""Smoke tests — minimal sanity checks that run in any environment (REQ-TST-05, REQ-OSS-05).

These tests import only the package itself (no arepytools, bps-common, etc.)
and verify that the basic module structure is intact.  They are marked
``smoke`` and ``public`` so they always run in the public CI path.
"""

import pytest


@pytest.mark.smoke
@pytest.mark.public
def test_top_level_import() -> None:
    """Top-level package import must not raise any exception."""
    import bps.l2b_fh_processor  # noqa: F401


@pytest.mark.smoke
@pytest.mark.public
def test_version_is_string() -> None:
    """__version__ must be a non-empty string."""
    from bps.l2b_fh_processor import __version__

    assert isinstance(__version__, str) and __version__


@pytest.mark.smoke
@pytest.mark.public
def test_main_module_importable() -> None:
    """__main__ module must be importable (entry-point wiring check)."""
    import importlib

    mod = importlib.import_module("bps.l2b_fh_processor.__main__")
    assert hasattr(mod, "main"), "__main__.main function not found"


@pytest.mark.smoke
@pytest.mark.public
def test_cli_module_importable() -> None:
    """cli.run module must be importable."""
    import importlib

    # bps.common might not be installed in public mode — use importorskip at module level
    bps_common = pytest.importorskip(
        "bps.common",
        reason="bps-common not installed; CLI import test skipped.",
    )
    mod = importlib.import_module("bps.l2b_fh_processor.cli.run")
    assert hasattr(mod, "cli"), "cli.run.cli callable not found"
