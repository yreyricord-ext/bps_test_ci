# Testing Guide

<!-- SPDX-License-Identifier: MIT -->

## Test tiers

Tests are organised into four tiers matching the CI/CD pipeline
(REQ-TST-01, REQ-CICD-02):

| Tier | Marker | Location | Trigger | Dependencies |
|------|--------|----------|---------|--------------|
| 0 — Unit | `unit`, `smoke`, `public` | `tests/unit/` | Every PR | None (stdlib only for `public`) |
| 1 — Integration | `integration` | `tests/integration/` | Schedule / manual | `bps-common`, `bps-transcoder` |
| 2 — Scientific regression | `regression` | `tests/scientific_regression/` | Manual / TDS available | All + TDS |
| — — E2E chain | `e2e` | `tests/e2e/` | Manual | Full monorepo |

## Running tests locally

```bash
# Install dev dependencies
pip install pytest pytest-cov

# Tier 0 — no private deps needed
pytest tests/unit/ -v -m "unit or smoke or public"

# Tier 0 — all unit tests (requires bps-common)
pytest tests/unit/ -v

# Tier 1 — integration
pytest tests/integration/ -v -m integration

# With coverage
pytest tests/unit/ --cov=bps.l2b_fh_processor --cov-report=html
# Open htmlcov/index.html in your browser
```

## Coverage targets

| Module | Minimum coverage |
|--------|-----------------|
| `core/parsing.py` | 80% |
| `core/translate_job_order.py` | 75% |
| `processor_interface/xsd_validation.py` | 70% |
| Overall package | 60% |

Coverage is enforced in CI (`fail_under = 60` in `pyproject.toml`).

## Test data strategy (REQ-TST-04)

- **Unit tests** use only synthetic, minimal data constructed in-memory.
  No real BIOMASS product data is required or committed.
- **Integration fixtures** (in `tests/integration/fixtures/`) are small
  synthetic XML files, licensed MIT, committed to the repository.
- **Regression TDS** (in `tests/scientific_regression/golden_baseline/`) is
  managed externally.  Run `tests/scientific_regression/golden_baseline/
  fetch_tds.sh` to download it.  Provenance and licence are in
  `PROVENANCE.md` in that directory.

## Writing new tests

1. Choose the correct tier and marker.
2. Use `pytest.importorskip("bps.common")` at the top of files that need
   private packages — this gracefully skips the test if not installed.
3. Add synthetic fixtures to `tests/unit/fixtures/` (not to `tests/integration/`).
4. Reference this guide from `CONTRIBUTING.md`.
