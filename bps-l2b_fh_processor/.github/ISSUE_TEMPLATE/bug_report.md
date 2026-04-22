---
name: Bug report
about: Report a defect in the FH Processor
title: "[BUG] "
labels: bug
assignees: ""
---

## Describe the bug

A clear and concise description of the defect.

## To reproduce

Steps to reproduce the behaviour:

1. Job order used (attach or paste — remove any sensitive paths).
2. AUX PP2 FH configuration used (attach or paste).
3. Command run: `bps_l2b_fh_processor --job-order ... --working-dir ...`
4. Full log output (copy from stdout/stderr).

## Expected behaviour

What you expected to happen.

## Environment

- `bps-l2b_fh_processor` version: <!-- run: python -c "import bps.l2b_fh_processor; print(bps.l2b_fh_processor.__version__)" -->
- Python version: <!-- run: python --version -->
- OS: <!-- e.g. Ubuntu 22.04, macOS 14, Windows 11 -->
- Install method: <!-- pip / conda / source -->

## Additional context

Any other relevant information (e.g. input data type: FH vs TFH, with/without optional L2b FD).
