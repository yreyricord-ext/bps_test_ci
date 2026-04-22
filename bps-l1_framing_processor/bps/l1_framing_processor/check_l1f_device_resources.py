# Copyright (C) 2025 ARESYS S.r.l.
# SPDX-FileCopyrightText: 2026 Aresys S.r.l.
#
# SPDX-License-Identifier: Apache-2.0
# SPDX-License-Identifier: MIT

"""
Constraints on allocated resources
----------------------------------
"""

from functools import partial

from bps.common.device_resources_constraints import (
    RequiredResources,
    raise_if_resources_are_not_enough,
)

L1F_REQUIRED_RESOURCES = RequiredResources(
    suggested_cpu_cores=None,
    ram_size_mb=2048,
    ramdisk_size_mb=None,
    disk_size_mb=4096,
)

raise_if_resources_are_not_enough_for_l1f_processing = partial(
    raise_if_resources_are_not_enough, required_resources=L1F_REQUIRED_RESOURCES
)
