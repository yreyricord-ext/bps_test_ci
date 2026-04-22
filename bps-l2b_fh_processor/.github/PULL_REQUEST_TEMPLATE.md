## Summary

<!-- What does this PR change?  Reference issues: Closes #N -->

## Type of change

- [ ] Bug fix (non-breaking change that fixes an issue)
- [ ] New feature (non-breaking change that adds functionality)
- [ ] Breaking change (fix or feature that changes existing behaviour)
- [ ] Documentation update
- [ ] CI/CD / tooling update
- [ ] Dependency update

## Tier and validation level (atelier BIOMASS / CI governance)

PR **labels** (one `tier:*` and one `validation:V*` where it applies):

| Tier          | Meaning (summary)                                       |
| ------------- | ------------------------------------------------------- |
| `tier:0`      | Doc / metadata / CI only — no change to outputs           |
| `tier:1`      | Bugfix / small API change — extended CI recommended     |
| `tier:2`      | Algorithm or product change — Tier 1+ evidence expected |
| `tier:3`      | Major release / breaking — full validation before merge  |

| Validation        | Meaning (summary)                                      |
| ----------------- | ------------------------------------------------------ |
| `validation:V0`   | Fast gate only (`ci.yml` CI V0)                        |
| `validation:V1`   | Extended Tier 1 — add `tier:1` / `validation:V1` / `run-tier1` after V0 green |
| `validation:V2`   | Scientific regression (`tier2-v3.yml` V2 — dispatch/schedule) |
| `validation:V3`   | Full non-regression before release (Tier 2 / tag `v*`)  |

- [ ] I chose **`tier:0`** or **`tier:1`** or **`tier:2`** or **`tier:3`** (set the label on the PR).
- [ ] I chose **`validation:V0`** or **`validation:V1`** or **`validation:V2`** or **`validation:V3`** (set the label on the PR).

**Reminder:** Tier ≥ 1 or validation ≥ V1 requires CI V0 green first, then the [Tier 1 workflow](.github/workflows/tier1.yml) via label `run-tier1`, `validation:V1`, or `tier:1`. V2/V3 pipelines are non-blocking for normal merges unless your team enables them as required checks.

## Checklist

- [ ] Pre-commit hooks pass (`pre-commit run --all-files`)
- [ ] Unit tests pass (`pytest tests/unit/`)
- [ ] Coverage not reduced below threshold (60% minimum — CI V0)
- [ ] `CHANGELOG.md` updated under `[Unreleased]`
- [ ] SPDX header added to any new file
- [ ] `NOTICE` and `CREDITS.md` updated if a new dependency is added
- [ ] Documentation updated (if CLI or configuration changed)
- [ ] All commits are signed off (`Signed-off-by:` — DCO)

## Testing done

<!-- Describe how you tested the change. Link Tier 1 HTML artefact if V1. -->

## Reviewer notes

<!-- Anything the reviewer should pay particular attention to -->
