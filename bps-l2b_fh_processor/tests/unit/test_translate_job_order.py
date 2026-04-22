# SPDX-License-Identifier: MIT
# Project: BIOMASS Processing Suite (BPS)
# Copyright (c) 2025, ARESYS S.r.l.
# Developed under contract with the European Space Agency (ESA)

"""Unit tests for translate_job_order constants and helper functions.

These tests exercise the pure-Python logic that does not require arepytools,
bps-common, or bps-transcoder to be installed.  They use pytest.importorskip
to gracefully skip when private dependencies are absent.
"""

import pytest

bps_common = pytest.importorskip(
    "bps.common",
    reason="bps-common not installed; skipping tests that require it.",
)


@pytest.mark.unit
def test_expected_schema_name() -> None:
    """EXPECTED_SCHEMA_NAME constant must match the ICD value."""
    from bps.l2b_fh_processor.core.translate_job_order import EXPECTED_SCHEMA_NAME

    assert EXPECTED_SCHEMA_NAME == "BIOMASS CPF-Processor ICD"


@pytest.mark.unit
def test_expected_processor_names() -> None:
    """EXPECTED_PROCESSOR_NAMES_LIST must include the canonical processor name."""
    from bps.l2b_fh_processor.core.translate_job_order import (
        EXPECTED_PROCESSOR_NAME,
        EXPECTED_PROCESSOR_NAMES_LIST,
    )

    assert EXPECTED_PROCESSOR_NAME in EXPECTED_PROCESSOR_NAMES_LIST
    assert len(EXPECTED_PROCESSOR_NAMES_LIST) == 3


@pytest.mark.unit
def test_l2a_l2b_product_type_constants() -> None:
    """Product type string constants must follow the BIOMASS naming convention."""
    from bps.l2b_fh_processor.core.translate_job_order import (
        L2A_PRODUCT_FH,
        L2A_PRODUCT_TFH,
        L2B_OUTPUT_PRODUCT_FH,
        L2B_OUTPUT_PRODUCT_TFH,
    )

    assert L2A_PRODUCT_FH.endswith("L2A")
    assert L2A_PRODUCT_TFH.endswith("L2A")
    assert L2B_OUTPUT_PRODUCT_FH.endswith("L2B")
    assert L2B_OUTPUT_PRODUCT_TFH.endswith("L2B")


@pytest.mark.unit
def test_invalid_job_order_is_value_error() -> None:
    """InvalidJobOrder must inherit from ValueError for consistent error handling."""
    from bps.l2b_fh_processor.core.translate_job_order import InvalidJobOrder

    assert issubclass(InvalidJobOrder, ValueError)


@pytest.mark.unit
def test_invalid_l2b_fh_job_order_is_value_error() -> None:
    """InvalidL2bFHJobOrder must inherit from ValueError."""
    from bps.l2b_fh_processor.core.translate_job_order import InvalidL2bFHJobOrder

    assert issubclass(InvalidL2bFHJobOrder, ValueError)


@pytest.mark.unit
def test_fh_input_id_list_completeness() -> None:
    """L2B_FH_INPUT_ID_LIST must contain all expected product types."""
    from bps.l2b_fh_processor.core.translate_job_order import (
        AUX_PP_INPUT,
        L2A_PRODUCT_FH,
        L2A_PRODUCT_TFH,
        L2B_FH_INPUT_ID_LIST,
        L2B_PRODUCT_FD,
    )

    assert L2A_PRODUCT_FH in L2B_FH_INPUT_ID_LIST
    assert L2A_PRODUCT_TFH in L2B_FH_INPUT_ID_LIST
    assert AUX_PP_INPUT in L2B_FH_INPUT_ID_LIST
    assert L2B_PRODUCT_FD in L2B_FH_INPUT_ID_LIST
