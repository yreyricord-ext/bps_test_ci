# CREDITS — Software Reuse File (SRF)

<!-- SPDX-License-Identifier: MIT -->

This file is the Software Reuse File (SRF) for `bps-l2b_fh_processor`.
It lists all software components distributed with or required by this package,
their copyright holders, and their license provenance.

---

## 1. Original work

| Component | Copyright | License | Source |
|-----------|-----------|---------|--------|
| `bps-l2b_fh_processor` (this package) | © 2025 ARESYS S.r.l., developed under contract with ESA | MIT | `LICENSES/MIT.txt` |

---

## 2. Sibling BPS packages (runtime dependencies)

| Package | Copyright | License | Notes |
|---------|-----------|---------|-------|
| `bps-common` | © 2025 ARESYS S.r.l. / ESA | MIT | Same BPS monorepo |
| `bps-transcoder` | © 2025 ARESYS S.r.l. / ESA | MIT | Same BPS monorepo |

---

## 3. Aresys proprietary dependencies

| Package | Copyright | License | Status |
|---------|-----------|---------|--------|
| `arepytools` | © ARESYS S.r.l. | Proprietary (ARESYS) | **DECISION PENDING** — see `LICENSING.md §4.1` |

> **Action required:** The `arepytools` provenance and redistribution terms
> must be formally documented before the MS4 release.  Contact ARESYS for
> licensing terms if you are an external user.

---

## 4. Open-source runtime dependencies

| Package | Copyright | License | SPDX |
|---------|-----------|---------|------|
| numpy | © NumPy contributors | BSD-3-Clause | `BSD-3-Clause` |
| scipy | © SciPy contributors | BSD-3-Clause | `BSD-3-Clause` |
| numba | © Anaconda, Inc. and contributors | BSD-2-Clause | `BSD-2-Clause` |
| netcdf4 | © Jeff Whitaker and contributors | MIT | `MIT` |
| xsdata | © Christodoulos Stylianou | MIT | `MIT` |
| click | © Pallets Projects | BSD-3-Clause | `BSD-3-Clause` |

---

## 5. XSD schemas

| Artefact | Copyright | License / Restrictions | Notes |
|----------|-----------|------------------------|-------|
| `bio-aux-pp2_fh.xsd` | © ESA | ESA terms — see `xsd/biomass-xsd/README.md` | Bundled at build time from `BPS/xsd/biomass-xsd/` |
| `bio-common-types.xsd` | © ESA | ESA terms — see `xsd/biomass-xsd/README.md` | Bundled at build time from `BPS/xsd/biomass-xsd/` |

---

## 6. Build / development tools (not distributed)

These tools are used only during development and CI; they are not bundled
in releases.

| Tool | License |
|------|---------|
| setuptools / wheel / pip | MIT |
| black | MIT |
| ruff | MIT |
| mypy | MIT |
| pytest / pytest-cov | MIT |
| pre-commit | MIT |
| detect-secrets | Apache-2.0 |
| reuse | GPL-3.0-or-later (tool only, not propagated to this package) |
| Sphinx | BSD-2-Clause |

---

*Last updated: 2026-02-11 — update this file at every release.*
