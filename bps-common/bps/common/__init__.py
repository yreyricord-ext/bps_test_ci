# Copyright (C) 2025 ARESYS S.r.l.
# SPDX-FileCopyrightText: 2026 Aresys S.r.l.
#
# SPDX-License-Identifier: Apache-2.0
# SPDX-License-Identifier: MIT

"""
BPS common
----------
"""

__version__ = "4.4.2"

from bps.common.common import (
    STRIPMAP_SWATHS,
    AcquisitionMode,
    MissionPhaseID,
    Polarization,
    Swath,
    retrieve_aux_product_data_content,
    retrieve_aux_product_data_single_content,
)

__all__ = [
    "__version__",
    "Swath",
    "AcquisitionMode",
    "MissionPhaseID",
    "Polarization",
    "retrieve_aux_product_data_content",
    "retrieve_aux_product_data_single_content",
    "STRIPMAP_SWATHS",
]
