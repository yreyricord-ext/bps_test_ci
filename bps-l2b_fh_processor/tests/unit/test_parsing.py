# SPDX-License-Identifier: MIT
# Project: BIOMASS Processing Suite (BPS)
# Copyright (c) 2025, ARESYS S.r.l.
# Developed under contract with the European Space Agency (ESA)

"""Unit tests for the parsing module.

Tests focus on the exception types and the public API surface.
Functional parsing tests (with real XML content) live in tests/integration/.
"""

import pytest

bps_common = pytest.importorskip(
    "bps.common",
    reason="bps-common not installed; skipping parsing tests.",
)


@pytest.mark.unit
def test_invalid_job_order_is_runtime_error() -> None:
    """InvalidJobOrder must be a RuntimeError subclass for backwards compatibility."""
    from bps.l2b_fh_processor.core.parsing import InvalidJobOrder

    assert issubclass(InvalidJobOrder, RuntimeError)


@pytest.mark.unit
def test_invalid_aux_pp2_is_runtime_error() -> None:
    """InvalidAuxPP2_2B_FH must be a RuntimeError subclass."""
    from bps.l2b_fh_processor.core.parsing import InvalidAuxPP2_2B_FH

    assert issubclass(InvalidAuxPP2_2B_FH, RuntimeError)


@pytest.mark.unit
def test_parse_l2b_job_order_raises_on_empty_string() -> None:
    """parse_l2b_job_order must raise InvalidJobOrder when given an empty string."""
    from bps.l2b_fh_processor.core.parsing import InvalidJobOrder, parse_l2b_job_order

    with pytest.raises(InvalidJobOrder):
        parse_l2b_job_order("")


@pytest.mark.unit
def test_parse_aux_pp2_2b_fh_raises_on_empty_string() -> None:
    """parse_aux_pp2_2b_fh must raise InvalidAuxPP2_2B_FH when given an empty string."""
    from bps.l2b_fh_processor.core.parsing import InvalidAuxPP2_2B_FH, parse_aux_pp2_2b_fh

    with pytest.raises(InvalidAuxPP2_2B_FH):
        parse_aux_pp2_2b_fh("")


@pytest.mark.unit
def test_parse_l2b_job_order_raises_on_invalid_xml() -> None:
    """parse_l2b_job_order must raise InvalidJobOrder when given invalid XML."""
    from bps.l2b_fh_processor.core.parsing import InvalidJobOrder, parse_l2b_job_order

    with pytest.raises(InvalidJobOrder):
        parse_l2b_job_order("<not-valid-xml")
