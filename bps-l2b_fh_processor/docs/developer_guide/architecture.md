# Developer Guide — Architecture

<!-- SPDX-License-Identifier: MIT -->

## Package layout

```
src/bps/l2b_fh_processor/
├── __init__.py              # version, processor name constant
├── __main__.py              # CLI entry point + error handling
├── commands.py              # run_l2b_fh_processing() — main orchestrator
├── l2b_common_functionalities.py  # shared L2b helpers (temporal sorting)
│
├── cli/
│   └── run.py               # Click CLI: --job-order / --working-dir
│
├── core/                    # domain models + parsing logic
│   ├── aux_pp2_2b_fh.py     # AuxProcessingParametersL2BFH data model
│   ├── joborder_l2b_fh.py   # L2bFHJobOrder, L2BFHProcessingParameters
│   ├── parsing.py           # parse_l2b_job_order(), parse_aux_pp2_2b_fh()
│   ├── translate_aux_pp2_2b_fh.py  # xsdata model → domain model
│   └── translate_job_order.py      # xsdata model → L2bFHJobOrder
│
├── fh/
│   └── fh_commands.py       # FHL2B — forest height processing class
│
├── io/
│   └── aux_pp2_2b_fh_models/
│       └── models.py        # xsdata-generated from bio-aux-pp2_fh.xsd
│
└── processor_interface/
    └── xsd_validation.py    # validate_aux_pp2_fh() using importlib.resources
```

## Data flow

```
Job Order XML ──► parse_l2b_job_order() ──► L2bFHJobOrder
AUX PP2 FH XML ──► validate_aux_pp2_fh()
               ──► parse_aux_pp2_2b_fh() ──► AuxProcessingParametersL2BFH
L2a products ──► BIOMASSL2aProductReader ──► l2a_products_list
Optional L2b FD ──► BIOMASSL2bFDProductReader ──► l2b_fd_product
                                                        │
                                               FHL2B.run_l2b_fh_processing()
                                                        │
                                               L2b FH output (NetCDF)
```

## Key external dependencies

| Dependency | Role |
|------------|------|
| `arepytools` | Low-level SAR data handling (via `bps-common`) |
| `bps-common` | Job order parsing, logging, common I/O utilities |
| `bps-transcoder` | BIOMASS L2a/L2b product readers and writers |
| `numba` | JIT compilation for compute-intensive FH algorithm |
| `numpy` / `scipy` | Numerical operations |
| `xsdata` | XML ↔ Python model generation for AUX PP2 FH |
| `netcdf4` | NetCDF I/O |

## Design principles

1. **Domain model isolation:** XML parsing uses xsdata-generated models only
   in `io/` and `core/translate_*.py`.  All other code works with plain Python
   dataclasses (`L2bFHJobOrder`, `AuxProcessingParametersL2BFH`).
2. **Explicit error handling:** All `assert` statements in production code have
   been replaced by typed exceptions (`ValueError`, `RuntimeError`,
   `FileNotFoundError`, `InvalidL2bFHJobOrder`).
3. **XSD validation at startup:** The AUX PP2 FH file is validated against its
   XSD schema before parsing, providing clear error messages on malformed input.
