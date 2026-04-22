# Public Mode (REQ-OSS-05)

<!-- SPDX-License-Identifier: MIT -->

This document defines the **public mode** of the `bps-l2b_fh_processor`:
the subset of functionality that is runnable by an external user who has
access only to publicly available packages.

---

## Included in public mode

| Component | Status | Notes |
|-----------|--------|-------|
| `bps-l2b_fh_processor` package | Public | This repository |
| `numpy`, `scipy`, `numba`, `netcdf4`, `xsdata`, `click` | Public | Available on PyPI / conda-forge |
| `bps-common` | Public (pending) | Same BPS monorepo — will be published simultaneously |
| `bps-transcoder` | Public (pending) | Same BPS monorepo — will be published simultaneously |

## Excluded from public mode (private / pending)

| Component | Reason | Resolution path |
|-----------|--------|-----------------|
| `arepytools` | ARESYS proprietary library | Decision pending — see [LICENSING.md §4.1](LICENSING.md) |
| Real BIOMASS satellite data | ESA restricted | Not required for unit/smoke tests |
| Tier 1/2 TDS (Test Data Set) | Restricted / large | Fetch script provided; licence TBD |

---

## Public mode smoke test

The following command must succeed in a clean environment with only publicly
available packages (and `arepytools` once its status is resolved):

```bash
pip install bps-l2b_fh_processor bps-common bps-transcoder  # and arepytools
pytest tests/unit/ -m public -v
```

Expected result: **all tests marked `public` pass, no import errors**.

This is the **acceptance test** for REQ-OSS-05.

---

## CI job for public mode

The `ci.yml` workflow runs public-mode tests in every Tier 0 pipeline:

```yaml
pytest tests/unit/ -v -m "unit or smoke or public"
```

---

## Status tracking

| Requirement | Status |
|-------------|--------|
| REQ-OSS-05 — Public mode smoke test | Blocked on `arepytools` resolution |
| REQ-LIC-04 — No proprietary bundle required | Blocked on `arepytools` resolution |
| REQ-LIC-05 — External install without private deps | Blocked on `arepytools` resolution |

Update this file when the `arepytools` decision is made.
