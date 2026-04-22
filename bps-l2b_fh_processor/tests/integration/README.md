# Integration Tests

<!-- SPDX-License-Identifier: MIT -->

Integration tests verify the processor's public API with real (but small)
synthetic input data.  They require all runtime dependencies to be installed,
including `bps-common` and `bps-transcoder`.

## Running integration tests

```bash
pytest tests/integration/ -v -m integration
```

## Test data

Integration tests use **synthetic, minimal XML fixtures** stored in
`tests/integration/fixtures/`.  These fixtures are:

- Entirely synthetic (no real BIOMASS satellite data).
- Small enough to commit to the repository (< 50 KB each).
- Licensed under MIT (same as the package).

If you need to add fixtures derived from real BIOMASS products, ensure:
1. The data is covered by an appropriate ESA open-data licence.
2. Provenance and licence are documented in `fixtures/PROVENANCE.md`.
3. File size does not exceed 500 KB (see `.pre-commit-config.yaml`).

## Adding new integration tests

1. Create a new `test_<feature>.py` file in this directory.
2. Decorate tests with `@pytest.mark.integration`.
3. Use `pytest.importorskip("bps.common")` at the top of the file.
