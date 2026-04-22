# Getting Started with bps-l2b_fh_processor

<!-- SPDX-License-Identifier: MIT -->

Welcome!  This guide walks you through your first successful run of the
**BIOMASS L2b Forest Height (FH) Processor** from scratch.

---

## Prerequisites

- Python 3.12 or later
- Git
- The BPS monorepo (or the published package once available)

> **Dependency note:** `arepytools` (ARESYS) and `bps-common` / `bps-transcoder`
> (BPS monorepo) are required.  See [LICENSING.md](LICENSING.md) for their
> availability status.

---

## Step 1 — Clone and set up the environment

```bash
git clone https://github.com/biomass-disc/bps.git
cd bps/bps/l2b_fh_processor

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# Install arepytools first (from ARESYS or internal channel)
# pip install arepytools  # once published

# Install this package and all open-source dependencies
pip install -e .
```

## Step 2 — Verify the installation

```bash
python -c "import bps.l2b_fh_processor; print('OK:', bps.l2b_fh_processor.__version__)"
bps_l2b_fh_processor --help
```

Expected output:
```
OK: 4.4.0
Usage: bps_l2b_fh_processor [OPTIONS]
...
```

## Step 3 — Run the smoke tests (no satellite data needed)

```bash
pip install pytest
pytest tests/unit/ -m "smoke or public" -v
```

All tests should pass.

## Step 4 — Run with real data

Once you have:
- BIOMASS L2a FH or TFH product(s).
- An AUX PP2 FH XML configuration file.
- A valid job order XML file.

```bash
bps_l2b_fh_processor \
  --job-order /absolute/path/to/job_order.xml \
  --working-dir /absolute/path/to/working_dir
```

See [docs/user_guide/job_order.md](docs/user_guide/job_order.md) for the
job order format and an annotated example.

## Step 5 — Set up pre-commit hooks (for development)

```bash
pip install pre-commit
pre-commit install
# Test:
pre-commit run --all-files
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: bps.common` | Install `bps-common` from the BPS monorepo |
| `ModuleNotFoundError: arepytools` | Obtain `arepytools` from ARESYS — see LICENSING.md |
| `RuntimeError: Cannot find bio-aux-pp2_fh.xsd` | Install from monorepo root so `BPS/xsd/` is present |
| `InvalidJobOrder` on startup | Check job order format — see docs/user_guide/job_order.md |

---

## Finding help

- [Issue tracker](https://github.com/biomass-disc/bps/issues) — bug reports and feature requests
- [BPS documentation](https://biomass-disc.info/docs) — full documentation

Good first issues are labelled
[`good first issue`](https://github.com/biomass-disc/bps/labels/good%20first%20issue).
