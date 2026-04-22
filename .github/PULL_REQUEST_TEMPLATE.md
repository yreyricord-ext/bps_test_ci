<!--
SPDX-License-Identifier: MIT
PR template — BIOMASS BPS Open Source
Pick the validation tier in the checklist below so the extended pipeline
(tier1.yml / tier2-v3.yml) auto-activates via the matching label.
-->

## Summary
<!-- One-paragraph description of the change and its intent. -->

## Validation tier (BIOMASS Open Source Workshop)

Select exactly one tier — apply the matching label to this PR.

- [ ] **Tier 0** (`tier:0`) — Docs, config, CI files. No extended pipeline.
      Reviewer: 1 Core Maintainer.
- [ ] **Tier 1** (`tier:1` / `validation:V1` / `run-tier1`) — Code touching
      processors. Runs extended pipeline (smoke + integration + V1 report).
      Reviewers: SME + Core Maintainer.
- [ ] **Tier 2** (`validation:V2`) — Scientific change. Upstream proposal
      triage required. Runs scientific regression. Reviewers: SME +
      Core Maintainer + written Scientific Review Board decision.

## DCO — Developer Certificate of Origin

- [ ] Every commit carries a `Signed-off-by:` trailer.
      Remediation if missing: `git commit --amend --signoff && git push --force-with-lease`

## Checklist

- [ ] Tests added/updated (`pytest` markers: `unit`, `smoke`, `integration`)
- [ ] Coverage ≥ 60% on touched code
- [ ] REUSE-compliant license headers on new files
- [ ] Documentation updated (if user-facing)
- [ ] CHANGELOG entry added (if user-facing)

## Related issue
<!-- Link an upstream issue for Tier 2/3 scientific changes. -->
Closes #
