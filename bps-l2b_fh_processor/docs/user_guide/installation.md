# Installation Guide

<!-- SPDX-License-Identifier: MIT -->

## Requirements

- Python **3.12** or later
- `arepytools` (ARESYS, status pending — see [LICENSING.md](../../LICENSING.md))
- `bps-common == 4.4.0`
- `bps-transcoder == 4.4.0`

## From PyPI (when published)

```bash
pip install bps-l2b_fh_processor
```

## From source (monorepo)

```bash
cd BPS/bps/l2b_fh_processor
pip install -e .
```

The `setup.py` copies `bio-aux-pp2_fh.xsd` and `bio-common-types.xsd` from
`BPS/xsd/biomass-xsd/` into the package tree.  Ensure the monorepo `xsd/`
directory is present before installing.

## Conda

```bash
conda install -c <biomass-channel> bps-l2b_fh_processor
```

## Verify

```bash
bps_l2b_fh_processor --help
python -c "import bps.l2b_fh_processor; print(bps.l2b_fh_processor.__version__)"
```
