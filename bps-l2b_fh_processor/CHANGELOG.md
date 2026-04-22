# Changelog

<!-- SPDX-License-Identifier: MIT -->

All notable changes to `bps-l2b_fh_processor` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Open-source compliance scaffold: `LICENSING.md`, `CREDITS.md`, `NOTICE`,
  `CITATION.cff`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
  `SECURITY.md`, `MAINTAINERS.md`.
- REUSE compliance: `LICENSES/MIT.txt`, `.reuse/dep5`.
- `src/` layout migration (PEP 518 src-layout).
- `tests/` directory with unit test skeleton.
- `docs/` directory with `user_guide/`, `developer_guide/`, `product_definitions/`, `api/`.
- GitHub Actions workflows: Tier 0 CI (`ci.yml`), DCO check (`dco.yml`),
  release workflow (`release.yml`).
- `.pre-commit-config.yaml` with `black`, `ruff`, `mypy`, `detect-secrets`, `reuse-lint`.
- `pyproject.toml`: added `black`, `ruff`, `mypy`, `pytest`, `coverage` configuration.
- `setup.cfg`: added missing runtime dependencies (`scipy`, `xsdata`, `netcdf4`),
  `project_urls`, and PyPI classifiers.
- GitHub issue and PR templates.
- `PUBLIC_MODE.md` documenting the public-mode smoke-test contract.

### Changed
- `setup.py`: updated XSD copy path to match monorepo `BPS/xsd/biomass-xsd/` layout.
- Production `assert` statements replaced with explicit exceptions (`ValueError`,
  `RuntimeError`, `FileNotFoundError`) in `commands.py` and `translate_job_order.py`.

---

## [4.4.0] — Internal release (pre-open-source)

Initial version delivered to ESA as part of the BIOMASS Processor Delivery.

### Features
- L2b Forest Height processing from BIOMASS L2a FH/TFH products.
- Optional L2b FD product input for enhanced forest height estimation.
- AUX PP2 FH parameter file parsing and XSD validation.
- CLI entry point: `bps_l2b_fh_processor`.

---

[Unreleased]: https://github.com/biomass-disc/bps/compare/bps-l2b_fh_processor-4.4.0...HEAD
[4.4.0]: https://github.com/biomass-disc/bps/releases/tag/bps-l2b_fh_processor-4.4.0
