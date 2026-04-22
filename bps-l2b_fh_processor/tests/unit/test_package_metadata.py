# SPDX-License-Identifier: MIT
# Project: BIOMASS Processing Suite (BPS)
# Copyright (c) 2025, ARESYS S.r.l.
# Developed under contract with the European Space Agency (ESA)

"""Unit tests for package metadata and importability (REQ-PY-01, REQ-PY-02, REQ-OSS-05).

These tests require only the standard library and are always runnable,
including in a public / no-private-deps environment.
"""

import importlib.metadata
import re
from pathlib import Path

import pytest


@pytest.mark.unit
@pytest.mark.public
def test_package_is_importable() -> None:
    """The package must be importable as bps.l2b_fh_processor (REQ-PY-02)."""
    import bps.l2b_fh_processor  # noqa: F401


@pytest.mark.unit
@pytest.mark.public
def test_version_attribute_exists() -> None:
    """__version__ must be defined and follow semver-ish pattern."""
    from bps.l2b_fh_processor import __version__

    assert isinstance(__version__, str)
    assert re.match(r"^\d+\.\d+\.\d+", __version__), f"__version__ '{__version__}' does not look like a version"


@pytest.mark.unit
@pytest.mark.public
def test_processor_name_attribute_exists() -> None:
    """BPS_L2B_FH_PROCESSOR_NAME must be defined."""
    from bps.l2b_fh_processor import BPS_L2B_FH_PROCESSOR_NAME

    assert isinstance(BPS_L2B_FH_PROCESSOR_NAME, str)
    assert len(BPS_L2B_FH_PROCESSOR_NAME) > 0


@pytest.mark.unit
@pytest.mark.public
def test_changelog_exists() -> None:
    """CHANGELOG.md must exist in the package root (REQ-PKG-02)."""
    package_root = Path(__file__).resolve().parents[2]
    changelog = package_root / "CHANGELOG.md"
    assert changelog.exists(), f"CHANGELOG.md not found at {changelog}"
    content = changelog.read_text(encoding="utf-8")
    assert "Unreleased" in content or re.search(r"\[\d+\.\d+\.\d+\]", content), (
        "CHANGELOG.md does not contain a version section"
    )


@pytest.mark.unit
@pytest.mark.public
def test_license_file_exists() -> None:
    """LICENSE.txt must exist (REQ-LIC-01)."""
    package_root = Path(__file__).resolve().parents[2]
    license_file = package_root / "LICENSE.txt"
    assert license_file.exists(), f"LICENSE.txt not found at {license_file}"
    assert "MIT" in license_file.read_text(encoding="utf-8")


@pytest.mark.unit
@pytest.mark.public
def test_spdx_header_in_init() -> None:
    """__init__.py must carry an SPDX-License-Identifier header (REQ-LIC-10)."""
    package_root = Path(__file__).resolve().parents[2]
    init_file = package_root / "src" / "bps" / "l2b_fh_processor" / "__init__.py"
    if not init_file.exists():
        # Try legacy layout (before src migration)
        init_file = package_root / "bps" / "l2b_fh_processor" / "__init__.py"
    assert init_file.exists(), f"__init__.py not found at {init_file}"
    content = init_file.read_text(encoding="utf-8")
    assert "SPDX-License-Identifier" in content, "__init__.py missing SPDX header"
