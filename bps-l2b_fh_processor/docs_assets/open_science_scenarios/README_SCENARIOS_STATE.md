# State diagrams by business scenario (OSS alignment)

This folder provides a **single source of truth** ([`open_science_scenarios_global_state.mmd`](open_science_scenarios_global_state.mmd)) and **five zoomed views** (`scenario_01` … `scenario_05`), strictly aligned with the **A–E tree**, **tiers 0–3**, and the OSS plan (sections A1–A7).

**Business reference for the five cases**: [`../OPEN_SCIENCE_SCENARIOS_SCHEMA.md`](../OPEN_SCIENCE_SCENARIOS_SCHEMA.md).  
**V0–V3 definitions** (content of evidence): `docs/open_science/scientific_validation_levels.md` at the BIOMASS repo root.

---

## Files

| File | Role |
|------|------|
| [`open_science_scenarios_global_state.mmd`](open_science_scenarios_global_state.mmd) | **Full** state machine: admission spine, A–E tree, Tier 0–3 regions, same guards as [`../open_science_state_suite/global_01_uml_classic.mmd`](../open_science_state_suite/global_01_uml_classic.mmd). |
| [`scenario_01_documentation_T0.mmd`](scenario_01_documentation_T0.mmd) | Case 1 — docs only → **Q_A** → **Tier 0**. |
| [`scenario_02_issue_T0_bug_sans_sortie.mmd`](scenario_02_issue_T0_bug_sans_sortie.mmd) | Case 2 — bugfix with no output impact → **Q_B** → **Tier 0**. |
| [`scenario_03_issue_T1_impact_sorties.mmd`](scenario_03_issue_T1_impact_sorties.mmd) | Case 3 — minor output impact / parametric → **Q_E** (or experimental **Q_D2**) → **Tier 1**. |
| [`scenario_04_T2_algo_majeur.mmd`](scenario_04_T2_algo_majeur.mmd) | Case 4 — major algo, V3, board → **Q_C** and/or **Q_D → Q_D2** → **Tier 2**. |
| [`scenario_05_T3_nouvel_algo_gouvernance.mmd`](scenario_05_T3_nouvel_algo_gouvernance.mmd) | Case 5 — governance / policy → **Q_E** → **Tier 3** (note on sequencing with T2-style evidence). |

---

## How to read the global diagram (`open_science_scenarios_global_state.mmd`)

Each state box uses a **fixed pattern** (lines separated by `<br>` in Mermaid):

- **Purpose** — what this state represents in the workflow.
- **Who** — primary actor (contributor, CoreMaintainer, ModuleExpert, automation, board, ESA, etc.).
- **Wait** / **BLOCKING** — whether work sits in an **external queue**, a **calendar meeting**, or a **CI loop**. Numeric ranges are **indicative TBD**; align with OSS plan section **A5** and project governance.
- **Gate** (when relevant) — merge or approval conditions.
- **Next** — typical successor (actual branch = transition labels on arrows).

**BLOCKING** keywords inside boxes:

| Phrase | Meaning |
|--------|---------|
| `BLOCKING: human-async` | Progress waits on people **outside** the contributor’s immediate typing (review queues, approvals, write-ups). |
| `BLOCKING: meeting` | Progress waits until a scheduled **[M]** instance (workshop, clinic, board, governance). |
| `BLOCKING: CI` | Progress waits on **automation** or on fixing commits until checks are green. |

**Colour (global diagram only)** — **[A]** automation uses **teal** fills; **[H]** human async uses **sky blue**; **[M]** meetings use **violet**. Tier regions **S_T0–S_T3** use a **light grey** composite frame so each tier reads as one band.

**Thick border** in the rendered diagram (`merBlockH`, `merBlockM`, `merBlockA`): highlights states that are **typical wait / gate points**. Thin-border **[H]** states are usually contributor-local steps or short handoffs (e.g. entry, open PR, classification answers). The full legend is in the `%%` header of the `.mmd` file.

---

## 1. Reading the global diagram (time order)

1. **Contribution** then **entry choice**: issue (recommended) or direct PR.
2. **Issue**: maintainer triage → **ready to classify**.  
   **Direct PR**: tier label on PR; if major algo or policy → **reroute** to a new issue (loop back to triage).
3. **A–E tree**: answers route to **Tier 0, 1, 2, or 3** (see labelled transitions on the global diagram).
4. **Within each tier**: **PR → CI [A] → … → exit**; **red CI** returns to commits on the PR.
5. **Exits**: merge (T0/T1), board decision (T2), ESA decision then implementation (T3).

The **[A] / [H] / [M]** tags mean: automated, human async, calendar-bound meeting.

---

## 2. Where the five scenarios sit

| Case | Schema scenario | Point in the tree | Region |
|------|-----------------|-------------------|--------|
| 1 Documentation | Scenario 1 | `guard_doc_ci_only` from **Q_A** | **S_T0** |
| 2 Tier 0 issue (no output impact) | Scenario 2 | `guard_no_output_impact` from **Q_B** | **S_T0** |
| 3 Tier 1 (output impact / minor) | Scenario 3 | `parametric_T1` (**Q_E**) or `experimental_ok_T1` (**Q_D2**) | **S_T1** |
| 4 Tier 2 major | Scenario 4 | `guard_output_impact` (**Q_C**) and/or `full_T2_required` (**Q_D2**) | **S_T2** |
| 5 Tier 3 | Scenario 5 | `policy_governance_T3` from **Q_E** | **S_T3** |

Zoom diagrams **do not change** guard semantics: they only show a subgraph of the global machine.

---

## 3. Tier differences (summary)

- **Tier 0**: CI **[A]** + one CoreMaintainer review **[H]**; no systematic scientific justification on the PR for docs / no-output bugfixes.
- **Tier 1**: CI + **V1** in the PR **[H]**, then **ModuleExpert** then **CoreMaintainer** (all async); no mandatory board.
- **Tier 2**: **proposal** issue, plan on issue, **V3** per plan, **Tier2ReviewBoard [M]**; written decision (merge, experimental, defer, reject — detail in case 4 zoom note).
- **Tier 3**: material for **ESA governance [M]**, recorded decision, then **implementation**. After **ESA approval** (`esa_approval_yes`), delivery must pass **at least the same bar as Tier 2** (CI, V3-level evidence, board traceability as required by the decision) **and** any **additional tests** agreed with ESA before merge / release (see global `S_T3` and case 5). A **T2-like** board or dossier often precedes the governance meeting itself.

**HTML (scenarios only)**: open [`../OPEN_SCIENCE_SCENARIOS_MERMAID.html`](../OPEN_SCIENCE_SCENARIOS_MERMAID.html) — contains these seven diagrams only. Regenerate with `python3 scripts/render_open_science_scenarios_mermaid_html.py`. The full Markdown bundle [`../OPEN_SCIENCE_ALL_MERMAID.md`](../OPEN_SCIENCE_ALL_MERMAID.md) is separate (all repo `.mmd` files) and is not used for that HTML page.

---

## Coherence rule

Any state or transition in a `scenario_XX` file must match a state or transition in the **global** diagram (zooms may add **notes** or wording under an existing state name, without an alternate path that contradicts the global machine).

Mermaid preview: [mermaid.live](https://mermaid.live) or draw.io (Insert → Mermaid).
