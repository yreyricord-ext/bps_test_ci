# Copyright (C) 2025 ARESYS S.r.l.
# SPDX-FileCopyrightText: 2026 Aresys S.r.l.
#
# SPDX-License-Identifier: Apache-2.0
# SPDX-License-Identifier: MIT

"""
Stack Coregistration configuration structure
--------------------------------------------
"""

from dataclasses import dataclass

from bps.common.io import common


@dataclass
class PrimaryImageSelectionConf:
    """Primary image selection configuration."""

    primary_image_selection_information: common.PrimaryImageSelectionInformationType
    rfi_decorrelation_threshold: float
    faraday_decorrelation_threshold: float
