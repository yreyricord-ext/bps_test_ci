# AUX PP2 FH — Processing Parameters Configuration

<!-- SPDX-License-Identifier: MIT -->

The **AUX PP2 FH** (Auxiliary Processing Parameters Level 2B Forest Height)
is an XML file that controls the forest height estimation algorithm.

## Validation

The file is validated at startup against the XSD schema
`bio-aux-pp2_fh.xsd` (bundled with the package under
`bps/l2b_fh_processor/xsd/biomass-xsd/`).

## Creating a custom configuration

> **TODO (Phase 3):** A fully annotated AUX PP2 FH example will be added here
> once the parameter descriptions are cleared for public distribution.

In the meantime, refer to the parameter model definition in:

```
src/bps/l2b_fh_processor/core/aux_pp2_2b_fh.py
src/bps/l2b_fh_processor/io/aux_pp2_2b_fh_models/models.py
```

## XSD provenance

The `bio-aux-pp2_fh.xsd` and `bio-common-types.xsd` schemas are copyright ESA.
See `BPS/xsd/biomass-xsd/README.md` in the monorepo root for full provenance
and distribution terms.
