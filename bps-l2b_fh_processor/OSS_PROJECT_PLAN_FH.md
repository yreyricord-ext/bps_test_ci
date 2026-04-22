# Project Plan - Open-Sourcing the Forest Height (FH) Processor

<!-- SPDX-License-Identifier: MIT -->

**Version:** 1.11  
**Date:** 26 March 2026  
**Status:** In progress - Phase 1 start  
**Recipients:** ARESYS S.r.l. (technical and legal teams), ESA Technical Officer, ESA OSPO

> **Note:** This document is **self-contained**. It does not reference any external SOW.
> All requirements to be satisfied are listed explicitly in Section 2.
> In the HTML build, use **Do it?**, per-row **Priority** (Low / Normal / High), and **Who (tracker)** on task tables, plus the fillable fields for **TBD** / **To be assigned** / **To be decided** cells (saved in the browser).

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Full Requirements Catalogue](#2-full-requirements-catalogue)
3. [Scope and Assumptions](#3-scope-and-assumptions)
4. [Task List by Category](#4-task-list-by-category)
5. [Roles and Responsibilities (RACI)](#5-roles-and-responsibilities-raci)
6. [Meetings and Governance Workshops](#6-meetings-and-governance-workshops)
7. [Timeline and Milestones](#7-timeline-and-milestones)
8. [Risk Register](#8-risk-register)
9. [Acceptance Criteria - Definition of Done per Milestone](#9-acceptance-criteria---definition-of-done-per-milestone)
10. [Immediate Actions - Next Steps](#10-immediate-actions---next-steps)
11. [Annex - Documents to be produced under this plan](#annex-documents-to-be-produced-under-this-plan)
12. [Annex - Open Science process (schemas + cadence)](#annex-open-science-process-schemas-cadence)
13. [Annex - Scientific Breakpoint (Forest Height pilot)](#annex-scientific-breakpoint-forest-height-pilot)
14. [Annex - Engineering practices (reference detail)](#annex-engineering-practices-reference-detail)

---

## 1. Executive Summary

### Context

The **Forest Height (FH)** processor is part of the **BIOMASS Processing Suite (BPS)**,
developed by ARESYS S.r.l. under contract with ESA. As part of the BIOMASS mission's
open science commitments, this processor must be brought into compliance with
community and legal open source standards before its public release.

**Objective:** deliver the FH processor as an open source package on GitHub
by **May 2026**, installable by external users, compliant with software industry
best practices and validated by all stakeholders.

### State of the `main` branch - starting point (6 April 2026)

The repository currently contains the following elements, present before any open-sourcing work:

| What exists | What is missing |
|------------|----------------|
| `LICENSE.txt` (MIT) | Tests (`tests/` does not exist) |
| `pyproject.toml` (PEP 517/518, minimal) | CI/CD (no GitHub Actions workflow) |
| `setup.cfg` with `python_requires >= 3.12` | `README.md` (contains only `# BPS`) |
| `recipe/meta.yaml` conda (source as local `file://`) | Documentation (`docs/` does not exist) |
| SPDX headers on `.py` files | `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` |
| `MANIFEST.in` (partial) | `SECURITY.md`, `MAINTAINERS.md`, `NOTICE`, `CITATION.cff` |
| Declared console script entry point | Missing dependencies in `install_requires` (scipy, xsdata, netcdf4) |
| | src-layout (currently flat layout `bps/l2b_fh_processor/`) |
| | REUSE / SBOM / `LICENSES/` |

### What needs to be done - summary

```
Critical (blocking MS4)      : arepytools public availability on PyPI + licence clearance
                               + CI-validated public installation (blocks public installation,
                               free redistribution and publication on PyPI/conda),
                               src-layout, BioPAL/BPS repository configuration, all
                               governance files, full CI/CD (Tier 0/1), REUSE audit,
                               SBOM, ESA XSD licences, 60% coverage

Important (required before MS4) : product_definitions, stub data for CI Tier 0/1, GOVERNANCE.md,
                               public conda URL, Zenodo DOI, 2nd maintainer,
                               Sphinx build + linkcheck CI

Optional (post-MS4)          : Tier 2 CI with real data (TDS), notebooks, devcontainer, community metrics
```

### Critical blocker

> **`arepytools`** (ARESYS) is a dependency of `bps.common`. It was previously
> bundled inside the legacy `biopal` PyPI package (archived), where it was
> described as an I/O library that would *"be turned to an independent library
> in the future"*. ARESYS has confirmed they are opening a PyPI registration
> request for `arepytools` as a standalone package - this is the most likely
> resolution path (option a). **This must be confirmed and tracked before MS1.**
> See Section 8 - Risk R1 for remaining options and fallbacks.

---

## 2. Full Requirements Catalogue

> This section lists **all requirements** to be satisfied for the open-sourcing of
> the FH processor. It starts from the state of the `main` branch **before any modifications**
> and describes for each requirement the concrete work to be done.
>
> **Status legend:**
> - [OK] **Present** - already existed in the original repository
> - [To do] **To do** - absent or insufficient, work described in the next column
> - [Blocked] **Blocked** - cannot be done until an external decision is made

---

### 2.1 Open Source & Accessibility

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| OSS-01 | Source code must be published under an OSI-approved open source licence | [OK] MIT `LICENSE.txt` present | - |
| OSS-02 | The repository must be publicly accessible (GitHub or equivalent) without authentication | [OK] `https://github.com/BioPAL/BPS` | Configure branch protection settings and mandatory PR reviews on the existing repository |
| OSS-03 | The repository must contain no secrets, credentials or sensitive operational data | [To do] | Configure `detect-secrets` as a pre-commit hook, add a CI scan job, and perform a manual audit before the first public push |
| OSS-04 | A standard citation file (`CITATION.cff`) must be present at the root | [To do] | Create the `CITATION.cff` file with project metadata (authors, title, version, DOI to be filled after release) |
| OSS-05 | The processor must be installable and runnable from scratch in a clean environment without private dependencies | [Pending] | `arepytools` PyPI publication in progress (ARESYS confirmed) - to be confirmed and validated before MS1 |
| OSS-06 | A `NOTICE` file listing all attributions (ESA, ARESYS, third-party components) must be present | [To do] | Write the `NOTICE` file by inventorying all required attributions (ESA, ARESYS, scipy, xsdata, etc.) |

---

### 2.2 Licences & Legal Compliance

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| LIC-01 | The licence decision must be formally documented in a `LICENSING.md` file | [To do] | Write `LICENSING.md`: MIT decision recorded, mixed-licence policy, `arepytools` status, DCO mechanism - to be validated by ESA OSPO at R1 |
| LIC-02 | All third-party components must be inventoried with their licence and provenance in `CREDITS.md` | [To do] | Create `CREDITS.md` (Software Reuse File): list all components (scipy, xsdata, netcdf4, arepytools, ESA XSD schemas) with licence, copyright and source URL |
| LIC-03 | A Software Bill of Materials (SBOM) in SPDX or CycloneDX format must be generated at each release | [To do] | Configure automatic generation of a CycloneDX JSON SBOM in the release workflow (`release.yml`) |
| LIC-04 | Users must be able to use the software without unpublished licence constraints | [Pending] | Likely unblocked once `arepytools` is published on PyPI (in progress) - confirm licence of the standalone package |
| LIC-05 | Users must be able to redistribute the software in accordance with the MIT licence | [Pending] | Likely unblocked once `arepytools` is published on PyPI (in progress) - confirm its licence is compatible with MIT |
| LIC-06 | A `LICENSES/` directory containing the full licence text must be present | [To do] | Create the `LICENSES/` directory and place the full MIT licence text there (`LICENSES/MIT.txt`) |
| LIC-07 | Documentation must itself be licenced and indicate this explicitly | [To do] | Add SPDX headers to all `.md`, `.rst` files in the `docs/` directory |
| LIC-08 | All components must have an explicit Copyright (ARESYS, ESA) | [To do] | Check and complete copyright headers on all files: `.py` (partially present), `.xsd`, `.yaml`, `.cfg`, `.toml` |
| LIC-09 | A DCO (Developer Certificate of Origin) or CLA mechanism must be in place for contributions | [To do] | Create the GitHub Actions workflow `dco.yml` verifying the presence of `Signed-off-by` on each commit in PRs |
| LIC-10 | All source files (`.py`, `.xsd`, `.yaml`, `.cfg`, `.toml`) must carry an SPDX header | [To do] | Run a `reuse lint` audit on the entire repository and fix all files that do not carry a valid SPDX header |

---

### 2.3 Python & Packaging

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| PY-01 | The package must require Python ≥ 3.12 | [OK] Present in `setup.cfg` | - |
| PY-02 | The package must use PEP 517/518 (`pyproject.toml`) | [OK] `pyproject.toml` present | - |
| PY-03 | The package must use a src-layout (`src/bps/...`) | [To do] | Move `bps/l2b_fh_processor/` to `src/bps/l2b_fh_processor/`, update `setup.cfg` (`package_dir`, `where = src`), `setup.py` (XSD copy path), and `MANIFEST.in` |
| PY-04 | Pre-commit hooks must be configured: `black`, `ruff`, `mypy`, `detect-secrets`, `reuse` | [To do] | Create `.pre-commit-config.yaml` with the 5 hooks and document installation in `CONTRIBUTING.md` |
| PY-05 | All production dependencies must be declared in `install_requires` | [To do] | Add missing dependencies in `setup.cfg`: `scipy`, `xsdata`, `netcdf4` (present in `recipe/meta.yaml` but absent from `install_requires`) |
| PY-06 | Access to embedded resources (XSD schemas) must use `importlib.resources` | [To do] | After src-layout migration, verify the code uses `importlib.resources` to access XSD and not an absolute or relative path |
| PY-07 | No backup files (`*.bak`, `*.orig`) or secrets must be present in the repository | [To do] | Configure `detect-secrets` in pre-commit and add a CI check for unwanted files |
| PY-08 | PyPI classifiers must be complete | [To do] | Update `setup.cfg`: add missing classifiers (`Development Status`, `Intended Audience :: Science/Research`, `Topic :: Scientific/Engineering`, supported Python versions) |

---

### 2.4 Tests

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| TST-01 | A structured test tree must exist: `tests/unit/`, `tests/integration/`, `tests/scientific_regression/`, `tests/e2e/` | [To do] | Create the `tests/` tree with the 4 subdirectories, a `conftest.py` with pytest markers, and an `__init__.py` per directory |
| TST-02 | Unit tests must cover the critical modules: parsing, job order, XSD validation, smoke | [To do] | Write unit tests for: `test_parsing.py`, `test_translate_job_order.py`, `test_smoke.py`, `test_package_metadata.py` |
| TST-03 | Code coverage must be measured with a minimum threshold of 60% | [To do] | Configure `pytest-cov` in `pyproject.toml`, set the threshold to 60% and integrate it into the Tier 0 CI pipeline |
| TST-04 | CI Tier 0/1 tests must rely on synthetic stub data embedded in the repository, with no external dependency | [To do] | Create small XML stub files reproducing the format of real inputs (Job Order, AUX PP2 FH) but with fake values, sufficient to verify that the code executes without error |
| TST-05 | Scientific regression tests with a golden baseline are desirable but depend on real data not yet available | [Blocked] | Depends on the availability of real reference data (TDS) - to be planned in the next phase after MS4 |
| TST-06 | A test guide must be documented in the developer guide | [To do] | Write `docs/developer_guide/testing.md`: test types, commands, pytest markers, adding new tests |
| TST-07 | Large test data (Tier 2) is not available for May 2026 | [Blocked] | Deferred to the next phase - depends on the availability of a public endpoint for reference data validated by ESA TO |
| TST-08 | Scientific regression tests (Tier 2) must produce an HTML report | [Blocked] | Depends on TST-05 and TST-07 - to be implemented in the next phase once real data is available |

**Open Science validation mapping (V0–V3):**

- **V0** corresponds to Tier 0 CI fundamentals: unit tests + invariants (TST-02, TST-03).
- **V1** corresponds to Tier 0/1 validation using synthetic stub data embedded in the repository (TST-04).
- **V3** corresponds to Tier 2 scientific regression with curated reference datasets + golden baselines (TST-05, TST-07, TST-08), deferred post-MS4.

---

### 2.5 Documentation

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| DOC-01 | A complete `README.md` must be present: description, CI badges, installation, CLI usage, doc links | [To do] | Completely rewrite the `README.md` (currently near-empty): badges, TOC, overview, installation, CLI usage, architecture, links to full docs, citation |
| DOC-02 | The README must include: overview, prerequisites, installation, usage example, link to docs | [To do] | Included in DOC-01 |
| DOC-03 | A `docs/` tree must contain: `user_guide/`, `developer_guide/`, `product_definitions/`, `api/` | [To do] | Create the `docs/` tree with the 4 subdirectories and place content files within them |
| DOC-04 | API documentation must be generated via Sphinx with NumPy-style docstrings | [To do] | Adapt the existing Sphinx configuration (`BioPAL/doc/conf.py`, `api.rst`, etc.) to the BPS/FH repository, verify existing docstrings, integrate `sphinx-build` and `linkcheck` in CI |
| DOC-05 | Output product definitions (L2b FH/TFH NetCDF formats, AUX PP2 FH schema) must be documented | [To do] | Write `docs/product_definitions/` with format descriptions (to be validated by ESA TO) |
| DOC-06 | A quick-start guide (`GETTING_STARTED.md`) must allow a new developer to be up and running | [To do] | Adapt the existing `GETTING_STARTED.md` (`BioPAL/doc/GETTING_STARTED.md`) to the BPS/FH context and have it tested by someone external to the team - to be validated at GV2 |
| DOC-07 | XSD schemas must be documented with their provenance (author, version, licence) | [To do] | Create `BPS/xsd/biomass-xsd/README.md` documenting the origin, version and licence of each XSD schema (to be confirmed with ESA TO) |

---

### 2.6 CI/CD & Infrastructure

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| CICD-01 | A Tier 0 CI pipeline must run on every PR: lint + format + typing + unit tests | [To do] | Create `.github/workflows/ci.yml` with jobs: reuse-lint, pre-commit, bandit, build, unit-tests, docs-build |
| CICD-02 | The Tier 0 CI pipeline must block PR merge on failure | [To do] | Configure branch protection rules on the GitHub repository (required status checks) |
| CICD-03 | A release pipeline must automate: sdist/wheel build + SBOM + GitHub Release | [To do] | Create `.github/workflows/release.yml` triggered on `v*` tags |
| CICD-04 | REUSE verification must be integrated into the CI pipeline | [To do] | Add the `reuse lint` job in `ci.yml` |
| CICD-05 | Security scan (`bandit`) must be integrated into the CI pipeline | [To do] | Add the `bandit -r src/` job in `ci.yml` |
| CICD-06 | A Tier 1 CI pipeline (smoke + integration) must run periodically | [To do] | Create `.github/workflows/tier1.yml` with scheduled trigger (e.g. nightly) |
| CICD-07 | A Tier 2 CI pipeline (scientific regression) must run on release branches | [Blocked] | Depends on real reference data (TDS) - defer to the next phase after MS4; Tier 0/1 CI uses embedded stub data |
| CICD-08 | The Tier 2 pipeline must produce a viewable HTML regression report | [To do] | Configure the generation and upload of the HTML report as a CI artifact |
| CICD-09 | Dependencies must be automatically monitored (Dependabot) | [To do] | Create `.github/dependabot.yml` for pip and GitHub Actions |
| CICD-10 | PyPI publication must use GitHub trusted publishing (no stored token) | [To do] | Configure PyPI trusted publishing in `release.yml` and in the PyPI account settings |
| CICD-11 | Sphinx linkcheck must be integrated into the CI pipeline | [To do] | Add the `sphinx-build -b linkcheck` job in `ci.yml` |

---

### 2.7 Packaging & Distribution

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| PKG-01 | A `CHANGELOG.md` in Keep a Changelog format must be maintained | [To do] | Create `CHANGELOG.md` with the `[Unreleased]` section and document all changes accumulated since the beginning |
| PKG-02 | The project's public URLs must be set in `setup.cfg` (`project_urls`) | [To do] | Fill in all `project_urls` in `setup.cfg`: `https://github.com/BioPAL/BPS` (Repository), Homepage, Docs, Issues, Changelog |
| PKG-03 | The conda recipe must point to a public source (GitHub Release URL + SHA256) | [To do] | Replace `file://` in `recipe/meta.yaml` with the GitHub Release URL and fill in the sdist SHA256 (after first release) |
| PKG-04 | The package must be publishable on PyPI and/or conda-forge | [Pending] | Pending confirmation of `arepytools` PyPI publication and simultaneous publication of `bps-common` and `bps-transcoder` |

---

### 2.8 Governance

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| GOV-01 | A `CONTRIBUTING.md` must document how to contribute (bugs, features, setup, standards, tests, DCO) | [To do] | Adapt the existing `CONTRIBUTING.md` (`BioPAL/doc/CONTRIBUTING.md`) to the BPS/FH context: verify the presence of DCO rules and code standards - to be validated at GV2 |
| GOV-02 | A `CODE_OF_CONDUCT.md` based on the Contributor Covenant must be present with a reporting channel | [To do] | Adapt the existing `CODE_OF_CONDUCT.md` (`BioPAL/doc/CODE_OF_CONDUCT.md`): verify the reporting email address and validate at GV2 |
| GOV-03 | A `SECURITY.md` must define the private reporting process (5-day acknowledgement, 15-day fix, embargo) | [To do] | Write `SECURITY.md` with response deadlines, private reporting channel (e.g. GitHub Security Advisories) and embargo policy |
| GOV-04 | A `MAINTAINERS.md` must list maintainers with their responsibilities | [To do] | Create `MAINTAINERS.md` listing maintainers, their areas of responsibility and maintainership rules |
| GOV-05 | GitHub templates must exist for issues and PRs | [To do] | Create `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/ISSUE_TEMPLATE/algorithm_proposal.md`, `.github/ISSUE_TEMPLATE/validation_request.md`, and `.github/PULL_REQUEST_TEMPLATE.md` (tier + scientific validation level V0–V3) |
| GOV-06 | At least two different organisations must be represented among the maintainers | [To do] | Identify and engage a maintainer from an organisation other than ARESYS, or document a formally signed waiver |
| GOV-07 | A `PUBLIC_MODE.md` document must define which processors are included in public mode | [To do] | Create `PUBLIC_MODE.md` listing included processors, features available in public mode and associated acceptance tests |
| GOV-08 | A `GOVERNANCE.md` must document the public decision process (roadmap, votes, releases) | [To do] | Adapt the existing `GOVERNANCE.md` (`BioPAL/doc/GOVERNANCE.md`) to the BPS/FH context: release cycle, maintainer management - to be validated at GV1 |
| GOV-09 | Standard GitHub labels must be configured on the public repository | [To do] | Configure labels on the GitHub repository: `good first issue`, `type:bug`, `type:enhancement`, `type:docs`, `type:algorithm`, `type:validation`, `tier:0`, `tier:1`, `tier:2`, `tier:3`, `validation:V1`, `validation:V2`, `validation:V3`, `needs-validation`, `security` |

---

### 2.9 XSD Schemas

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| XSD-01 | Embedded XSD schemas must be distributed under an MIT-compatible licence | [Blocked] | Confirm with ESA OSPO the distribution licence for `bio-aux-pp2_fh.xsd` and `bio-common-types.xsd` schemas (to be addressed at R1) |
| XSD-02 | Runtime access to XSD must use `importlib.resources` (no absolute path) | [To do] | After migration to src-layout, verify the code accesses XSD via `importlib.resources` and not via relative or absolute paths |
| XSD-03 | XSD files must carry SPDX and copyright headers | [To do] | Add SPDX and ESA/ARESYS copyright headers to each `.xsd` file (subject to confirmation of XSD-01 licence) |

---

### 2.10 Environment & Reproducibility

| # | Requirement | Status | Work to be done |
|---|-------------|--------|-----------------|
| ENV-01 | An `environment.yml` or `devcontainer.json` must allow the dev environment to be reproduced | [To do] | Create `environment.yml` (conda) or `devcontainer.json` (VS Code Dev Containers) with all development dependencies *(optional)* |
| ENV-02 | `GETTING_STARTED.md` must enable a non-expert to be operational in under one hour | [To do] | Adapt and test the existing `GETTING_STARTED.md` (`BioPAL/doc/GETTING_STARTED.md`) with someone external to the team - included in DOC-06 |
| ENV-03 | Dependency updates must be automated and documented | [To do] | Included in CICD-09 (Dependabot) |
| ENV-04 | The repository must be archived on Zenodo with a permanent DOI referenced in `CITATION.cff` | [To do] | After the first public release: activate the Zenodo integration, trigger archiving and fill in the DOI in `CITATION.cff` |

---

## 3. Scope and Assumptions

### Scope

| Included | Excluded |
|----------|----------|
| `bps-l2b_fh_processor` (FH processor) as the **first deliverable** | Other BPS processors (l2b_fd, l2b_agb, l1, etc.) |
| BPS monorepo structure as **context** (tree, root docs) | Algorithmic refactoring / scientific improvement |
| BPS-level files required for FH compliance (CONTRIBUTING, CoC, etc.) | Performance optimisations |
| Publication on GitHub public + public Python index | Migration of ESA internal infrastructure |

### Working Assumptions

| Assumption | Status | Impact if invalid |
|------------|--------|-------------------|
| Licence decision: **MIT** (consistent with existing `LICENSE.txt`) | Agreed (only thing already present) | All LIC-* work to redo |
| Hosting: **GitHub public** (GitHub Actions for CI) | To confirm at R0 | All CICD-* workflows to adapt |
| `bps-common` and `bps-transcoder` will be published **simultaneously** with FH | To confirm | Blocks any third-party installation of FH |
| `arepytools`: PyPI registration in progress (ARESYS confirmed) - publication date and licence to be confirmed before MS1 | **Pending - to be tracked** | See §8 Risk R1 |
| ESA XSD schemas can be distributed under an MIT-compatible licence | To confirm at R1 | XSD-01 unsatisfiable - distribution impossible |
| Real reference data (TDS) is available for a public CI | Not available for May 2026 | Tier 2 CI (scientific regression) deferred to the next phase; Tier 0/1 CI uses embedded synthetic stub data |

---

## 4. Task List by Category

> **Open Science — `[A]` automation (HTML):** In [`OSS_PROJECT_PLAN_FH.html`](OSS_PROJECT_PLAN_FH.html), tasks that build or feed **GitHub Actions** and **PR merge gates** are listed **first** within each category; the **`[A]`** badge appears in the **#** column beside those task ids (no row background). Other rows show the id only. The five Open Science business scenarios assume **green CI** on pull requests before merge; these tasks are the plan-side prerequisites. Narrative: [`OPEN_SCIENCE_SCENARIOS_SCHEMA.md`](docs_assets/OPEN_SCIENCE_SCENARIOS_SCHEMA.md); diagrams: [`OSS_PROJECT_PLAN_FH_BRIEF.html`](OSS_PROJECT_PLAN_FH_BRIEF.html) ch. 5.

---

### Category A - Code / Packaging

| # | Task | Dependency |
|---|------|------------|
| A1 | **Remove legacy package tree:** Move the package from root `bps/l2b_fh_processor/` to `src/bps/l2b_fh_processor/`, set packaging to use `src` as the package root (`where = src` / `package_dir` in `setup.cfg` or `pyproject.toml`), and fix `MANIFEST.in`, XSD bundling, and any paths that still assume the old tree. Delete root `bps/` only after local `pip install -e .`, imports, and tests succeed without it. **Why:** One src-layout avoids duplicate trees that break packaging and reviews. **Done:** No top-level `bps/`; local install, imports, and tests pass.    | Local install + tests pass    |
| A7 | **Enable trusted publishing to PyPI:** In `.github/workflows/release.yml`, enable the block that uses GitHub–PyPI trusted publishing (OpenID Connect) so wheels upload without long-lived API tokens on maintainers’ laptops. **Why:** Reduces secret leakage; matches current PyPI guidance. **Done:** Configuration matches the PyPI project’s trusted-publisher settings; release path tested with admins.    | PyPI account + permissions    |
| A8 | **Load XSD from installed package:** Ensure code reads schema files via Python `importlib.resources` (or equivalent) from inside the installed package namespace, not hard-coded paths that only work in a git clone. **Why:** Wheels do not preserve repository directory layout; validation must still find XSD after `pip install`. **Done:** Review and tests show schemas load from the installed package.    | src-layout finalised    |
| A10 | **Scientific Breakpoint (pilot):** Maintain a registry of Forest Height pipeline stages; read per-stage flags from YAML so operators can optionally write intermediate scientific artefacts (intermediate rasters, diagnostics, etc.) for debugging and deeper validation; default is off to limit disk and runtime. Implement hooks in code that honour those flags. **Why:** Supports transparent science and future validation without always dumping large intermediates. **Done:** Config drives behaviour; toggling flags changes outputs predictably. Longer narrative design may remain in the plan annex but is not required to use the feature.    | src-layout stabilised    |
| A11 | **Container image for reproducible runs:** Add a `Dockerfile` (aligned with `.devcontainer` / `environment.yml` from task A9 where practical) that installs the FH processor and declared dependencies for a minimal runnable image; document `docker build` / `docker run` in the README and point to the public registry from task E8 once publishing exists. **Why:** Same reproducibility story as conda/devcontainer without making the container the only install path—PyPI/conda stay primary for open science. **Done:** Image builds from a clean context; README states purpose and pull instructions when E8 is live.    | A9    |
| A2 | **Verify editable install from monorepo root:** From the BioPAL repository root, run `pip install -e .` for the Forest Height processor package; confirm imports work and XML schema (XSD) files inside the built wheel or sdist are found at runtime—not only when running from a raw checkout. **Why:** Users install artefacts; paths must work after `pip install`, not only for developers. **Done:** Check matches what CI asserts for install.    | GitHub monorepo available    |
| A3 | **Public URL in conda recipe:** In `recipe/meta.yaml`, set the source to the HTTPS URL of the GitHub Release source tarball for `bps-l2b_fh_processor` and remove any `file://` path. **Why:** Public conda builds must fetch sources from the network; local paths break automation and reviewers. **Done:** Recipe builds from the URL alone.    | First tagged release    |
| A4 | **Pin sdist checksum:** Compute SHA-256 of the published sdist and record it in `recipe/meta.yaml` where conda verifies downloads. **Why:** Ensures every build uses the exact same bytes. **Done:** Checksum matches the release artefact.    | Release build available    |
| A5 | **Co-release library dependencies:** Publish `bps-common` and `bps-transcoder` on the same public index (PyPI or conda-forge) as the FH processor, with version or tag alignment agreed at the launch meeting. **Why:** FH declares those libraries; if they are missing or wrong-version, `pip install` fails for external users. **Done:** Installing FH pulls compatible published versions from the chosen index.    | Index decision (R0)    |
| A6 | **Close the arepytools dependency:** `arepytools` is an ARESYS support library the stack may need. After the launch meeting records a decision, either depend on it normally from PyPI in `pyproject.toml` under an acceptable open licence, or implement the chosen fallback (compatibility shim or documented private install path). Record the final story in `CREDITS.md`. **Why:** Unpublished or incompatible dependencies block open installation and legal sign-off. **Done:** Declared dependencies match install instructions and CI.    | R0 decision    |
| A9 | **Reproducible dev environment:** Add `environment.yml` (Conda) and/or `.devcontainer/devcontainer.json` listing Python version, linters, test runner, and doc tools so a new contributor can create the environment in one documented command. **Why:** Cuts onboarding time and avoids undocumented local setups. **Done:** Fresh environment runs tests and builds docs per README.    | -    |




---

### Category B - Documentation

| # | Task | Dependency |
|---|------|------------|
| B4 | **Documentation build and links:** Run Sphinx locally (`sphinx-build`) and ensure the CI documentation job’s link-check passes with zero broken internal or external links. **Why:** Published docs must not point readers to dead URLs. **Done:** Local and CI linkcheck green.    | src-layout finalised    |
| B1 | **Product format documentation:** Fill `docs/product_definitions/` with descriptions an external reviewer can approve: L2b Forest Height and Terrain Forest Height **NetCDF** outputs (dimensions, variables, naming), and how auxiliary AUX PP2 FH inputs relate to the XML schema. **Why:** Mission stakeholders must agree what the open package claims about products. **Done:** Text is consistent and ready for formal technical review.    | ESA format validation    |
| B2 | **Schema provenance:** In `BPS/xsd/biomass-xsd/README.md`, document origin (supplier, version), which BIOMASS products the XSD files support, and the licence under which they may be redistributed in the open repository. **Why:** Legal and technical traceability for every shipped schema file. **Done:** README matches the agreed redistribution terms.    | XSD licence confirmation (R1)    |
| B3 | **AUX PP2 FH user example:** Expand `docs/user_guide/aux_pp2_fh.md` with a field-by-field annotated example AUX PP2 FH file using only non-sensitive dummy values. **Why:** Users must configure auxiliary inputs correctly without publishing classified examples. **Done:** Example validates against the public XSD where applicable.    | ESA validation (data sensitivity)    |
| B5 | **Governance text for this programme:** Update root `GOVERNANCE.md` so maintainer roles, escalation paths, decision levels (small fixes vs algorithmic change), and meeting cadence match the Forest Height open-source effort, not only generic BioPAL wording. Workshop participants in the two governance validation meetings review and approve the changes. **Why:** New contributors read governance first; it must match reality. **Done:** Merged text reflects workshop outcomes.    | Meetings GV1, GV2    |
| B6 | **Where to talk to the project:** Update `BioPAL/doc/COMMUNICATION.md` (or the merged canonical copy) with the real public channels: bug tracker, discussion forum, mailing lists, security reporting path, and expected response etiquette for BPS/FH. **Why:** Users need one clear map of how to participate safely. **Done:** Document matches live GitHub settings.    | GitHub repository created    |
| B7 | **Tutorial notebook:** Add `notebooks/tutorials/` content that walks through a minimal Forest Height workflow on synthetic or public-safe inputs with explanatory markdown cells. **Why:** Lowers the barrier for scientists evaluating the code. **Done:** Notebook runs top-to-bottom from a clean environment with documented prerequisites.    | Public data available    |
| B8 | **Validation case-study notebooks:** Add `notebooks/validation_case_studies/` notebooks that demonstrate full validation workflows when real or cleared data is available. **Why:** Shows end-to-end scientific credibility to external reviewers. **Done:** Notebooks documented; may ship after public release if data policy delays inputs.    | Real data available (post-MS4)    |
| B9 | **Operator guide for Scientific Breakpoint:** In user-facing documentation, explain that intermediate scientific outputs are **off by default**, how to enable them, expected disk and runtime impact, and how that relates to light vs heavy validation checks (levels V0–V3: smoke through full scientific regression). **Why:** Prevents operators from filling disks or slowing runs by accident. **Done:** Published alongside the pilot implementation; no annex read required to operate the flags.    | A10 draft    |




---

### Category C - Open Source Governance

| # | Task | Dependency |
|---|------|------------|
| C1 | **Protect the default branch:** On `https://github.com/BioPAL/BPS`, turn on branch protection for the main branch: require pull requests, at least one approving review, disallow force-push, and use squash merge if that is the team convention. **Why:** Once the repo is public, unreviewed direct pushes are a security and quality risk. **Done:** GitHub settings match the agreed policy and are active before wide announcement.    | ESA agreement (R0)    |
| C2 | **Diversify maintainers or document waiver:** Either add a named co-maintainer from an organisation other than the primary contractor and list them in `MAINTAINERS.md`, or add a signed, dated waiver in that file explaining why a single-organisation maintainer list is accepted and how bus-factor risk is mitigated. **Why:** Open-source norms expect shared stewardship; exceptions must be explicit. **Done:** File reflects one of the two paths and is reviewed before release.    | Meeting R3    |
| C3 | **Apply workshop decisions to policy files:** After the governance and contribution validation meetings, merge agreed edits into the existing files (`GOVERNANCE.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `COMMUNICATION.md`, `GETTING_STARTED.md`, `CODE_STANDARDS.md`, `ARCHITECTURE.md`) so branching, review tiers, and directory layout describe BPS/FH as shipped—without rewriting from scratch. **Why:** The repo root must not contradict how work actually happens. **Done:** Pull requests merged; workshop exit criteria satisfied.    | Meetings GV1, GV2    |
| C4 | **One communication source of truth:** Reconcile `COMMUNICATION.md` with the live public repository URLs, issue templates, and support expectations (same intent as task B6—avoid two conflicting descriptions). **Why:** Contributors should not see different instructions in two places. **Done:** Single canonical path agreed with the B6 owner.    | C1    |
| C5 | **Standard GitHub labels:** Create labels such as `good first issue`, `bug`, `enhancement`, `tier-0`, `tier-1`, `tier-2`, `security`, `docs` with short descriptions so triage is consistent. **Why:** Labels signal severity and help new contributors find suitable work. **Done:** Label set exists on the public repo.    | C1    |
| C6 | **Label starter issues:** Mark an initial batch of issues with `good first issue` where scope is small (documentation typos, isolated tests, developer-experience fixes). **Why:** Improves first-time contribution success rate. **Done:** Several open issues carry the label.    | C1    |
| C7 | **Community health metrics:** Document which metrics the project tracks (e.g. contributor count, median time to first maintainer response, open vs closed issues) and how often maintainers review them. **Why:** Supports transparency after public release. **Done:** Short section merged to an agreed doc post-milestone.    | Post-MS4    |




---

### Category D - Licences / Legal

| # | Task | Dependency |
|---|------|------------|
| D3 | **REUSE lint clean tree-wide:** Run the FSFE REUSE tool (`reuse lint`) on the entire repository and fix every reported issue (missing SPDX tags, wrong licence files, copyright lines) until the command exits with no errors. **Why:** Provides machine-checkable open-source compliance for every path. **Done:** Local and CI runs report zero REUSE violations.    | src-layout finalised    |
| D4 | **SPDX headers on non-Python files:** Add SPDX licence identifiers and copyright notices to XSD and other configuration files flagged by REUSE. **Why:** Python-only compliance is insufficient when schemas ship to users. **Done:** REUSE no longer reports those paths.    | D3    |
| D8 | **Developer Certificate of Origin:** Ensure the default-branch history satisfies the DCO rule enforced in GitHub Actions (each commit has sign-off, or exceptions are documented under a written process). **Why:** Proves contributors grant licence to their patches. **Done:** DCO workflow green; any history rewrite exceptions noted for auditors.    | C1    |
| D1 | **arepytools licence and availability:** Confirm when `arepytools` will appear on PyPI, under which open-source licence, and whether the Forest Height processor may declare it as a normal `install_requires` entry in `pyproject.toml`. If publication slips, record the fallback chosen at the launch meeting (e.g. optional shim or install-from-private instructions) in both `pyproject.toml` and `CREDITS.md`. **Why:** Uncertain dependencies block legal clearance and user installs. **Done:** Declared dependencies and docs match the real install path.    | Meeting R0    |
| D2 | **XSD redistribution permission:** Obtain written agreement from the mission technical authority that the files `bio-aux-pp2_fh.xsd` and `bio-common-types.xsd` may be distributed inside the public GitHub repository under the project’s chosen licence. **Why:** XML schemas are mission artefacts; shipping them without permission creates legal exposure. **Done:** Decision recorded in licensing documentation and the XSD README.    | Meeting R1    |
| D5 | **Ship a real SBOM:** Produce a Software Bill of Materials as SPDX **or** CycloneDX JSON listing direct dependencies and agreed transitive components; commit the file or attach it as a release artefact from CI—not only YAML that might generate an SBOM later. **Why:** Security and licence audits require an actual inventory file. **Done:** File matches resolved dependencies for a tagged build.    | All public dependencies    |
| D6 | **OSPO review:** Submit the SBOM to ESA’s Open Source Programme Office as part of the formal software licence audit (review of third-party components for allowed use and attribution). **Why:** Agency gate before declaring the release compliant. **Done:** Feedback addressed or written approval stored with release records.    | D5    |
| D7 | **Credits match reality:** Update `CREDITS.md` so every significant component, including `arepytools` and documentation bundles, lists the correct licence and note as shipped. **Why:** Users and auditors rely on a single attribution file. **Done:** File aligns with SBOM and dependency declarations.    | D1    |
| D9 | **Zenodo archive and citation:** After the first public GitHub release, create a Zenodo record for the same source snapshot, copy the issued DOI into `CITATION.cff`, and verify metadata (title, version, authors). **Why:** Gives researchers a stable citeable artefact alongside the moving Git tag. **Done:** DOI resolves and matches the release.    | First public release    |




---

### Category E - CI/CD Infrastructure

| # | Task | Dependency |
|---|------|------------|
| E1 | **Green Tier 0 pipeline on GitHub:** Land the open-source work on the `BioPAL/BPS` default branch and confirm every **Tier 0** job in GitHub Actions (`ci.yml`) succeeds on the server—linting, REUSE, security scanners, unit tests, documentation build, and any other “every push” checks configured for this repo. **Why:** Tier 0 is the always-on quality gate; a red default branch blocks trust and releases. **Done:** Latest default-branch workflow run is all green.    | C1, A5, A6    |
| E2 | **Dry-run release automation:** Push a non-production tag such as `bps-l2b_fh_processor-4.4.0-rc1` and verify `.github/workflows/release.yml` builds sdist/wheel, runs release checks, and completes without manual fixes. **Why:** Surfaces packaging bugs before the real release tag. **Done:** Workflow log archived; defects filed or fixed.    | E1    |
| E3 | **REUSE in CI:** After the tree passes `reuse lint` locally (task D3), confirm the CI job that runs the same check stays green on every push. **Why:** Prevents licence metadata from regressing. **Done:** Job green on default branch.    | D3    |
| E4 | **Docs job in CI:** Confirm the CI job that builds Sphinx documentation and runs linkcheck passes on GitHub runners using the same sources validated locally (task B4). **Why:** Catches doc breakages that only appear in clean environments. **Done:** Job green.    | B4    |
| E5 | **Tier 2 scientific regression workflow:** When real or cleared mission-grade test data and golden reference outputs exist, add a GitHub Actions workflow that runs **Tier 2** checks—compare new processor outputs to stored golden results and fail on numerical or structural divergence beyond agreed tolerance. **Why:** Unit tests alone do not catch scientific regressions. **Done:** Workflow merged; can remain skipped or manual until data arrives if policy requires.    | Post-MS4, real data available    |
| E6 | **Human-readable Tier 2 report:** Ensure the Tier 2 workflow publishes an HTML summary (tables, diff highlights, links to artefacts) so scientists can review failures without reading raw logs only. **Why:** Speeds triage when golden comparisons fail. **Done:** Report downloadable or browsable from CI output.    | E5    |
| E7 | **Notify on CI failure:** Configure **email** (e.g. GitHub notifications to a team alias, mailing list, or on-call rotation inbox) so failed workflows on the default branch alert the maintainer list. **Why:** Reduces time-to-fix for broken public CI. **Done:** Test notification received from a deliberate or sandbox failure.    | Team agreement    |
| E8 | **CI: build and publish container image:** Add a GitHub Actions workflow that builds the `Dockerfile` (task A11), tags the image with the git SHA (and release tags when applicable), and pushes to a **public** registry (e.g. GitHub Container Registry, `ghcr.io`) so external users and reviewers can pull the same artefact CI used. If agency policy requires a corporate hub, mirror or additionally publish via an approved path (e.g. JFrog Artifactory) **without replacing** the public image for open science. **Why:** Automates reproducible environments and links image provenance to the branch. **Done:** Default-branch workflow publishes a tagged image; README documents pull/run.    | A11, E1    |
| E9 | **CI: Xray on image and SonarQube gate:** After the image build (task E8), run **JFrog Xray** (or the programme-approved equivalent) against the **built image** for vulnerabilities and licence policy. In the **same pipeline**, run **SonarQube** analysis on the **repository** (standard SonarQube applies to source; keep it in one workflow so image + code quality gates align with merge policy). **Why:** Surfaces layer and dependency risk beyond application-only linters; ties security and quality to the artefact CI ships. **Done:** CI fails or warns per agreed thresholds; maintainer dashboard links recorded.    | E8, E1    |




---

### Category F - Communication / Adoption

| # | Task | Dependency |
|---|------|------------|
| F1 | **Package metadata links:** In `setup.cfg`, fill `project_urls` (Homepage, Documentation, Repository, Issue tracker, Changelog) with the final public HTTPS URLs users will click from PyPI. **Why:** Broken links from the package index damage credibility and support load. **Done:** Each URL returns 200 and points to the intended destination.    | C1    |
| F2 | **Publish to a package index:** Upload `bps-l2b_fh_processor` to PyPI and/or conda-forge per the index choice from the launch meeting, after sibling packages and Tier 0 CI are healthy. **Why:** Most users install via `pip`/`conda`, not only from Git clones. **Done:** Current version visible on the chosen index with correct metadata.    | A5, A6, E1    |
| F3 | **Announce the release:** After formal acceptance of the release milestone (MS4), publish a short news item on `biomass-disc.info`, announce on the ESA BIOMASS community mailing list, and post to at least one additional science-facing channel (user mailing list or workshop announcement). **Why:** Informs the community that the software is available under open terms. **Done:** Links or copies of announcements archived for the record.    | MS4 reached    |
| F4 | **Public Q&A channel:** Enable GitHub Discussions (or agree and document another public forum) and add a pinned welcome thread explaining how to ask questions vs file bugs. **Why:** Separates general support from the issue tracker. **Done:** Feature on; README links to it.    | C1    |




---

### Category G - Quality / Tests

| # | Task | Dependency |
|---|------|------------|
| G1 | **Integration tests without arepytools:** Add tests under `tests/integration/` that drive parsing and thin pipeline boundaries using synthetic XML from `tests/fixtures/` and **do not** import `arepytools`, so CI remains meaningful if that library is optional or delayed. **Why:** Avoids a single third-party package blocking all integration coverage. **Done:** Tests pass on default branch under the agreed dependency set.    | A6    |
| G2 | **Stub inputs for fast CI:** Commit small Job Order and AUX PP2 FH XML files with fake but schema-shaped content under `tests/fixtures/` for Tier 0/1 automated runs without real mission data. **Why:** Real test-dataset (TDS) data is often unavailable early; stubs still exercise I/O and validation. **Done:** Fixtures referenced by unit and integration tests.    | -    |
| G4 | **Coverage gate:** Ensure measured Python coverage in the Tier 0 CI job meets or exceeds the project threshold (e.g. 60% lines or branches as configured). **Why:** Prevents large untested refactors before release. **Done:** CI coverage report shows compliance.    | E1    |
| G5 | **End-to-end Tier 2 validation job:** Implement or complete the automated workflow that runs scientific regression against golden outputs and emits the HTML report described in tasks E5–E6. **Why:** Single umbrella task for “regression plus report” from a quality perspective. **Done:** Workflow and report validated on sample or real data per programme rules.    | Post-MS4, real data available    |
| G6 | **Explain the fixtures:** Maintain `tests/fixtures/README.md` describing each stub file’s format, fake field meanings, and which tests consume it. **Why:** Prevents accidental deletion or misuse that would break CI silently. **Done:** README matches files on disk.    | G2    |
| G8 | **CI exercises Scientific Breakpoint:** Add a job that runs at least one Forest Height pipeline stage on stub data with intermediate-output mode enabled and asserts the extra artefacts appear where the YAML config says they should. **Why:** Proves the optional diagnostic path works in automation, not only on a developer laptop. **Done:** Job passes on default branch alongside other Tier 0 checks.    | A10, G2    |
| G3 | **Plan for real TDS and golden outputs:** Write a short design note describing how real reference data could be sourced, cleared for public use (if ever), and how **Tier 2** golden-reference baselines would be captured and updated—execution deferred until after public release when policy allows. **Why:** Sets expectations; avoids claiming Tier 2 exists before data does. **Done:** Document merged where the programme stores technical plans.    | Post-MS4, real data available    |
| G7 | **Example validation reports:** For each template in `validation/reports_templates/`, add a filled anonymised example (fake run ID, metrics, pass/fail wording) covering the intent of validation levels V0 (smoke) through V3 (full scientific check). **Why:** Aligns reviewers and authors on expected report structure. **Done:** Examples live beside templates.    | G5    |




---

## 5. Roles and Responsibilities (RACI)

> Fill **R/A/C/I** in the HTML plan (text fields replace *TBD* / *To be assigned* / *To be decided*). Legend: **R** = Responsible | **A** = Accountable | **C** = Consulted | **I** = Informed. **Scientific Lead** is the named owner for scientific quality (validation, baselines, algorithmic changes); map to **ModuleExpert** in `GOVERNANCE.md` where that role exists.

### People to be assigned per role

Named **people** for each role are still tracked with **Who (tracker)** on task tables and in meeting minutes; this table fixes **organisation** and **scope of duty** for the RACI columns.

| Role | Organisation | Area of responsibility |
|------|-------------|----------------------|
| Technical Lead | *TBD* | Delivery of the FH processor open-source package: code, packaging, src-layout, CI/CD integration, engineering coordination with the monorepo (`BioPAL/BPS`). |
| Scientific Lead | *TBD* | Scientific quality for FH: validation levels (V0–V3), regression / golden baselines, algorithmic changes, [Scientific Breakpoint](#annex-scientific-breakpoint-forest-height-pilot) (Annex in this document); aligns with **ModuleExpert** in `GOVERNANCE.md`. ESA TO consulted on mission product fit. |
| Technical Officer | *TBD* | Mission and product technical authority: requirements fit, acceptance, product definitions (L2b FH/TFH), technical risk and sign-off alignment. |
| Open Source Office | *TBD* | Agency open-source policy: publication approval, mixed-licence rules, security/disclosure expectations, SWLA process with industry partners. |
| External Maintainer | *TBD* | Independent maintainer outside ARESYS: shared review/merge/release responsibility and long-term sustainability per governance (goal ≥2 orgs in `MAINTAINERS.md`; target identification from R3). |

### Responsibility matrix

> **Draft defaults** for the matrix below reflect a typical industrial contractor + agency split; **organisation** in the table above is *TBD* until filled in HTML. Confirm or edit at the discussion meeting and R0. In [`OSS_PROJECT_PLAN_FH.html`](OSS_PROJECT_PLAN_FH.html), each RACI cell is a **prefilled editable field** (saved in the browser like other plan inputs); combined letters such as **RA** mean one role is both responsible and accountable. The pipe table here is the same default letter set for reference.

Columns match **People to be assigned per role** (left to right): Technical Lead, Scientific Lead, Technical Officer, Open Source Office, External Maintainer. Enter **R**, **A**, **C**, or **I** per cell in the HTML build.

| Task domain | Technical Lead | Scientific Lead | Technical Officer | Open Source Office | External Maintainer |
|-------------|----------------|-----------------|-------------------|--------------------|--------------------|
| A - Code / Packaging | RA | C | C | I | C |
| B - User documentation | R | C | C | I | C |
| B - Product definitions | R | C | A | I | I |
| C - GitHub repository & labels | RA | I | C | C | C |
| C - Governance (structure) | R | C | C | A | C |
| C - 2nd maintainer | RA | I | C | C | C |
| D - `arepytools` PyPI publication + licence confirmation | RA | I | C | C | I |
| D - ESA XSD schema licence | R | C | A | C | I |
| D - REUSE / SBOM / CREDITS | R | I | I | A | I |
| D - Licence audit (SWLA) | C | I | C | A | I |
| E - CI/CD Tier 0 and 1 | RA | C | C | I | C |
| E - CI/CD Tier 2 | R | RA | C | I | C |
| F - GitHub publication | R | I | C | A | C |
| F - Public announcement | R | C | A | C | I |
| G - Unit / integration tests | RA | C | C | I | C |
| G - Test data / golden baseline | R | RA | C | I | C |
| G - Scientific validation | C | RA | C | C | C |

---

## 6. Meetings and Governance Workshops

### Overview

Chronological flow (Mar–May 2026). For a **styled vertical timeline** (CSS, works offline and in print), open [OSS_PROJECT_PLAN_FH.html#overview](OSS_PROJECT_PLAN_FH.html#overview).

```mermaid
flowchart TD
  step_disc["Discussion meeting (27 Mar 2026)<br/>Owners, Do it?, Priority agreed"] --> step_r0
  step_r0["R0 Launch (6–7 Apr 2026)<br/>Blocking decisions agreed"] --> step_r1
  step_r1["R1 Licences review (14 Apr)<br/>MS1 validated (17 Apr)"] --> step_gv1
  step_gv1["GV1 Governance validation (15 Apr)<br/>Governance model agreed"] --> step_r2
  step_r2["R2 Technical CI/CD (22 Apr)<br/>MS2 validated (24 Apr)"] --> step_gv2
  step_gv2["GV2 Contribution process (23 Apr)<br/>Standards and processes agreed"] --> step_r3
  step_r3["R3 Docs and governance (29 Apr)<br/>MS3 validated (2 May)"] --> step_r4
  step_r4["R4 Acceptance (6 May)<br/>MS4 sign-off (8 May)"] --> step_buf
  step_buf["ESA buffer (9–15 May)<br/>Agency review window (10 wd)"]
```

**Plain sequence (if Mermaid is not rendered):** (1) Discussion 27 Mar → task owners and meeting triage (Who, Do it?, Priority). (2) R0 6–7 Apr → blocking decisions. (3) R1 14 Apr → MS1 17 Apr. (4) GV1 15 Apr → governance model. (5) R2 22 Apr → MS2 24 Apr. (6) GV2 23 Apr → contribution standards. (7) R3 29 Apr → MS3 2 May. (8) R4 6 May → MS4 8 May. (9) ESA buffer 9–15 May.

---

### §6.2 - Governance Document Validation Meetings

> The documents below **already exist** (at the project root or in `BioPAL/doc/`). None need to be produced from scratch.
>
> **GV1 scope:**
> - `GOVERNANCE.md` - Governance structure, roles, decision process (Tier 0-3), meeting cadence
>
> **GV2 scope:**
> - `CONTRIBUTING.md` + `CONTRIBUTING_GUIDE.md` - Contribution process, Git workflow, MR templates
> - `CODE_STANDARDS.md` - Naming conventions, formatting, type hints, test standards
> - `ARCHITECTURE.md` - Repository structure, module interfaces, development patterns
> - `CODE_OF_CONDUCT.md` - Contributor Covenant Code of Conduct
> - `COMMUNICATION.md` - Communication channels, GitHub Discussions, mailing list
> - `GETTING_STARTED.md` - Onboarding guide for new developers
> - `docs/open_science/scientific_validation_levels.md` - scientific validation levels V0–V3 (what is required, artifacts, before-merge vs before-release gates)
> - `docs/open_science/algorithm_submission.md` - algorithm proposal workflow (issue → proposal → PR → validation → decision)
> - `docs/open_science/workshops_and_timeline.md` - workshop cadence and decision outputs (not-too-restrictive timelines)
> - `.github/ISSUE_TEMPLATE/algorithm_proposal.md`, `.github/ISSUE_TEMPLATE/validation_request.md`, `.github/PULL_REQUEST_TEMPLATE.md` - issue/PR templates reflecting tiers and validation levels
> - `conf.py`, `api.rst`, `index.rst`, `overview.rst`, `tutorials.rst` - Existing Sphinx configuration and structure
>
> The objective of these two meetings is to **collectively decide** on the applicability of each document to the BPS/FH project, and to list only the adaptations needed before publication.

**Workshop facilitation (GV1/GV2):** A French-language question bank and fill-in HTML tables (decision synthesis, tier matrix, roles, closure checklist aligned with GV1/GV2 exit criteria) are in [`GOVERNANCE_ATELIER_QUESTIONS_TABLEAUX_FH.html`](GOVERNANCE_ATELIER_QUESTIONS_TABLEAUX_FH.html). Use it with [`WORKSHOP_GOVERNANCE_FH_90MIN.html`](WORKSHOP_GOVERNANCE_FH_90MIN.html) for a single 90-minute combined session.

---

#### GV1 - Governance Model Validation

**Objective:** Walk through `GOVERNANCE.md` together, validate the roles, the tiered decision process and the meeting cadence.

**Participants:** *To be assigned*  
**Duration:** 1h30 | **Format:** Video conference  
**Timing:** 15 April 2026 (after R1)

| Duration | Agenda item | Reference document |
|----------|-------------|-------------------|
| 20 min | Validation of governance structure: roles (ESA, Open Science Lead, Core Maintainers, Industrial Partners, Contributors) - are they suited to the BPS/FH context? | `GOVERNANCE.md` §Roles |
| 25 min | Validation of the tiered decision process: Tier 0 (maintenance), Tier 1 (minor changes), Tier 2 (major algorithmic changes), Tier 3 (releases/policy) - timelines and approvals OK? | `GOVERNANCE.md` §Decision Tiers |
| 15 min | Code of Conduct validation: expected behaviours, reporting process, consequences | `GOVERNANCE.md` §Code of Conduct |
| 15 min | Validation of the proposed meeting cadence: bi-monthly technical meetings, quarterly governance meetings, quarterly community meetings | `GOVERNANCE.md` §Meetings |
| 15 min | Identification of necessary adaptations and next steps | |

**Exit criteria:**
- [ ] Roles validated or amendments listed
- [ ] Tiered decision process validated or amendments listed
- [ ] Code of Conduct validated
- [ ] Meeting cadence validated
- [ ] List of adaptations to integrate into `GOVERNANCE.md` before MS3

---

#### GV2 - Contribution Process and Technical Standards Validation

**Objective:** Walk through the existing documents (`BioPAL/doc/`) together, validate that their content suits all parties for the BPS/FH project, and identify any necessary adaptations.

> All documents below **already exist** in `BioPAL/doc/`. The objective is to collectively decide on their applicability, not to rewrite them.

**Participants:** *To be assigned*  
**Duration:** 1h30 | **Format:** Video conference with screen sharing  
**Timing:** 23 April 2026 (after R2)

| Duration | Agenda item | Reference document |
|----------|-------------|-------------------|
| 15 min | Contribution process validation: environment setup, branch workflow, MR/PR submission, responding to reviews | `CONTRIBUTING.md` |
| 15 min | Code standards validation: naming conventions, formatting (`black`, `ruff`), type hints, error handling | `CODE_STANDARDS.md` |
| 15 min | Repository architecture and structure validation: `src-layout`, directories `tests/`, `docs/`, `validation/`, `notebooks/` | `ARCHITECTURE.md` |
| 15 min | Code of Conduct validation: expected behaviours, reporting channel (email address to confirm) | `CODE_OF_CONDUCT.md` |
| 10 min | Communication channels validation: GitHub Discussions, mailing list, public tracker | `COMMUNICATION.md` |
| 10 min | Onboarding guide validation: is it sufficient for a non-expert to be operational in under one hour? | `GETTING_STARTED.md` |
| 15 min | Identification of all necessary adaptations before MS3 | |

**Exit criteria:**
- [ ] Contribution process (MR/PR) validated or amendments listed
- [ ] Code standards validated or amendments listed
- [ ] Repository structure validated
- [ ] Code of Conduct validated (reporting email address confirmed)
- [ ] Communication channels validated
- [ ] `GETTING_STARTED.md` deemed sufficient or improvement points listed
- [ ] Consolidated list of adaptations to make before MS3

---

### R0 - Launch Meeting

**Objective:** Align all stakeholders, activate blocking decisions and confirm the roles assigned at the 27 March meeting.

**Participants:** *To be assigned*  
**Duration:** 2 hours | **Format:** In-person or video conference  
**Timing:** 6-7 April 2026

| Duration | Agenda item |
|----------|-------------|
| 15 min | Presentation of the plan (`OSS_PROJECT_PLAN_FH.md`) and initial state of the repository |
| 20 min | **`arepytools` status update**: ARESYS to confirm PyPI publication timeline and licence of the standalone package; agree on fallback plan if delayed |
| 15 min | GitHub hosting confirmation (`BioPAL/BPS`) and branch protection settings |
| 15 min | MIT licence and DCO mechanism validation |
| 20 min | **Role confirmation**: roles assigned on Mar. 27 - any corrections |
| 15 min | MS1→MS4 calendar and R1→R4 dates confirmation |
| 15 min | Questions / identified blockers |

**Input documents:** `OSS_PROJECT_PLAN_FH.md`

**Exit criteria:**
- [ ] `arepytools` publication on PyPI + licence status recorded in writing (including the chosen fallback if delayed)
- [ ] RACI confirmed: §5 role organisation/area + matrix R/A/C/I filled in the HTML plan (Who tracker and fillable cells)
- [ ] MS1→MS4 calendar validated with actual dates
- [ ] GitHub repository name confirmed

---

### R1 - Licences & Legal Review

**Objective:** Validate legal compliance, lift legal blockers before MS1.

**Participants:** *To be assigned*  
**Duration:** 1h30 | **Format:** Video conference  
**Timing:** 14 April 2026

| Duration | Agenda item |
|----------|-------------|
| 20 min | Review of `LICENSING.md` and `CREDITS.md` |
| 20 min | `arepytools` status: R0 decision implemented? `CREDITS.md` updated? |
| 15 min | ESA XSD schema distribution licence |
| 15 min | REUSE audit: `reuse lint` results |
| 15 min | SBOM baseline: SPDX or CycloneDX format validation |
| 5 min | DCO check: verification on Git history |

**Input documents:** `LICENSING.md`, `CREDITS.md`, `NOTICE`, `reuse lint` results, SBOM baseline

**Exit criteria (go/no-go MS1):**
- [ ] `LICENSING.md` validated by ESA OSPO
- [ ] `arepytools` status resolved (or plan B documented)
- [ ] ESA XSD licence confirmed and documented
- [ ] `reuse lint` passes without error
- [ ] SBOM baseline accepted

---

### R2 - Technical CI/CD Review

**Objective:** Validate the green Tier 0 CI pipeline and the testing strategy with stub data.

**Participants:** *To be assigned*  
**Duration:** 1h30 | **Format:** Video conference with screen sharing  
**Timing:** 22 April 2026

| Duration | Agenda item |
|----------|-------------|
| 20 min | Tier 0 pipeline green demo on the public GitHub repository |
| 15 min | Pre-commit review (`black`, `ruff`, `mypy`, `reuse`) |
| 15 min | Unit and integration test strategy |
| 20 min | **Stub data validation**: chosen XML format, test case coverage (valid Job Order, invalid Job Order, minimal AUX PP2 FH), embedded in `tests/fixtures/` |
| 10 min | Tier 2 strategy: noting that real data is not available for May - confirm deferral to next phase |
| 10 min | Remaining CI/CD blockers |

**Input documents:** Link to public GitHub CI + `docs/developer_guide/testing.md` + stub data examples `tests/fixtures/`

**Exit criteria (go/no-go MS2):**
- [ ] Tier 0 pipeline green in public CI
- [ ] Pre-commit operational locally
- [ ] Stub data created in `tests/fixtures/` and documented in `tests/fixtures/README.md`
- [ ] Unit test coverage ≥ 60%

---

### R3 - Documentation & Governance Review

**Objective:** Validate the completeness of the documentation and governance artefacts.

**Participants:** *To be assigned*  
**Duration:** 2 hours | **Format:** Video conference  
**Timing:** 29 April 2026

| Duration | Agenda item |
|----------|-------------|
| 20 min | Review `README.md` and `docs/user_guide/` |
| 15 min | Review `docs/product_definitions/`: L2b FH/TFH formats |
| 15 min | Review `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` |
| 15 min | Review `GOVERNANCE.md` and `MAINTAINERS.md` |
| 15 min | **Identification of the 2nd maintainer** |
| 15 min | Simulated onboarding test: `GETTING_STARTED.md` |
| 5 min | MS4 actions: public smoke test, conda release |

**Input documents:** `README.md` + complete `docs/` + `GOVERNANCE.md` draft + `MAINTAINERS.md`

**Exit criteria (go/no-go MS3):**
- [ ] `README.md` complete with all functional badges
- [ ] `docs/` complete (user_guide, developer_guide, product_definitions, api)
- [ ] `GOVERNANCE.md` validated
- [ ] `MAINTAINERS.md` with ≥2 organisations or formal waiver
- [ ] `GETTING_STARTED.md` tested by a non-expert

---

### R4 - Release Candidate Acceptance (MS4)

**Objective:** Final formal review - sign off MS4 and authorise public release.

**Participants:** *To be assigned*  
**Duration:** 2 hours | **Format:** Formal video conference (minutes required)  
**Timing:** 6 May 2026

| Duration | Agenda item |
|----------|-------------|
| 20 min | Smoke test demo in a clean environment |
| 15 min | Final SBOM and `NOTICE` review |
| 15 min | `CHANGELOG.md` version 4.4.0 review |
| 15 min | Full Section 2 requirements check - 0 requirements in [To do] or [Blocked] status |
| 15 min | Installation test from conda recipe with public URL |
| 15 min | Zenodo archiving - DOI in `CITATION.cff` |
| 15 min | Deliberation and formal sign-off |
| 10 min | Post-MS4 actions: public announcement, next processors |

**Input documents:** Tagged RC + green CI Tier 0/1 + SBOM + REUSE report (`reuse lint`: 0 errors) + updated `OPEN_SOURCE_CHANGES.md`

**Exit criteria (MS4 sign-off):**
- [ ] Smoke test in clean environment passed (without private dependencies if decision D1 enacted)
- [ ] `reuse lint`: 0 errors
- [ ] CI Tier 0 pipeline green on public GitHub
- [ ] SBOM present in release artefacts
- [ ] `CHANGELOG.md` section `[4.4.0]` complete
- [ ] `NOTICE` up to date
- [ ] Zenodo DOI in `CITATION.cff`
- [ ] `MAINTAINERS.md` with ≥2 organisations (or signed waiver)
- [ ] All Section 2 requirements in [OK] status (or justified)
- [ ] R4 minutes signed by ESA TO and ESA OSPO

---

## 7. Timeline and Milestones

### Calendar

HTML build: **CSS Gantt** (no Mermaid — works offline and prints). Scale **24 Mar – 18 May 2026**; dates match the milestone table. Phase rows are **non-overlapping** slices (Licences → CI → Docs → RC → buffer) for readability; reviews and MS dates are exact. After MS4, a **first development meeting** is placed **after 13 May**, followed by an **Open Science scenario test** (walkthrough of the five scenario pipelines).

<div class="plan-fh-gantt" role="region" aria-label="Forest Height open-source plan timeline March to May 2026, including post-MS4 dev meeting and scenario test">
<p class="plan-fh-gantt-lead" id="plan-fh-gantt-caption"><strong>Interactive-style timeline</strong> — reviews (R), governance validation (GV), milestones (MS), ESA buffer, then <strong>1st dev meeting</strong> (after 13 May) and <strong>scenario test</strong>.</p>
<div class="plan-fh-gantt-scroll">
<div class="plan-fh-gantt-axis" aria-hidden="true">
<span class="plan-fh-gantt-tick" style="left:0%">24 Mar</span>
<span class="plan-fh-gantt-tick" style="left:14.55%">1 Apr</span>
<span class="plan-fh-gantt-tick" style="left:27.27%">8 Apr</span>
<span class="plan-fh-gantt-tick" style="left:40%">15 Apr</span>
<span class="plan-fh-gantt-tick" style="left:52.73%">22 Apr</span>
<span class="plan-fh-gantt-tick" style="left:65.45%">29 Apr</span>
<span class="plan-fh-gantt-tick" style="left:78.18%">6 May</span>
<span class="plan-fh-gantt-tick" style="left:90.91%">13 May</span>
<span class="plan-fh-gantt-tick" style="left:100%">18 May</span>
</div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">Discussion</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-bar plan-fh-gantt-bar--disc" style="left:5.45%; width:2.5%;" title="Discussion meeting — 27 Mar 2026"></span></div></div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">R0</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-bar plan-fh-gantt-bar--r0" style="left:23.64%; width:3.64%;" title="R0 Launch — 6–7 Apr 2026"></span></div></div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">R1 / GV1 / MS1</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-bar plan-fh-gantt-bar--review" style="left:38.18%; width:2.2%;" title="R1 — 14 Apr 2026"></span><span class="plan-fh-gantt-bar plan-fh-gantt-bar--gv" style="left:40%; width:2.2%;" title="GV1 — 15 Apr 2026"></span><span class="plan-fh-gantt-bar plan-fh-gantt-bar--ms" style="left:43.64%; width:2.2%;" title="MS1 — 17 Apr 2026"></span></div></div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">R2 / GV2 / MS2</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-bar plan-fh-gantt-bar--review" style="left:52.73%; width:2.2%;" title="R2 — 22 Apr 2026"></span><span class="plan-fh-gantt-bar plan-fh-gantt-bar--gv" style="left:54.55%; width:2.2%;" title="GV2 — 23 Apr 2026"></span><span class="plan-fh-gantt-bar plan-fh-gantt-bar--ms" style="left:56.36%; width:2.2%;" title="MS2 — 24 Apr 2026"></span></div></div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">R3 / MS3</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-bar plan-fh-gantt-bar--review" style="left:65.45%; width:2.2%;" title="R3 — 29 Apr 2026"></span><span class="plan-fh-gantt-bar plan-fh-gantt-bar--ms" style="left:70.91%; width:2.2%;" title="MS3 — 2 May 2026"></span></div></div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">R4 / MS4</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-bar plan-fh-gantt-bar--review" style="left:78.18%; width:2.2%;" title="R4 — 6 May 2026"></span><span class="plan-fh-gantt-bar plan-fh-gantt-bar--ms" style="left:81.82%; width:2.2%;" title="MS4 — 8 May 2026"></span></div></div>
<div class="plan-fh-gantt-row plan-fh-gantt-row--phase"><span class="plan-fh-gantt-label">Phase 1</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-phase" style="left:23.64%; width:21.82%;" title="Phase 1 — Licences &amp; REUSE (6–17 Apr)">Licences &amp; REUSE</span></div></div>
<div class="plan-fh-gantt-row plan-fh-gantt-row--phase"><span class="plan-fh-gantt-label">Phase 2</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-phase" style="left:45.45%; width:12.73%;" title="Phase 2 — CI/CD &amp; tests (18–24 Apr)">CI/CD &amp; tests</span></div></div>
<div class="plan-fh-gantt-row plan-fh-gantt-row--phase"><span class="plan-fh-gantt-label">Phase 3</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-phase" style="left:58.18%; width:14.55%;" title="Phase 3 — Docs &amp; governance (25 Apr – 2 May)">Docs &amp; governance</span></div></div>
<div class="plan-fh-gantt-row plan-fh-gantt-row--phase"><span class="plan-fh-gantt-label">Phase 4</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-phase" style="left:74.55%; width:9.09%;" title="Phase 4 — Release candidate (4–8 May)">Release candidate</span></div></div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">ESA buffer</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-phase plan-fh-gantt-phase--buffer" style="left:83.64%; width:12.73%;" title="ESA review buffer — 9–15 May 2026">10 wd buffer</span></div></div>
<div class="plan-fh-gantt-row"><span class="plan-fh-gantt-label">1st dev meeting</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-bar plan-fh-gantt-bar--devmtg" style="left:92.73%; width:2.2%;" title="First development meeting — 14 May 2026 (after 13 May)"></span></div></div>
<div class="plan-fh-gantt-row plan-fh-gantt-row--phase"><span class="plan-fh-gantt-label">Scenario test</span><div class="plan-fh-gantt-track"><span class="plan-fh-gantt-phase plan-fh-gantt-phase--scenario" style="left:94.55%; width:5.45%;" title="Open Science scenario test — 15–17 May 2026 (five pipelines)">Open Science</span></div></div>
</div>
<ul class="plan-fh-gantt-legend" aria-describedby="plan-fh-gantt-caption">
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--disc"></span> Discussion</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--r0"></span> R0</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--review"></span> R1–R4</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--gv"></span> GV1–GV2</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--ms"></span> MS1–MS4</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--phase"></span> Phase focus</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--buffer"></span> Buffer</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--devmtg"></span> 1st dev meeting</li>
<li><span class="plan-fh-gantt-swatch plan-fh-gantt-swatch--scenario"></span> Scenario test</li>
</ul>
</div>

### Milestone Table

| Milestone | Description | Status | Target date | Condition |
|-----------|-------------|--------|-------------|-----------|
| **Discussion meeting** | Nominal assignment via **Who (tracker)** on section 4 tasks and section 5 RACI (HTML) | To prepare | 27 Mar. 2026 | This document distributed beforehand |
| **R0** | Launch meeting - blocking decisions + role confirmation | To schedule | Apr. 6-7, 2026 | Mar. 27 meeting held |
| **MS1** | Licences & REUSE baseline complete | To start | Apr. 17, 2026 | `arepytools` PyPI publication + licence status confirmed (R0) |
| **R1** | Licences & legal review | To schedule | Apr. 14, 2026 | *To be assigned* |
| **GV1** | Governance model validation (`GOVERNANCE.md`) | To schedule | Apr. 15, 2026 | R1 held |
| **MS2** | Tier 0 CI green on `BioPAL/BPS` | To start | Apr. 24, 2026 | Repository settings configured (C1) |
| **R2** | Technical CI/CD review | To schedule | Apr. 22, 2026 | *To be assigned* |
| **GV2** | Contribution process and standards validation (`CONTRIBUTING.md`, `CODE_STANDARDS.md`, `ARCHITECTURE.md`) | To schedule | Apr. 23, 2026 | R2 held |
| **MS3** | Complete documentation + governance | To start | May 2, 2026 | MS2 partial + GV1 + GV2 |
| **R3** | Docs & governance review | To schedule | Apr. 29, 2026 | *To be assigned* |
| **MS4** | Public release candidate | To start | May 8, 2026 | MS1 + MS2 + MS3 |
| **R4** | Formal acceptance - sign-off | To schedule | May 6, 2026 | *To be assigned* |
| **Buffer** | ESA review (10 working days) | To plan | May 9-15, 2026 | R4 completed |
| **1st dev meeting** | First development meeting — Open Science process alignment with maintainers and ESA (not a formal R/GV gate) | To schedule | May 14, 2026 | Target **after 13 May**; MS4 signed off; may overlap ESA buffer window |
| **Scenario test** | Walkthrough / table-top of the five Open Science scenario pipelines (`docs_assets/open_science_scenarios/`) | To plan | May 15–17, 2026 | 1st dev meeting held |

### Critical Path

```
R0 ──► D1 (arepytools PyPI publication + licence confirmation)
           └──► MS1 (licences)
                     └──► MS4
                           └──► R4 (sign-off)

C1 (GitHub repository configured) ───────────────────────────► MS4
MS2 (green CI) ──────────────────────────────────────────────► MS4
MS3 (docs) ───────────────────────────────────────────────────► MS4
```

MS1, MS2, MS3 can progress **in parallel** once R0 is complete.

---

## 8. Risk Register

| ID | Risk | Prob. | Impact | Criticality | Mitigation plan | Owner |
|----|------|-------|--------|-------------|-----------------|-------|
| **R1** | `arepytools` PyPI publication delayed or licence incompatible - prevents any third-party installation | Medium | High | **IMPORTANT** | ARESYS has confirmed PyPI registration is in progress (most likely path). Track publication date and confirm open-source licence. Fallback: (b) abstraction layer in degraded mode; (c) documented private dependency. Status to be confirmed at R0. | *To be assigned* |
| **R2** | `bps-common`/`bps-transcoder` not published simultaneously - FH cannot be installed | Medium | Critical | **CRITICAL** | Plan the coordinated release of the 3 packages on the same tag and the same index. | *To be assigned* |
| **R3** | Real reference data (TDS) not available - Tier 2 CI impossible before MS4 | Certain | Low | **LOW** | Tier 0/1 CI uses synthetic stub data embedded in `tests/fixtures/` (no external dependency). Tier 2 CI is explicitly deferred to the next phase. | *To be assigned* |
| **R4** | ESA refuses publication of product formats - `docs/product_definitions/` unpublishable | Low | Important | **IMPORTANT** | Prepare a redacted version without classified parameters; confirm the publishable scope at R1. | *To be assigned* |
| **R5** | No external 2nd maintainer - single-organisation governance | Medium | Moderate | **IMPORTANT** | Formalise a waiver in `MAINTAINERS.md` and plan a call for contributions during the public announcement (F3). | *To be assigned* |
| **R6** | `arepytools` PyPI publication delayed beyond MS1 - schedule drift | Low | High | **IMPORTANT** | PyPI registration already initiated by ARESYS. Monitor status; if not published before MS1, apply option (c) documented private dependency by default to avoid blocking. | *To be assigned* |
| **R7** | Sensitive data leak in the public repository before publication | Low | Critical | **IMPORTANT** | `detect-secrets` in pre-commit + dedicated CI job + mandatory human review before the first public `git push`. | *To be assigned* |

---

## 9. Acceptance Criteria - Definition of Done per Milestone

### MS1 - Licences & REUSE baseline

- [ ] `reuse lint` passes without error on the entire repository
- [ ] `LICENSING.md` validated by ESA OSPO (`arepytools` PyPI publication + licence status reflected)
- [ ] `CREDITS.md` complete: all components listed with licence, copyright and provenance
- [ ] `NOTICE` up to date: ESA, ARESYS and third-party component attributions
- [ ] SBOM baseline produced in CycloneDX JSON format
- [ ] DCO applied to all commits (`dco.yml` workflow green)
- [ ] ESA XSD schema licence documented

### MS2 - Green Tier 0 CI

- [ ] Public GitHub repository created with protected branches and mandatory PR reviews
- [ ] Tier 0 CI pipeline green: REUSE + pre-commit + bandit + build + unit tests + docs
- [ ] Unit test coverage ≥ 60% measured in CI
- [ ] `pip install .` works from the monorepo root in CI
- [ ] `bps/` directory (flat layout) removed - only `src/` remains
- [ ] `setup.cfg` `project_urls` filled in with actual public URLs

### MS3 - Complete Documentation

- [ ] `README.md`: all badges green, functional TOC, all links verified
- [ ] `docs/user_guide/`: installation, CLI, job order, AUX PP2 FH complete
- [ ] `docs/developer_guide/`: architecture and test guide complete
- [ ] `docs/product_definitions/`: L2b FH/TFH formats validated by ESA TO
- [ ] Sphinx `sphinx-build` works; CI linkcheck passes
- [ ] `GOVERNANCE.md` written and validated
- [ ] `MAINTAINERS.md` with ≥2 organisations or formally signed waiver
- [ ] `GETTING_STARTED.md` tested by someone external to the development team

### MS4 - Release Candidate

- [ ] Tag `bps-l2b_fh_processor-4.4.0` created on GitHub
- [ ] `release.yml` pipeline green: sdist + wheel + final SBOM + GitHub Release created
- [ ] Smoke test in clean environment passed
- [ ] Tier 1 CI pipeline green (smoke + integration)
- [ ] `CHANGELOG.md` section `[4.4.0]` complete and compliant with Keep a Changelog
- [ ] `recipe/meta.yaml`: public source URL + SHA256 filled in
- [ ] Zenodo DOI in `CITATION.cff`
- [ ] All Section 2 requirements in [OK] status (or justified with ESA OSPO agreement)
- [ ] Written sign-off from ESA TO and ESA OSPO (R4 minutes)

---

## 10. Immediate Actions - Next Steps

In **`OSS_PROJECT_PLAN_FH.html`**, this section also has interactive **Do it?**, **Priority** (Low / Normal / High), and **Who** columns (saved in the browser).

| # | Action | Role | Deadline | Blocks |
|---|--------|------|----------|--------|
| 1 | **Distribute this document** to ARESYS Legal + ESA TO + ESA OSPO before the 27 March meeting | *To be assigned* | 24 Mar. 2026 | 27 March meeting |
| 2 | **27 March meeting**: confirm **Who (tracker)**, **Do it?**, and **Priority** per section 4 task (HTML) | *To be assigned* | 27 Mar. 2026 | All tasks |
| 3 | **Track `arepytools` PyPI publication**: confirm with ARESYS the expected publication date and the open-source licence of the standalone package; prepare fallback options in case of delay | *To be assigned* | 4 Apr. 2026 | D1, R0 |
| 4 | Contact ESA TO to confirm the XSD schema distribution licence | *To be assigned* | 7 Apr. 2026 | D2, XSD-01 |
| 5 | Configure branch protection settings on `https://github.com/BioPAL/BPS` (mandatory PR reviews, squash merge) | *To be assigned* | 10 Apr. 2026 | C1, E1 |
| 6 | Push the code to a `feat/oss-compliance` branch and verify the Tier 0 CI pipeline | *To be assigned* | 14 Apr. 2026 | E1 |
| 7 | Run `reuse lint` locally and fix all reported errors | *To be assigned* | 11 Apr. 2026 | D3, MS1 |
| 8 | Verify that `pip install -e .` works from the monorepo root with XSD copy | *To be assigned* | 11 Apr. 2026 | A2 |
| 9 | Contact ESA OSPO to initiate the SWLA process (`arepytools` + third-party dependencies) | *To be assigned* | 11 Apr. 2026 | D6 |
| 10 | Identify a candidate for the external 2nd maintainer role and submit the proposal at R3 | *To be assigned* | 25 Apr. 2026 | C2, GOV-06 |
| 11 | Migrate the code to src-layout and remove the old `bps/` directory | *To be assigned* | 14 Apr. 2026 | A1, A3, PY-03 |

---

## Annex - Documents to be produced under this plan

| Document | Role | Primary audience | Status |
|----------|------|-----------------|--------|
| `OSS_PROJECT_PLAN_FH.md` *(this file)* | Project plan - requirements, tasks, roles, meetings | Project lead, all stakeholders | [OK] Present |
| `LICENSING.md` | Formal licence decision and mixed-licence policy | Legal, contributors | [To do] To create |
| `CREDITS.md` | Inventory of all third-party components (SRF) | ESA OSPO, auditors | [To do] To create |
| `NOTICE` | ESA, ARESYS and third-party component attributions | Users, auditors | [To do] To create |
| `CITATION.cff` | Standard citation metadata | Scientific community | [To do] To create |
| `CONTRIBUTING.md` | Contribution guide | External contributors | [To do] Exists at project root - to adapt after GV2 |
| `CODE_OF_CONDUCT.md` | Contributor Covenant Code of Conduct | Community | [To do] Exists (`BioPAL/doc/CODE_OF_CONDUCT.md`) - to adapt after GV2 |
| `SECURITY.md` | Private vulnerability reporting process | Community, security team | [To do] To create |
| `MAINTAINERS.md` | List of maintainers and responsibilities | Community, ESA | [To do] To create |
| `GOVERNANCE.md` | Public decision process, release cycle | Community, ESA | [To do] Exists at project root - to adapt after GV1 |
| `PUBLIC_MODE.md` | Definition of the "public mode" scope | ESA, users | [To do] To create |
| `GETTING_STARTED.md` | Onboarding guide for new developers | External developers | [To do] Exists (`BioPAL/doc/GETTING_STARTED.md`) - to adapt after GV2 |
| `CHANGELOG.md` | Version history (Keep a Changelog) | Users, contributors | [To do] To create |
| `scientific_breakpoints.yaml` *(name TBD)* | Per-stage intermediate output toggles for Forest Height — [Annex - Scientific Breakpoint (Forest Height pilot)](#annex-scientific-breakpoint-forest-height-pilot) in this document | Developers, validation | [To do] To create |

---

*Document maintained by ARESYS S.r.l. - to be updated after each governance meeting.*  
*Next revision: after R0 (Apr. 6-7, 2026) — confirm **Who (tracker)** / RACI fields in the HTML plan and confirm dates.*

---

## Annex - Open Science process (schemas + cadence)

This annex complements the open-sourcing plan with an **Open Science contribution process**: how new algorithms are proposed, reviewed, validated, and accepted given limited resources.

**Alignment:** tier rules and MR-kind mapping match [GOVERNANCE.md](../../../GOVERNANCE.md) (Decision Tiers). Validation levels **V0–V3** match [docs/open_science/scientific_validation_levels.md](../../../docs/open_science/scientific_validation_levels.md).

### A1. Classification, inventaire et parcours distincts (Tier 0 ≠ Tier 1)

Tier **0** and Tier **1** do **not** follow the same path: Tier 0 has **no mandatory scientific reviewer** and **no ESA / Open Science** gate; Tier 1 requires **V1-level evidence** and **ModuleExpert + CoreMaintainer** approval. Tier **2** typically starts from an **Algorithm proposal** issue before heavy implementation.

**Entrées possibles (au choix du contributeur, sauf contraintes Tier 2/3) :**

- **Issue d’abord** (templates GitHub déjà prévus : bug, feature, *algorithm proposal*, *validation request*) : permet le **triage**, l’**orientation** (tier, faisabilité) et évite du travail inutile en PR. **Recommandé pour les nouveaux contributeurs** et pour toute idée encore floue.
- **PR directe** : acceptable pour des changements **petits et clairs** (surtout Tier 0, parfois Tier 1 si le périmètre et la validation V1 sont déjà évidents). Les mainteneurs peuvent demander de **revenir par une issue** si le périmètre ou le tier n’est pas clair.

#### A1.1 Inventaire — étapes, méthodes, acteurs, durée (TBD)

| Tier | Étape | Méthode / lieu | Acteur principal | Durée |
|------|--------|----------------|------------------|-------|
| **—** | *(Recommandé nouveau contributeur)* Ouvrir une **issue** (bug / feature / question) | `ISSUE_TEMPLATE` GitHub | Contributeur | TBD |
| **—** | Triage / orientation issue | Commentaires issue + labels | **CoreMaintainer** (± ModuleExpert si scientifique) | TBD |
| **0** | Ouvrir une PR *(avec ou sans issue amont)* | GitHub PR + template | Contributeur | TBD |
| **0** | CI automatique (V0) | GitHub Actions | CI | TBD |
| **0** | Revue code / conformité | Commentaires PR | **1 CoreMaintainer** | TBD |
| **0** | Merge | Branche protégée | CoreMaintainer | TBD |
| **1** | Ouvrir une **issue** *(recommandé si idée / périmètre à valider)* puis PR | Issue puis PR liée | Contributeur + **Maintainer triage** | TBD |
| **1** | Ouvrir une PR *(issue optionnelle si changement déjà cadré)* | GitHub PR + template | Contributeur | TBD |
| **1** | CI automatique (V0) | GitHub Actions | CI | TBD |
| **1** | Validation légère **V1** | Résumé métriques / fixtures dans la PR | Contributeur + relecture expert | TBD |
| **1** | Approbation scientifique | PR approved | **ScientificModuleExpert** | TBD |
| **1** | Approbation technique | PR approved | **CoreMaintainer** | TBD |
| **1** | Merge | Branche protégée | CoreMaintainer | TBD |
| **2** | Proposition d’algorithme | Issue `Algorithm proposal` | Contributeur | TBD |
| **2** | Triage + plan de validation | Issue + labels ; réunion clinic **optionnelle** | CoreMaintainers + ModuleExpert | TBD |
| **2** | Implémentation | PR liée à l’issue | Contributeur | TBD |
| **2** | CI (V0, V1 selon cas) | GitHub Actions | CI | TBD |
| **2** | Validation étendue **V3** | Issue `Validation request` + exécution | Mainteneurs / délégués | TBD |
| **2** | Revues + board | PR + **Tier2ReviewBoard** (cadence TBD) | ModuleExpert + OpenScienceLead + ESA rep + CoreMaintainer | TBD |
| **2** | Décision | Merge / experimental / defer / reject | Collège ci-dessus | TBD |
| **3** | Proposition politique / release | Issue gouvernance ou doc | ESA / Open Science Lead / maintainers | TBD |
| **3** | Réunion gouvernance | Meeting cadence TBD ou ad hoc | **ESA** (décision finale) + parties prenantes | TBD |
| **3** | Mise en œuvre | PR / release / communication | Selon décision | TBD |

#### A1.1a State and scenario diagrams (outside this plan)

**This plan HTML does not embed Mermaid.** Diagrams and long prose tables are maintained as separate assets in the same repository:

| Asset | Role |
|------|------|
| [docs_assets/OPEN_SCIENCE_SCENARIOS_MERMAID.html](docs_assets/OPEN_SCIENCE_SCENARIOS_MERMAID.html) | Bundled page: global state machine + five scenario zooms |
| [docs_assets/open_science_scenarios/open_science_scenarios_global_state.mmd](docs_assets/open_science_scenarios/open_science_scenarios_global_state.mmd) | Global machine (Mermaid source) |
| [docs_assets/open_science_master_state_en.mmd](docs_assets/open_science_master_state_en.mmd) | Master state diagram (English, Mermaid source) |
| [docs_assets/oss_open_science_master.html](docs_assets/oss_open_science_master.html) | Full master page: **embedded Mermaid** (chronological + referential) and expandable prose (tiers, A–E, waits, roles, V-table) |
| [docs_assets/OPEN_SCIENCE_SCENARIOS_SCHEMA.md](docs_assets/OPEN_SCIENCE_SCENARIOS_SCHEMA.md) | Five business scenarios (narrative) |

Regenerate the scenarios HTML/Markdown bundle: `python3 scripts/render_open_science_scenarios_mermaid_html.py`.

#### A1.2 Schéma — types d’entrée et renvoi vers les parcours

- **Chronological state machine** (idea → entries → ready to classify → **A–E** → Tier 0–3 to merge / decision / implementation): Mermaid and cross-links in [docs_assets/oss_open_science_master.html#uf-state-global](docs_assets/oss_open_science_master.html#uf-state-global). Equivalent global topology (enriched labels): section `open_science_scenarios_global_state.mmd` in [docs_assets/OPEN_SCIENCE_SCENARIOS_MERMAID.html](docs_assets/OPEN_SCIENCE_SCENARIOS_MERMAID.html).
- **Referential** (V grid, tier barriers, **M** channels): [docs_assets/oss_open_science_master.html#uf-state-referential](docs_assets/oss_open_science_master.html#uf-state-referential). Beginner-oriented explanation: [docs_assets/oss_open_science_master.html#uf-referential-for-beginners](docs_assets/oss_open_science_master.html#uf-referential-for-beginners). Simplified workflows by tier: [docs_assets/oss_open_science_master.html#uf-state-workflows-by-tier](docs_assets/oss_open_science_master.html#uf-state-workflows-by-tier). Transversal help: [docs_assets/oss_open_science_master.html#uf-state-transversal-help](docs_assets/oss_open_science_master.html#uf-state-transversal-help).
- **Tags [A]/[H]/[M]** and **BLOCKING** semantics (global diagram): [docs_assets/open_science_scenarios/README_SCENARIOS_STATE.md](docs_assets/open_science_scenarios/README_SCENARIOS_STATE.md).
- **Wait profiles** (copyable mega-section): [docs_assets/oss_open_science_master.html#master-prose-mega](docs_assets/oss_open_science_master.html#master-prose-mega) ; indicative wait table: [docs_assets/oss_open_science_master.html#master-prose-waits-table](docs_assets/oss_open_science_master.html#master-prose-waits-table).

Guide **5 scénarios** (documentation, bug without output impact, minor output change, major algorithm / TDS, governance): [docs_assets/OPEN_SCIENCE_SCENARIOS_SCHEMA.md](docs_assets/OPEN_SCIENCE_SCENARIOS_SCHEMA.md).

#### A1.3 Parcours Tier 0 (sans revue scientifique obligatoire, sans ESA)

Detailed step list: [docs_assets/oss_open_science_master.html#master-prose-tier0](docs_assets/oss_open_science_master.html#master-prose-tier0).

#### A1.4 Parcours Tier 1 (V1 + ModuleExpert + CoreMaintainer ; pas ESA / Open Science obligatoires)

Detailed step list: [docs_assets/oss_open_science_master.html#master-prose-tier1](docs_assets/oss_open_science_master.html#master-prose-tier1).

#### A1.5 Parcours Tier 2 (proposal → plan → PR → V3 → board → décision)

Detailed step list: [docs_assets/oss_open_science_master.html#master-prose-tier2](docs_assets/oss_open_science_master.html#master-prose-tier2).

#### A1.6 Parcours Tier 3 (gouvernance / release — décision ESA)

Detailed step list: [docs_assets/oss_open_science_master.html#master-prose-tier3](docs_assets/oss_open_science_master.html#master-prose-tier3).

### A2. Tier classification decision tree (what kind of PR is this?)

A–E tree summary: [docs_assets/oss_open_science_master.html#master-prose-tree](docs_assets/oss_open_science_master.html#master-prose-tree).

### A3. Validation levels (V0–V3) and gates (before merge vs before release)

Referential diagram: [docs_assets/oss_open_science_master.html#uf-state-referential](docs_assets/oss_open_science_master.html#uf-state-referential). V0–V3 table: [docs_assets/oss_open_science_master.html#master-prose-vtable](docs_assets/oss_open_science_master.html#master-prose-vtable).

### A4. Roles and approvals per tier (who decides?)

Role definitions: [docs_assets/oss_open_science_master.html#master-prose-roles](docs_assets/oss_open_science_master.html#master-prose-roles).

### A5. Cadence and timelines (targets, not hard deadlines)

**Submission window:** proposals and PRs can be opened **any time**.

**Triage target:** maintainers acknowledge and assign Tier + owners + requested validation level within **TBD**.

**Tier review cadence:**

- **Tier 0:** asynchronous review by **one CoreMaintainer** only (no scientific module expert required, no meeting required). Target response time **TBD**.
- **Tier 1:** asynchronous review by **ScientificModuleExpert** then **CoreMaintainer**; **V1** evidence in the PR. No meeting required (optional clinic if contributors request alignment). Target response time **TBD**.
- **Tier 2:** formal **Tier2ReviewBoard** slot **cadence TBD** (can be accelerated if needed by ESA/maintainers). The goal is to avoid blocking contributors while keeping scientific decisions consistent.
- **Tier 3:** handled in a **governance meeting cadence TBD** or in a dedicated **release/policy decision meeting** when urgent (ESA final decision).

**Who participates:**

- **Tier 2 review board (cadence TBD):**
  - ESA Technical Officer representative (decision input)
  - Open Science Lead (FAIR / process)
  - Scientific Module Expert(s) for the impacted domain(s)
  - Core Maintainer(s) (integration and code quality)
  - Industrial partner(s) when operational constraints are relevant
- **Tier 3 (policy/release):**
  - ESA TO + ESA OSPO (as needed for compliance)
  - Open Science Lead
  - Core Maintainers
  - Scientific experts (as needed)

**Resource-aware rule (not too restrictive):**

- If **V3 extended validation** cannot run immediately, the PR may still merge **only if defaults are unchanged** (experimental/optional mode) and a `Validation request (V3)` issue is opened with a tracked timeline.

### A6. Meeting model (how workshops connect to decisions)

**M** channels (optional, no fixed order): referential diagram and Tier 2 path in [docs_assets/oss_open_science_master.html](docs_assets/oss_open_science_master.html) ; prose: [docs_assets/oss_open_science_master.html#master-prose-meetings](docs_assets/oss_open_science_master.html#master-prose-meetings).

### A7. Waiting points (where time is spent) — deux pistes

**Piste A (Tier 0 et Tier 1)** : pas de réunion obligatoire ; attentes = **issue + triage (TBD)** si le contributeur passe par une issue d’abord, puis revue async sur la PR (maintainer et/ou expert).

**Piste B (Tier 2 et Tier 3)** : attentes liées au **clinic / board / gouvernance** et à la **file V3** le cas échéant.

Wait profiles (T0/T1 mostly async GitHub ; T2/T3 **M** + **H** queues): [docs_assets/oss_open_science_master.html#master-prose-waits](docs_assets/oss_open_science_master.html#master-prose-waits) and table [docs_assets/oss_open_science_master.html#master-prose-waits-table](docs_assets/oss_open_science_master.html#master-prose-waits-table).

---

## Annex - Scientific Breakpoint (Forest Height pilot)

This annex defines a **cross-processor design intent** for BIOMASS/BPS: a single, declarative way to choose, per **scientific stage**, whether the stack **writes intermediate scientific products** to disk (or equivalent). **Only Forest Height (FH)** is in scope for specification and delivery in this document; other processors are expected to **reuse the same config contract and naming discipline** later, without being specified here.

#### Purpose

- Enable **operators, developers, and validation** to turn **intermediate outputs** on or off at named scientific steps (debugging, **V1/V3** evidence, regression artefacts) **without** forking algorithm code—only via **I/O hooks** driven by configuration.
- Keep **default behaviour safe for open/public runs**: intermediates **off** unless explicitly enabled (disk, sensitivity, reproducibility).

#### Universal contract (BPS-wide intent)

- One **declarative file** (format **TBD**; **YAML** recommended for readability), validated against a **versioned schema**.
- Keys are **stable scientific function / stage identifiers** (`snake_case`), unique within a processor and documented in a **stage registry** (code or generated list). The same **top-level schema** and key semantics are intended for **all** BPS processors; FH is the **first implementation**.
- Each stage entry includes at least:
  - **`intermediate`**: `false` | `true`, or an enum such as `off` | `minimal` | `full` if finer granularity is needed later.

Non-normative example:

```yaml
# scientific_breakpoints.yaml (conceptual — FH pilot)
version: 1
processor: bps.l2b_fh_processor
breakpoints:
  geocoding_or_mosaic: { intermediate: false }
  height_estimation_step_x: { intermediate: true }
```

Exact IDs must match the **FH stage registry** defined during implementation (task **A10**).

#### Forest Height scope (this plan only)

- **Inventory** FH pipeline stages → assign **stable IDs** ; document them next to the config file.
- **Where the file is read**: CLI flag / default path under package or user config (to be decided); must be **deterministic** for CI.
- **Output layout**: directory root, naming pattern, and formats (e.g. NetCDF slices, rasters) — documented so Tier 0/1 stub runs stay **bounded** in size.
- **CI**: at least one stage with `intermediate: true` on **stub data** (task **G8**).

#### Non-goals (in this document)

- Full stage lists or file formats for **other** BPS processors.
- Replacing **Open Science** tier gates (Annex Open Science): breakpoints are a **technical observability** tool, not a merge approval mechanism.

#### Governance and open source

- Intermediate products can be **large** or **operationally sensitive**; defaults and warnings belong in **`docs/`**, **CONTRIBUTING**, and operator-facing guides (**B9**).
- Optional use for **scientific validation** (e.g. attaching artefacts to PRs) must follow tier rules in [GOVERNANCE.md](../../../GOVERNANCE.md) and validation level definitions in `docs/open_science/scientific_validation_levels.md` at the BIOMASS repo root—**not** duplicated here.

#### Deliverables (summary)

| Item | Task / doc |
|------|------------|
| Schema + default config | **A10** |
| Operator documentation | **B9** |
| CI path with one stage emitting intermediates on stubs | **G8** |
| Product table row | Documents annex (`scientific_breakpoints.yaml`) |

---

## Annex - Engineering practices (reference detail)

Reference material for implementers (not required during the short scope meeting). Frames **Category A–G** work: maintainable, reviewable, operable code—**not** mission algorithm changes (still out of scope per §3).

### Code improvement and change (best practices)

- **Small, reviewable PRs** with a clear intent (docs, CI, refactor, bugfix); link issues where useful.
- **Prefer local clarity** over drive-by rewrites: match existing patterns in the package you touch; avoid mixing unrelated changes in one PR.
- **Typing and public APIs:** add or preserve type hints on new/changed functions; keep public entry points documented in Sphinx where applicable.
- **Dependencies:** declare everything in `pyproject.toml` / metadata; no undeclared optional imports in default code paths.
- **Resource and packaging hygiene:** use `importlib.resources` (or agreed pattern) for XSD and packaged data; avoid hard-coded absolute paths.
- **Security:** no secrets or operational credentials in code, tests, or logs; follow `SECURITY.md` once published.
- **Scientific / intermediate outputs:** use the **Scientific Breakpoint** config — see [Annex - Scientific Breakpoint (Forest Height pilot)](#annex-scientific-breakpoint-forest-height-pilot) in this document — for optional intermediates; default remains **off** for public and CI stub runs unless a task explicitly enables them.

### Logging (best practices)

- **Library / processor code:** use the standard library **`logging`** (or a thin project wrapper) with **named loggers** per module (`logging.getLogger(__name__)`). Avoid `print` for diagnostic information in library paths.
- **Levels:** `DEBUG` for verbose developer detail, `INFO` for high-level progress (job start/end, major step), `WARNING` for recoverable issues, `ERROR` for failures that may still allow teardown, `CRITICAL` sparingly. Default runtime level should be **`INFO`** for operators unless debugging.
- **No sensitive data:** do not log full filesystem paths to user home directories, tokens, credentials, or raw mission identifiers if policy restricts them. Prefer opaque IDs or hashes when traceability is needed.
- **Structure:** where helpful, use **key=value** or JSON-style messages for machine parsing; keep human-readable first sentence for operators.
- **Execution context:** include a **run or job identifier** when the processor is driven by batch/CI so logs from parallel runs can be correlated (exact field name to align with existing BPS conventions when implementing).
- **Tests:** assert on log records only when behaviour under test requires it; avoid noisy logs in default unit test runs (cap log level in fixtures if needed).

