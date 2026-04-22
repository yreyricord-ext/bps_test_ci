# SPDX-License-Identifier: MIT
# Project: BIOMASS Processing Suite (BPS)
# Copyright (c) 2025, ARESYS S.r.l.
# Developed under contract with the European Space Agency (ESA)

"""Root conftest — shared fixtures and markers for all test tiers."""

import pytest


def pytest_configure(config: pytest.Config) -> None:
    """Register custom markers to avoid PytestUnknownMarkWarning."""
    config.addinivalue_line("markers", "unit: fast unit tests with no external dependencies")
    config.addinivalue_line("markers", "integration: tests requiring installed package deps")
    config.addinivalue_line("markers", "smoke: quick end-to-end sanity check")
    config.addinivalue_line("markers", "regression: scientific regression tests (slow, need TDS)")
    config.addinivalue_line("markers", "e2e: full end-to-end chain tests")
    config.addinivalue_line("markers", "public: runnable without private packages (REQ-OSS-05)")
