# GitHub Actions — BIOMASS BPS CI/CD Templates

Generated from `ci-cd-pipeline.d2`. Drop this `.github/` folder into any BPS
processor repository to get the full validation pipeline aligned with the
BIOMASS Open Source Workshop (17 April 2026).

## File map

| File | Role in the D2 pipeline |
|------|-------------------------|
| `.github/workflows/dco.yml` | ENTRY POINT · DCO [BLOCKING] parallel gate |
| `.github/workflows/ci.yml` | Mandatory CI Gate · V0 · 7 jobs + `v0-gate-success` aggregator |
| `.github/workflows/tier1.yml` | Tier 1 · V1 Extended Pipeline (smoke → integration → V1 report) |
| `.github/workflows/tier2-v3.yml` | Tier 2 · V2 Scientific Regression + Tier 3 · V3 Full Non-Regression |
| `.github/workflows/release.yml` | Production merge · Build · SBOM · GitHub Release |
| `.github/dependabot.yml` | `ci.j8` node · weekly dependency monitor |
| `.github/PULL_REQUEST_TEMPLATE.md` | Tier selection + DCO checklist |

## Branch protection — required configuration

1. **Settings → Branches → `develop`**
   - Require PR before merging
   - Require status checks to pass:
     - `V0 · Gate [BLOCKING] · All 7 jobs passed`   ← single required check
     - `DCO [BLOCKING] · Signed-off-by on every commit`
   - Require approvals: 1 (Tier 0) / 2 (Tier 1+2)
   - Squash merge enforced

2. **Settings → Branches → `main`**
   - Restrict pushes to Core Maintainers only
   - No direct contributor PRs — release tags only

3. **Settings → Actions → General**
   - Fork pull request workflows: *Require approval for all outside collaborators*

## Labels to create

| Label | Purpose |
|-------|---------|
| `tier:0` | Tier 0 — docs/config only |
| `tier:1`, `validation:V1`, `run-tier1` | Activate tier1.yml |
| `validation:V2` | Activate V2 scientific regression job |
| `dependencies` | Applied by Dependabot |
| `github-actions` | Applied by Dependabot |

## Self-hosted runners (Tier 2/3)

`tier2-v3.yml` currently uses `runs-on: ubuntu-latest`. When the TDS
(Test Data Set) is wired to AWS S3 or ESA infrastructure, swap to:

```yaml
runs-on: [self-hosted, biomass]
```

See the workshop notes on runner provisioning (OIDC + ephemeral VMs + S3 TDS).

## Remediation paths (D2 `fix_*` nodes)

| Failure | Remediation |
|---------|-------------|
| DCO missing | `git commit --amend --signoff && git push --force-with-lease` |
| V0 CI fail | Fix + repush |
| Tier 1 report fail | Fix + repush (pipeline re-runs) |
| Tier 2 regression fail | Fix + re-dispatch (with TDS path) |
| Tier 3 V3 fail | Investigate, remove `continue-on-error`, re-dispatch |
