# BPS L2b Forest Height (FH) Processor

<!-- SPDX-License-Identifier: MIT -->

[![CI](https://github.com/biomass-disc/bps/actions/workflows/ci.yml/badge.svg)](https://github.com/biomass-disc/bps/actions/workflows/ci.yml)
[![REUSE](https://api.reuse.software/badge/github.com/biomass-disc/bps)](https://api.reuse.software/info/github.com/biomass-disc/bps)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.txt)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/downloads/)

Part of the **BIOMASS Processing Suite (BPS)** — developed by [ARESYS S.r.l.](https://www.aresys.it) under contract with the [European Space Agency (ESA)](https://www.esa.int).

> **Dependency notice:** This processor requires `arepytools` (ARESYS proprietary library).
> Its open-source status is currently **pending decision**.  See [LICENSING.md](LICENSING.md) §4.1 for details and options.

---

## Table of contents

1. [Overview](#1-overview)
2. [Quick start](#2-quick-start)
3. [Installation](#3-installation)
4. [Usage](#4-usage)
5. [Architecture](#5-architecture)
6. [Configuration: AUX PP2 FH](#6-configuration-aux-pp2-fh)
7. [Testing](#7-testing)
8. [Documentation](#8-documentation)
9. [Contributing](#9-contributing)
10. [License](#10-license)
11. [Citation](#11-citation)

---

## 1. Overview

The **L2b Forest Height (FH) Processor** derives global forest height maps from
[BIOMASS](https://www.esa.int/Applications/Observing_the_Earth/FutureEO/Biomass)
satellite L2a products.  It implements a tomographic SAR inversion algorithm
that estimates forest height from multi-baseline P-band SAR observations.

### Inputs

| Product | Type | Required |
|---------|------|----------|
| BIOMASS L2a FH or TFH products | NetCDF | Yes (one or more) |
| AUX PP2 FH parameter file | XML (validated against `bio-aux-pp2_fh.xsd`) | Yes |
| BIOMASS L2b FD product | NetCDF | No (optional) |
| Job order | XML | Yes |

### Output

| Product | Format | Description |
|---------|--------|-------------|
| L2b FH or L2b TFH | NetCDF | Forest height map per tile |

### Processor version

Current release: **4.4.0** — see [CHANGELOG.md](CHANGELOG.md).

---

## 2. Quick start

```bash
# 1. Install (requires Python 3.12+)
pip install bps-l2b_fh_processor

# 2. Run
bps_l2b_fh_processor --job-order path/to/job_order.xml --working-dir /tmp/fh_work

# 3. Verify installation
python -c "import bps.l2b_fh_processor; print(bps.l2b_fh_processor.__version__)"
```

> **Note:** `arepytools`, `bps-common`, and `bps-transcoder` must be installed
> separately until they are published on a public package index.
> See [Installation](#3-installation) for details.

---

## 3. Installation

### Prerequisites

- Python **3.12** or later
- The following packages must be installed **before** `bps-l2b_fh_processor`:
  - `arepytools` — contact ARESYS (info@aresys.it) or see [LICENSING.md §4.1](LICENSING.md)
  - `bps-common==4.4.0` — from the BPS monorepo
  - `bps-transcoder==4.4.0` — from the BPS monorepo

### Install from PyPI (when published)

```bash
pip install bps-l2b_fh_processor
```

### Install from source (monorepo)

```bash
# From the BPS monorepo root
cd BPS/bps/l2b_fh_processor
pip install -e ".[dev]"
```

The `setup.py` automatically copies the required XSD schemas from
`BPS/xsd/biomass-xsd/` into the package tree during installation.

### Conda

```bash
conda install -c <biomass-channel> bps-l2b_fh_processor
```

> The Conda channel URL will be updated once the packages are published publicly.

### Verify installation

```bash
bps_l2b_fh_processor --help
python -m pytest tests/unit/ -m "smoke or public" -v
```

---

## 4. Usage

### CLI

```
Usage: bps_l2b_fh_processor [OPTIONS]

  BIOMASS L2b Forest Height Processor.

Options:
  --job-order PATH    Path to the job order XML file.  [required]
  --working-dir PATH  Working directory for intermediate files.  [required]
  --help              Show this message and exit.
```

### Minimal example

```bash
bps_l2b_fh_processor \
  --job-order /data/job_orders/L2B_FH_job_order.xml \
  --working-dir /tmp/fh_working_dir
```

The processor reads the job order to locate:

1. Input L2a FH/TFH products (one or more).
2. The AUX PP2 FH parameter file (validated against XSD at startup).
3. An optional L2b FD product (provides forest disturbance information).

Output is written to the directory specified in the job order's
`<Output_Dir>` element.

### Job order format

See [`docs/user_guide/job_order.md`](docs/user_guide/job_order.md) for the
full job order XML schema and annotated examples.

### Exit codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 128 | Abnormal termination (see log for details) |

---

## 5. Architecture

```
src/bps/l2b_fh_processor/
├── __init__.py              — version, package name constant
├── __main__.py              — entry point, error handling
├── commands.py              — main processing function
├── l2b_common_functionalities.py — shared L2b utilities
├── cli/
│   └── run.py               — Click CLI definition
├── core/
│   ├── aux_pp2_2b_fh.py     — AUX PP2 FH data model
│   ├── joborder_l2b_fh.py   — L2b FH job order data model
│   ├── parsing.py           — XML parsing (job order + AUX PP2)
│   ├── translate_aux_pp2_2b_fh.py — xsdata → domain model translation
│   └── translate_job_order.py     — xsdata → domain model translation
├── fh/
│   └── fh_commands.py       — FHL2B processing class
├── io/
│   └── aux_pp2_2b_fh_models/
│       └── models.py        — xsdata-generated models for AUX PP2 FH
└── processor_interface/
    └── xsd_validation.py    — XSD-based XML validation
```

For the full architectural description, see the
[BPS Architecture documentation](https://biomass-disc.info/docs/architecture).

---

## 6. Configuration: AUX PP2 FH

The **AUX PP2 FH** (Auxiliary Processing Parameters Level 2B Forest Height)
is an XML file that controls the algorithm configuration.  It is validated
at startup against `bio-aux-pp2_fh.xsd`.

See [`docs/user_guide/aux_pp2_fh.md`](docs/user_guide/aux_pp2_fh.md) for:

- A complete annotated example of the AUX PP2 FH XML.
- Description of every parameter and its allowed range.
- Instructions for creating a custom configuration.

---

## 7. Testing

```bash
# Fast unit tests (no private dependencies required)
pytest tests/unit/ -v -m "unit or smoke or public"

# All unit tests (requires bps-common and bps-transcoder)
pytest tests/unit/ -v

# Integration tests
pytest tests/integration/ -v -m integration

# With coverage
pytest tests/unit/ --cov=bps.l2b_fh_processor --cov-report=html
```

See [`docs/developer_guide/testing.md`](docs/developer_guide/testing.md) for the
full testing strategy, including Tier 0 / Tier 1 / Tier 2 classification and
scientific regression test instructions.

---

## 8. Documentation

| Document | Description |
|----------|-------------|
| [User Guide](docs/user_guide/) | Installation, CLI usage, configuration |
| [Developer Guide](docs/developer_guide/) | Architecture, contributing, testing |
| [Product Definitions](docs/product_definitions/) | Input/output product format specifications |
| [API Reference](docs/api/) | Auto-generated from docstrings (Sphinx) |
| [BPS Documentation](https://biomass-disc.info/docs) | Full BPS monorepo documentation |

---

## 9. Contributing

We welcome contributions!  Please read:

- [CONTRIBUTING.md](CONTRIBUTING.md) — how to submit issues and pull requests
- [LICENSING.md](LICENSING.md) — contributor agreement (DCO)
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — community standards
- [SECURITY.md](SECURITY.md) — how to report security vulnerabilities

By contributing you certify that you have the right to submit the contribution
under the terms of the MIT license (DCO 1.1 sign-off required).

---

## 10. License

Copyright (c) 2025 ARESYS S.r.l. — developed under contract with ESA.

This software is released under the [MIT License](LICENSE.txt).

See [LICENSING.md](LICENSING.md) for the full mixed-license policy,
third-party dependency details, and the `arepytools` status.

---

## 11. Citation

If you use this software in published research, please cite it:

```bibtex
@software{bps_l2b_fh_processor_2026,
  author  = {{ARESYS S.r.l.}},
  title   = {{BIOMASS Processing Suite --- L2b Forest Height (FH) Processor}},
  version = {4.4.0},
  year    = {2026},
  url     = {https://github.com/biomass-disc/bps},
}
```

See also [CITATION.cff](CITATION.cff) for machine-readable citation metadata.
