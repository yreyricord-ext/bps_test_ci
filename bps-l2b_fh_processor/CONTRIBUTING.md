# Contributing to bps-l2b_fh_processor

<!-- SPDX-License-Identifier: MIT -->

Thank you for your interest in contributing to the BIOMASS Processing Suite!
This document covers the contribution process for the
**L2b Forest Height (FH) Processor**.  For BPS-wide policies (code standards,
versioning strategy, governance structure), refer to the
[BPS Documentation](https://biomass-disc.info/docs).

---

## Table of contents

1. [Code of conduct](#1-code-of-conduct)
2. [How to contribute](#2-how-to-contribute)
3. [Development environment](#3-development-environment)
4. [Code standards](#4-code-standards)
5. [Testing](#5-testing)
6. [Documentation](#6-documentation)
7. [Pull request checklist](#7-pull-request-checklist)
8. [Contributor agreement (DCO)](#8-contributor-agreement-dco)
9. [Updating NOTICE and CREDITS](#9-updating-notice-and-credits)

---

## 1. Code of conduct

All contributors are expected to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).  Be respectful and constructive.

---

## 2. How to contribute

### Reporting bugs

Open an issue using the [Bug Report template](.github/ISSUE_TEMPLATE/bug_report.md).
Include: processor version, Python version, OS, full log output, and a minimal
reproducer.

### Requesting features

Open an issue using the [Feature Request template](.github/ISSUE_TEMPLATE/feature_request.md).
Describe the use case and expected behaviour.

### Submitting code

1. Fork the repository and create a feature branch:
   ```bash
   git checkout -b feat/my-feature
   ```
2. Make your changes following the [code standards](#4-code-standards).
3. Add tests — see [Testing](#5-testing).
4. Commit with a sign-off (DCO):
   ```bash
   git commit -s -m "feat: add support for XYZ"
   ```
5. Open a Pull Request against `main`.

---

## 3. Development environment

```bash
# Clone the BPS monorepo
git clone https://github.com/biomass-disc/bps.git
cd bps/bps/l2b_fh_processor

# Create a virtual environment
python -m venv .venv && source .venv/bin/activate

# Install in editable mode with dev extras
pip install -e ".[dev]"

# Install pre-commit hooks
pip install pre-commit && pre-commit install
```

Pre-commit hooks (`black`, `ruff`, `mypy`, `detect-secrets`, `reuse`) run
automatically on every commit.  Run them manually with:

```bash
pre-commit run --all-files
```

See [docs/developer_guide/testing.md](docs/developer_guide/testing.md) for the
full pre-commit and CI workflow documentation (REQ-PY-08).

---

## 4. Code standards

- **Formatter:** `black` (line length 120).
- **Linter:** `ruff` (see `pyproject.toml [tool.ruff]`).
- **Type hints:** all public functions must have type annotations; run `mypy src/`.
- **Docstrings:** NumPy style for all public functions, classes, and modules.
- **No `assert` in production code:** use typed exceptions (`ValueError`,
  `RuntimeError`, `FileNotFoundError`).
- **SPDX headers:** every new file must include an `SPDX-License-Identifier: MIT`
  header comment.

---

## 5. Testing

All contributions must include appropriate tests.  See
[docs/developer_guide/testing.md](docs/developer_guide/testing.md) for the
full testing strategy and tier classification.

```bash
# Tier 0 — unit tests (required before every PR)
pytest tests/unit/ -v -m "unit or smoke"

# With coverage
pytest tests/unit/ --cov=bps.l2b_fh_processor --cov-report=term-missing
```

The Tier 0 CI pipeline (`ci.yml`) must be **green** before merge.

---

## 6. Documentation

- Update `docs/user_guide/` if you change the CLI or configuration format.
- Update `docs/developer_guide/` if you change the architecture.
- Update `CHANGELOG.md` (under `[Unreleased]`) for every user-visible change.
- API docs are auto-generated from docstrings; no manual update is needed.

---

## 7. Pull request checklist

Before opening a PR, verify:

- [ ] Pre-commit hooks pass (`pre-commit run --all-files`).
- [ ] All unit tests pass (`pytest tests/unit/`).
- [ ] Coverage is not reduced below the threshold in `pyproject.toml`.
- [ ] `CHANGELOG.md` updated.
- [ ] SPDX header added to any new file.
- [ ] `NOTICE` and `CREDITS.md` updated if a new dependency is introduced.
- [ ] Commit messages include `Signed-off-by:` (DCO).

---

## 8. Contributor agreement (DCO)

This project uses the
[Developer Certificate of Origin (DCO) 1.1](https://developercertificate.org/).

Add `Signed-off-by: Your Name <your@email.com>` to every commit:

```bash
git commit --signoff   # or -s
```

This is enforced by the `dco.yml` workflow on all PRs.

---

## 9. Updating NOTICE and CREDITS

When you add a new third-party dependency:

1. Add an entry in `CREDITS.md` with: package name, copyright, SPDX license,
   and source URL.
2. Add an entry in `NOTICE` under the appropriate section.
3. Verify that the licence is in the allowlist in `LICENSING.md §4`.
4. Ensure the dependency does not introduce a copyleft (GPL) constraint.
