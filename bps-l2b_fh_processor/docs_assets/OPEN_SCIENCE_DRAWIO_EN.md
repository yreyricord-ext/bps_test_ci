# Open Science master flow — draw.io (diagrams.net) + English

Use the **`.mmd`** sources in this folder to build the same diagrams as the French HTML block, **in English**, inside draw.io.

## Source files

| File | Content |
|------|---------|
| [open_science_master_state_en.mmd](open_science_master_state_en.mmd) | Chronological **state diagram** (idea → A–E → Tier 0–3 → end). |
| [open_science_referential_en.mmd](open_science_referential_en.mmd) | **Referential** flowchart — **self-descriptive** three bands (evidence V0–V3, merge barriers, M channels). |
| [open_science_workflow_tier0_en.mmd](open_science_workflow_tier0_en.mmd) | **Single-tier** linear flow: Tier 0. |
| [open_science_workflow_tier1_en.mmd](open_science_workflow_tier1_en.mmd) | Single-tier linear flow: Tier 1. |
| [open_science_workflow_tier2_en.mmd](open_science_workflow_tier2_en.mmd) | Single-tier flow: Tier 2 (optional M dashed). |
| [open_science_workflow_tier3_en.mmd](open_science_workflow_tier3_en.mmd) | Single-tier flow: Tier 3. |

French canonical diagrams (embedded in the plan HTML): [oss_open_science_master.html](oss_open_science_master.html).

## Referential chart — how to explain it

The referential `.mmd` is a **map**, not the **movie**: arrows mean “read band 1, then band 2, then band 3”, not “do office hours then clinic then workshop in sequence”. **Band 1** = how strong evidence must be (V0–V3). **Band 2** = minimum checklist before merge (or T3 decision) per tier. **Band 3** = optional or formal **meeting** channels (M).

## One slide per tier

Import each `open_science_workflow_tier*_en.mmd` on its own page for a walkthrough: Tier 0 (simplest) → Tier 3 (governance). The HTML plan embeds the French equivalents under `#uf-state-workflows-by-tier`.


## Import into draw.io

1. Open [diagrams.net](https://app.diagrams.net/) (or the desktop app).
2. **Insert → Advanced → Mermaid** (or **Arrange → Insert → Advanced → Mermaid**, depending on version).
3. Open `open_science_master_state_en.mmd` in a text editor, copy **all** contents, paste into the Mermaid dialog, confirm.
4. Repeat on a **new page** or second diagram for `open_science_referential_en.mmd` if you want the referential chart on a separate slide.
5. **Ungroup** shapes if you need to nudge layout; Mermaid auto-layout can be dense for large state diagrams.

**Sanity check:** paste each file into [mermaid.live](https://mermaid.live) first to catch syntax errors.

## Pastel palette (A / H / M)

draw.io may ignore Mermaid `classDef` fills after import. Recolour shapes manually for slides:

| Kind | Meaning | Fill | Stroke | Text |
|------|---------|------|--------|------|
| **A** | Automated validation / CI (GitHub Actions) | `#cfe8f6` | `#6ba3c7` | `#0f172a` |
| **H** | Human **async** (issue, PR, review, approval) | `#d4e8ff` | `#7eb3e8` | `#0f172a` |
| **M** | **Meeting / instance** (clinic, board, governance) | `#ead9f5` | `#b590d6` | `#3b0764` |

## Legend (one slide)

- **A** — Blocking checks on the PR; merge disabled when failing.
- **H** — Work on GitHub (comments, pushes, approvals); no fixed meeting slot.
- **M** — Calendar-bound forum (office hours, clinic, workshop, Tier2ReviewBoard, ESA governance).

## Edge labels (main diagram)

Short glossary for the **A–E** branching edges:

| Label | Meaning |
|-------|---------|
| `no` / `yes_T0` | Answers to classification questions A / B. |
| `yes_T2` | Output / product impact (path to Tier 2 from C). |
| `yes_new_algo` / `no_new_algo` | New algorithm or not (D). |
| `yes_T1_experimental` / `full_T2` | Experimental optional path vs full Tier 2 (D2). |
| `yes_T1` / `tier3` | Parametric / bounded (E) → Tier 1 vs Tier 3 branch. |
| `algo_or_policy` / `small_clear_change` | Direct PR classification vs reroute. |
| `green` / `red` | CI pass / fail loop. |
| `setup_or_tests` / `no_workshop` | Optional office/workshop before triage plan. |
| `needs_algo_alignment` / `no_clinic` | Optional clinic before agreed plan. |

## Related (French scenario narrative)

Five change scenarios and wait/validation narrative: [OPEN_SCIENCE_SCENARIOS_SCHEMA.md](OPEN_SCIENCE_SCENARIOS_SCHEMA.md) (French). Add an English sibling later if needed for the same audience.
