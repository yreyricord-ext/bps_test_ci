# Scientific Regression Tests (Tier 2)

<!-- SPDX-License-Identifier: MIT -->

Scientific regression tests compare processor outputs against a **golden
baseline** to detect unintended changes to the scientific algorithm
(REQ-TST-05, REQ-TST-08, REQ-CICD-07, REQ-CICD-08).

## Status

> **TODO (Phase 4):** Golden baseline data and TDS (Test Data Set) must be
> defined, licensed, and documented before these tests can be activated.
> See `BPS/e2e_validation/` for the end-to-end validation data strategy.

## When to run

Scientific regression tests are labelled `regression` and triggered via the
Tier 2 CI pipeline (`tier2.yml`).  They are **not** part of the Tier 0 fast
pipeline.

## Requirements for golden baseline (REQ-TST-04, REQ-TST-07)

1. Baseline outputs must be generated from a tagged, reviewed version of the
   processor.
2. Provenance of input TDS: documented in `tests/scientific_regression/
   golden_baseline/PROVENANCE.md`.
3. Input TDS licence: permissive open licence or ESA open-data licence.
4. Metrics tracked: RMSE, bias, correlation coefficient per output layer
   (REQ-CICD-08).
5. HTML report published as CI artefact (REQ-CICD-09).

## Folder structure (target)

```
tests/scientific_regression/
├── README.md                          (this file)
├── golden_baseline/
│   ├── PROVENANCE.md                  (TDS origin, version, licence)
│   ├── fetch_tds.sh                   (reproducible download script)
│   └── <tile_id>/
│       └── expected_outputs/          (reference NetCDF outputs)
├── conftest.py                        (fixtures for this tier)
└── test_fh_regression.py              (regression test cases)
```
