# SPDX-License-Identifier: MIT
# Project: BIOMASS Processing Suite (BPS)
# Copyright (c) 2025, ARESYS S.r.l.
# Developed under contract with the European Space Agency (ESA)
import shutil
import warnings
from pathlib import Path

from setuptools import setup


def xsd_files_copy():
    """Copy required XSD schema files from the monorepo xsd/biomass-xsd/ directory.

    In the BPS monorepo the schemas live at BPS/xsd/biomass-xsd/.  This
    function resolves that path relative to the package root and copies the
    two XSD files required by the FH processor into the installed package
    tree so they are accessible via importlib.resources at runtime.

    The function also handles a standalone (out-of-monorepo) build: if the
    source XSD is absent but a previously-copied destination already exists,
    it emits a warning and reuses the stale copy rather than failing hard.
    """
    required_biomass_xsd = {
        "bio-aux-pp2_fh.xsd",
        "bio-common-types.xsd",
    }

    # BPS/xsd/biomass-xsd/ is two levels above this processor's directory
    # in the monorepo layout: BPS/bps/l2b_fh_processor/setup.py → BPS/
    package_root = Path(__file__).resolve().parent.parent.parent

    internal_biomass_xsd_dir = Path("src", "bps", "l2b_fh_processor", "xsd", "biomass-xsd")
    internal_biomass_xsd_dir.mkdir(exist_ok=True, parents=True)

    for xsd in required_biomass_xsd:
        source = package_root.joinpath("xsd", "biomass-xsd", xsd)
        destination = internal_biomass_xsd_dir.joinpath(xsd)

        if not source.exists():
            if destination.exists():
                warnings.warn(
                    f"XSD source {source} not found; reusing cached {destination}.",
                    stacklevel=2,
                )
                continue
            raise RuntimeError(
                f"Cannot find required XSD file: {source}\n"
                "Ensure the BPS monorepo xsd/biomass-xsd/ directory is present, "
                "or provide the XSD files at the expected path."
            )

        try:
            shutil.copyfile(source, destination)
        except OSError as exc:
            raise RuntimeError(f"{internal_biomass_xsd_dir} is not writable") from exc


xsd_files_copy()

setup()
