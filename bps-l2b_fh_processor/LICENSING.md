# LICENSING

<!-- SPDX-License-Identifier: MIT -->

## 1. License decision (REQ-LIC-00)

**Primary license:** [MIT](LICENSES/MIT.txt)

This decision applies to all original source code, tests, documentation, and
configuration files in this repository that are authored by ARESYS S.r.l.
under contract with the European Space Agency (ESA).

The license was chosen to maximise adoption and interoperability with the
broader scientific Python ecosystem, consistent with the BIOMASS mission's
open-science objectives.

---

## 2. Mixed-license policy

| Component | SPDX identifier | Notes |
|-----------|-----------------|-------|
| `src/bps/l2b_fh_processor/` — original source | `MIT` | See `LICENSES/MIT.txt` |
| `src/bps/l2b_fh_processor/xsd/biomass-xsd/` — ESA XSD schemas | See XSD README | Schemas distributed under ESA terms; see `xsd/biomass-xsd/README.md` at the BPS monorepo root |
| Test fixtures under `tests/` | `MIT` | Synthetic data only; any real satellite-derived fixtures carry their own provenance — see `tests/unit/conftest.py` |
| Third-party dependencies | Various — see `CREDITS.md` | Listed in full in `CREDITS.md` |

---

## 3. REUSE compliance

This package aims for [REUSE 3.x](https://reuse.software/) compliance:

- All files contain an `SPDX-License-Identifier` header **or** are covered by
  the bulk declaration in `.reuse/dep5`.
- Full license texts are in `LICENSES/MIT.txt`.
- Run `reuse lint` to verify compliance locally.

---

## 4. Third-party dependency constraints

### 4.1 `arepytools` — **STATUS: DECISION PENDING**

> **Risk flag (REQ-LIC-04 / REQ-LIC-05):** `arepytools` is developed by
> ARESYS S.r.l. and is currently **not published on a public package index**
> (PyPI or conda-forge).  This blocks full open-source installability for
> external users.
>
> **Decision required (before MS4):** one of:
>
> 1. **Publish `arepytools` on PyPI / conda-forge** — preferred; removes all
>    constraints for external users.
> 2. **Create a public abstraction layer** — expose a minimal interface so
>    the FH processor can run in a degraded/stub mode without `arepytools`.
> 3. **Document as an authorised private dependency** — clearly state in
>    `README.md`, `GETTING_STARTED.md`, and `PUBLIC_MODE.md` that external
>    users must obtain `arepytools` from ARESYS via a separate agreement.
>
> Until this decision is made, the install instructions in `README.md` include
> a prominent note about this dependency.

### 4.2 `bps-common` and `bps-transcoder`

These are sibling BPS packages, also developed by ARESYS S.r.l. under the
same MIT license.  They must be published to the same public index as this
package before or simultaneously with the `bps-l2b_fh_processor` release.

### 4.3 Other runtime dependencies

| Package | Typical license | Notes |
|---------|-----------------|-------|
| `numpy` | BSD-3-Clause | |
| `scipy` | BSD-3-Clause | |
| `numba` | BSD-2-Clause | |
| `netcdf4` | MIT | |
| `xsdata` | MIT | |
| `click` | BSD-3-Clause | |

No copyleft (GPL/LGPL/AGPL) runtime dependencies are introduced.

---

## 5. Documentation license

Unless otherwise stated, all documentation in `docs/` is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

---

## 6. Contributor agreement (DCO)

Contributions to this repository are governed by the
[Developer Certificate of Origin (DCO) 1.1](https://developercertificate.org/).
By making a contribution you certify that you have the right to submit it
under the terms of the MIT license.

Add `Signed-off-by: Your Name <your@email>` to each commit, or use
`git commit --signoff`.

---

## 7. Software Reuse File (SRF) — see CREDITS.md

A full Software Reuse File listing all components and their license
provenance is maintained in [CREDITS.md](CREDITS.md).

---

*Last updated: 2026-02-11*
