# Open Science — scenario state diagrams (BPS)

Bundled Mermaid for [`open_science_scenarios/`](open_science_scenarios/) only: one global machine, README (no diagram), and five scenario zooms. Regenerate this file and the HTML with `python3 scripts/render_open_science_scenarios_mermaid_html.py`.

**HTML**: [`OPEN_SCIENCE_SCENARIOS_MERMAID.html`](OPEN_SCIENCE_SCENARIOS_MERMAID.html) (same folder as `oss_plan_fh.css`).

---
## `open_science_scenarios/open_science_scenarios_global_state.mmd`

```mermaid
%% Single source of truth — Open Science state machine (5 business scenarios)
%% Topology: global_01_uml_classic.mmd / OSS plan (A1–A7). IDs and guards must stay stable.
%%
%% Legend — type tags on boxes:
%%   [A] Automation (CI / checks). [H] Human async on GitHub or docs. [M] Calendar meeting / instance.
%%
%% Legend — BLOCKING lines inside boxes:
%%   BLOCKING: human-async — work queued on maintainers/reviewers (typ. N–M business days TBD; see plan A5).
%%   BLOCKING: meeting — flow waits until a scheduled M instance (cadence TBD).
%%   BLOCKING: CI — machine run or fix loop; merge disabled while red.
%%   (No BLOCKING line) — contributor-local or immediate decision (still [H] for ownership).
%%
%% Thick border (merBlock*): external queue or CI gate; thin border (merA/merH/merM): local or short step.
%%
%% Colour read (high contrast): teal = [A] automation; sky blue = [H] human async; violet = [M] meetings.
%% tierRegion = light grey frame around Tier 0–3 subgraphs only.

stateDiagram-v2
  direction TB

  classDef merA fill:#ccfbf1,stroke:#0f766e,stroke-width:2px,color:#134e4a
  classDef merH fill:#e0f2fe,stroke:#0369a1,stroke-width:2px,color:#0c4a6e
  classDef merM fill:#f5f3ff,stroke:#6d28d9,stroke-width:2px,color:#4c1d95
  classDef merBlockA fill:#99f6e4,stroke:#0d9488,stroke-width:3px,color:#042f2e
  classDef merBlockH fill:#bae6fd,stroke:#1d4ed8,stroke-width:3px,color:#0c4a6e
  classDef merBlockM fill:#ddd6fe,stroke:#5b21b6,stroke-width:3px,color:#3b0764
  classDef tierRegion fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#334155

  state "Contribution [H]<br>Purpose: idea, fix, or evolution recorded<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: choose issue-first or direct PR" as H_Contrib
  state "Entry choice [H]<br>Purpose: pick intake path<br>Who: contributor<br>Wait: immediate choice<br>Next: open issue OR open direct PR" as H_Entrees
  state "Issue [H]<br>Purpose: GitHub issue (bug, feature, question, templates)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: triage by maintainers" as H_Issue
  state "Direct PR [H]<br>Purpose: PR without prior issue (small clear change or large topic)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: PR tier label by maintainer" as H_PRdir
  state "Issue triage [H]<br>Purpose: scope, labels, readiness to classify<br>Who: CoreMaintainer ± ScientificModuleExpert<br>BLOCKING: human-async — maintainer queue (typ. 1–5 business days TBD)<br>Gate: intent clarified before A–E<br>Next: ready to classify" as H_Triage
  state "PR tier label [H]<br>Purpose: tag tier or reroute if mis-scoped<br>Who: maintainer<br>BLOCKING: human-async — maintainer queue (typ. 1–3 business days TBD)<br>Next: labeled OK to tree OR reroute proposal/governance" as H_ClassPR
  state "Reroute proposal / governance [H]<br>Purpose: major algo or product policy off direct PR<br>Who: maintainer + contributor follow-up<br>BLOCKING: human-async — new issue/doc prep (weeks TBD)<br>Next: new issue then triage again" as H_Renvoi
  state "Ready to classify [H]<br>Purpose: stable intent on issue or PR<br>Who: team + contributor<br>Wait: immediate before A–E<br>Next: run A–E classification tree" as H_ReadyClass
  state "A–E tree [H]<br>Purpose: map change to Tier 0–3<br>Who: contributor / maintainer (answers)<br>Wait: minutes to days (classification)<br>Next: Q_A then branches; does not replace merge gates" as H_ArbreT
  state "Q_A [H]<br>Purpose: docs or CI config only?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 path OR continue to Q_B" as H_QA
  state "Q_B [H]<br>Purpose: refactor/bugfix with no default output impact?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 OR Q_C" as H_QB
  state "Q_C [H]<br>Purpose: default outputs / product meaning affected?<br>Who: classifier<br>Wait: short<br>Next: Tier 2 OR Q_D" as H_QC
  state "Q_D [H]<br>Purpose: new algorithm?<br>Who: classifier<br>Wait: short<br>Next: Q_D2 OR Q_E" as H_QD
  state "Q_D2 [H]<br>Purpose: experimental path, defaults unchanged?<br>Who: classifier<br>Wait: short<br>Next: Tier 1 OR Tier 2 full" as H_QD2
  state "Q_E [H]<br>Purpose: parametric bounded change OR release/policy governance?<br>Who: classifier<br>Wait: short<br>Next: Tier 1 OR Tier 3" as H_QE

  state S_T0 {
    direction TB
    state "Tier 0 entry [H]<br>Purpose: start light path (doc / no-output bug)<br>Who: contributor<br>Wait: immediate<br>Next: optional issue or PR" as H_T0_Entry
    state "Optional issue [H]<br>Purpose: repo-specific optional issue step<br>Who: contributor<br>Wait: 0 if skipped; else triage already done<br>Next: open PR" as H_T0_IssueOpt
    state "Open PR [H]<br>Purpose: PR from template<br>Who: contributor<br>Wait: contributor<br>Gate: merge blocked without CI green<br>Next: CI V0" as H_T0_PROpen
    state "CI V0 [A]<br>Purpose: tests + invariants (GitHub Actions)<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Gate: merge button off if red<br>Next: CoreM review OR fix loop" as A_T0_CI
    state "CI red [A]<br>Purpose: failing checks; fixes on PR<br>Who: contributor commits<br>BLOCKING: CI — until green rerun<br>Gate: no merge<br>Next: back to open PR" as H_T0_CIrouge
    state "CoreMaintainer review [H]<br>Purpose: one async approval on GitHub<br>Who: CoreMaintainer<br>BLOCKING: human-async — typ. 1–5 business days TBD<br>Gate: after green CI + approval<br>Next: merge" as H_T0_CoreM
    state "Merge [H]<br>Purpose: integrate to protected branch<br>Who: maintainer with rights<br>BLOCKING: human-async — maintainer action (short queue)<br>Next: end Tier 0 path" as H_T0_Merge
    H_T0_Entry --> H_T0_IssueOpt
    H_T0_IssueOpt --> H_T0_PROpen
    H_T0_PROpen --> A_T0_CI
    A_T0_CI --> H_T0_CoreM : ci_green
    A_T0_CI --> H_T0_CIrouge : ci_red
    H_T0_CIrouge --> H_T0_PROpen : push_fix
    H_T0_CoreM --> H_T0_Merge
  }

  state S_T1 {
    direction TB
    state "Tier 1 entry [H]<br>Purpose: light scientific path (V1 in PR)<br>Who: contributor<br>Wait: immediate<br>Next: optional issue or PR" as H_T1_Entry
    state "Optional issue [H]<br>Purpose: repo optional issue<br>Who: contributor<br>Wait: 0 if skipped<br>Next: open PR" as H_T1_IssueOpt
    state "Open PR [H]<br>Purpose: PR with space for V1 evidence<br>Who: contributor<br>Wait: contributor<br>Next: CI then V1 text" as H_T1_PROpen
    state "CI V0 [A]<br>Purpose: same automation gate as Tier 0<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Next: V1 justification OR fix loop" as A_T1_CI
    state "CI red [A]<br>Purpose: failing checks<br>Who: contributor<br>BLOCKING: CI — until green<br>Next: back to PR" as H_T1_CIrouge
    state "V1 justification [H]<br>Purpose: effect on outputs, fixtures, metrics in PR<br>Who: contributor<br>Wait: contributor writing (days TBD)<br>Gate: before ModExp approval<br>Next: ModuleExpert review" as H_T1_V1
    state "ModuleExpert review [H]<br>Purpose: async scientific review on GitHub<br>Who: ScientificModuleExpert<br>BLOCKING: human-async — typ. 2–10 business days TBD<br>Next: CoreMaintainer approval" as H_T1_ModX
    state "CoreMaintainer approval [H]<br>Purpose: final human gate on PR<br>Who: CoreMaintainer<br>BLOCKING: human-async — typ. 1–5 business days TBD<br>Next: merge" as H_T1_CoreM
    state "Merge [H]<br>Purpose: integrate when green + V1 + approvals<br>Who: maintainer<br>BLOCKING: human-async — maintainer action<br>Next: end Tier 1 path" as H_T1_Merge
    H_T1_Entry --> H_T1_IssueOpt
    H_T1_IssueOpt --> H_T1_PROpen
    H_T1_PROpen --> A_T1_CI
    A_T1_CI --> H_T1_V1 : ci_green
    A_T1_CI --> H_T1_CIrouge : ci_red
    H_T1_CIrouge --> H_T1_PROpen : push_fix
    H_T1_V1 --> H_T1_ModX
    H_T1_ModX --> H_T1_CoreM
    H_T1_CoreM --> H_T1_Merge
  }

  state S_T2 {
    direction TB
    state "Tier 2 entry [H]<br>Purpose: major algo / V3 / formal board track<br>Who: contributor + maintainers<br>Wait: immediate at tier boundary<br>Next: algorithm proposal issue" as H_T2_Entry
    state "Algorithm proposal issue [H]<br>Purpose: scope topic and intent<br>Who: contributor<br>Wait: contributor drafting (weeks TBD)<br>Next: optional workshop OR triage/plan" as H_T2_Proposal
    state "Workshop [M]<br>Purpose: optional alignment / datasets<br>Who: project calendar<br>BLOCKING: meeting — next slot TBD<br>Next: triage + validation plan" as M_T2_Optional
    state "Triage + validation plan [H]<br>Purpose: labels, plan on issue<br>Who: maintainers / OS lead<br>BLOCKING: human-async — typ. 3–15 business days TBD<br>Next: optional clinic OR agreed plan" as H_T2_TriagePlan
    state "Open Science clinic [M]<br>Purpose: optional algo/tier/V discussion<br>Who: project calendar<br>BLOCKING: meeting — next slot TBD<br>Next: agreed plan" as M_T2_Clinic
    state "Agreed plan [H]<br>Purpose: frozen plan tracked on issue<br>Who: team<br>Wait: short handoff<br>Next: linked PR" as H_T2_PlanOK
    state "PR linked to issue [H]<br>Purpose: explicit PR–issue link<br>Who: contributor<br>Wait: contributor<br>Next: CI" as H_T2_PRlink
    state "CI [A]<br>Purpose: V0/V1 checks as required by plan<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Next: V3 work OR fix loop" as A_T2_CI
    state "CI red [A]<br>Purpose: failing checks on Tier 2 PR<br>Who: contributor<br>BLOCKING: CI — until green<br>Next: back to linked PR" as H_T2_CIrouge
    state "V3 package [H]<br>Purpose: extended justification, report, artefacts, TDS if required<br>Who: contributor + maintainers<br>BLOCKING: human-async — days to weeks TBD<br>Gate: before board<br>Next: Tier2ReviewBoard" as H_T2_V3work
    state "Tier2ReviewBoard [M]<br>Purpose: formal scientific decision instance<br>Who: board + ESA/OS/ModExp/CoreM (per governance)<br>BLOCKING: meeting — board cadence TBD<br>Next: written decision" as M_T2_Board
    state "Written decision [H]<br>Purpose: publish merge / experimental / defer / reject<br>Who: board secretariat / maintainers<br>BLOCKING: human-async — post-meeting write-up TBD<br>Next: end Tier 2 path" as H_T2_Decision
    H_T2_Entry --> H_T2_Proposal
    H_T2_Proposal --> M_T2_Optional : optional_workshop
    H_T2_Proposal --> H_T2_TriagePlan : skip_workshop
    M_T2_Optional --> H_T2_TriagePlan
    H_T2_TriagePlan --> M_T2_Clinic : needs_clinic
    H_T2_TriagePlan --> H_T2_PlanOK : no_clinic
    M_T2_Clinic --> H_T2_PlanOK
    H_T2_PlanOK --> H_T2_PRlink
    H_T2_PRlink --> A_T2_CI
    A_T2_CI --> H_T2_V3work : ci_green
    A_T2_CI --> H_T2_CIrouge : ci_red
    H_T2_CIrouge --> H_T2_PRlink : push_fix
    H_T2_V3work --> M_T2_Board
    M_T2_Board --> H_T2_Decision
  }

  state S_T3 {
    direction TB
    state "Tier 3 entry [H]<br>Purpose: governance / policy / release track<br>Who: contributor / program<br>Wait: immediate at tier boundary<br>Next: proposal material" as H_T3_Entry
    state "Proposal doc / issue [H]<br>Purpose: pack for governance instance<br>Who: contributors / ESA TO<br>Wait: drafting (weeks TBD)<br>Next: governance meeting" as H_T3_Prop
    state "Governance instance [M]<br>Purpose: formal ESA governance decision forum<br>Who: ESA + stakeholders<br>BLOCKING: meeting — cadence or ad hoc TBD<br>Next: recorded decision" as M_T3_Gov
    state "Recorded ESA decision [H]<br>Purpose: written record of outcome<br>Who: ESA / secretariat<br>BLOCKING: human-async — post-meeting TBD<br>Gate: if yes → implementation chain<br>Next: implementation PR (if approved)" as H_T3_ESA
    state "Implementation PR [H]<br>Purpose: branch / PR / release work per decision<br>Who: contributor + maintainers<br>Wait: contributor/engineering<br>Next: CI (Tier-2-class gate)" as H_T3_ImplPR
    state "CI [A]<br>Purpose: same class of gate as Tier 2 on implementation<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Next: Tier 2 parity checks OR fix loop" as A_T3_CI
    state "CI red [A]<br>Purpose: fix implementation PR until green<br>Who: contributor<br>BLOCKING: CI — until green<br>Next: back to implementation PR" as H_T3_CIrouge
    state "Tier 2 equivalent bar [H]<br>Purpose: meet at least Tier 2 evidence (V3 parity, traceability, board outcomes as required)<br>Who: maintainers / reviewers per decision<br>BLOCKING: human-async — until sign-off TBD<br>Next: ESA extra tests" as H_T3_T2Equivalent
    state "ESA extra tests [H]<br>Purpose: validation/tests explicitly agreed in ESA decision<br>Who: project + ESA as applicable<br>BLOCKING: human-async or CI sub-loop per decision TBD<br>Next: complete (merge/release)" as H_T3_ESAExtraTests
    state "Complete [H]<br>Purpose: merge, release, comms per decision<br>Who: maintainer / release manager<br>BLOCKING: human-async — final actions TBD<br>Next: end Tier 3 path" as H_T3_Complete
    H_T3_Entry --> H_T3_Prop
    H_T3_Prop --> M_T3_Gov
    M_T3_Gov --> H_T3_ESA
    H_T3_ESA --> H_T3_ImplPR : esa_approval_yes
    H_T3_ImplPR --> A_T3_CI
    A_T3_CI --> H_T3_T2Equivalent : ci_green
    A_T3_CI --> H_T3_CIrouge : ci_red
    H_T3_CIrouge --> H_T3_ImplPR : push_fix
    H_T3_T2Equivalent --> H_T3_ESAExtraTests
    H_T3_ESAExtraTests --> H_T3_Complete
  }

  note right of S_T3
    After esa_approval_yes: CI loop, Tier 2 equivalent bar,
    then ESA-agreed extra tests before complete.
    If ESA does not approve, stop or replan (not shown).
  end note

  [*] --> H_Contrib
  H_Contrib --> H_Entrees
  H_Entrees --> H_Issue
  H_Entrees --> H_PRdir
  H_Issue --> H_Triage
  H_Triage --> H_ReadyClass
  H_PRdir --> H_ClassPR
  H_ClassPR --> H_Renvoi : algo_or_policy_on_PR
  H_ClassPR --> H_ReadyClass : labeled_ok
  H_Renvoi --> H_Issue
  H_ReadyClass --> H_ArbreT
  H_ArbreT --> H_QA
  H_QA --> H_QB : not_doc_ci_only
  H_QA --> H_T0_Entry : guard_doc_ci_only
  H_QB --> H_T0_Entry : guard_no_output_impact
  H_QB --> H_QC : output_may_change
  H_QC --> H_T2_Entry : guard_output_impact
  H_QC --> H_QD : no_output_impact_continue
  H_QD --> H_QD2 : new_algo_yes
  H_QD --> H_QE : new_algo_no
  H_QD2 --> H_T1_Entry : experimental_ok_T1
  H_QD2 --> H_T2_Entry : full_T2_required
  H_QE --> H_T1_Entry : parametric_T1
  H_QE --> H_T3_Entry : policy_governance_T3

  H_T0_Merge --> [*]
  H_T1_Merge --> [*]
  H_T2_Decision --> [*]
  H_T3_Complete --> [*]

  class H_Contrib,H_Entrees,H_Issue,H_PRdir,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2,H_QE merH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen merH
  class H_T1_Entry,H_T1_IssueOpt,H_T1_PROpen,H_T1_V1 merH
  class H_T2_Entry,H_T2_Proposal,H_T2_PlanOK,H_T2_PRlink merH
  class H_T3_Entry,H_T3_Prop,H_T3_ImplPR merH
  class H_Triage,H_ClassPR,H_Renvoi,H_T0_CoreM,H_T0_Merge merBlockH
  class H_T1_ModX,H_T1_CoreM,H_T1_Merge merBlockH
  class H_T2_TriagePlan,H_T2_V3work,H_T2_Decision merBlockH
  class H_T3_ESA,H_T3_T2Equivalent,H_T3_ESAExtraTests,H_T3_Complete merBlockH
  class A_T0_CI,A_T1_CI,A_T2_CI,A_T3_CI merBlockA
  class H_T0_CIrouge,H_T1_CIrouge,H_T2_CIrouge,H_T3_CIrouge merBlockA
  class M_T2_Optional,M_T2_Clinic,M_T2_Board,M_T3_Gov merBlockM
  class S_T0,S_T1,S_T2,S_T3 tierRegion
```

---
## `open_science_scenarios/README_SCENARIOS_STATE.md`

_(Markdown source — see file in repo; not rendered as Mermaid.)_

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

---
## `open_science_scenarios/scenario_01_documentation_T0.mmd`

```mermaid
%% Case 1 — Documentation / CI-only (Tier 0 zoom)
%% classDef / class / labels synced with open_science_scenarios_global_state.mmd as of 2026-03-27
%%
%% Zoom-only edge labels: issue_first_doc and direct_PR_doc (not on global) illustrate the two
%% intake paths for this narrative; all other guards match the global diagram.

stateDiagram-v2
  direction TB

  classDef merA fill:#ccfbf1,stroke:#0f766e,stroke-width:2px,color:#134e4a
  classDef merH fill:#e0f2fe,stroke:#0369a1,stroke-width:2px,color:#0c4a6e
  classDef merM fill:#f5f3ff,stroke:#6d28d9,stroke-width:2px,color:#4c1d95
  classDef merBlockA fill:#99f6e4,stroke:#0d9488,stroke-width:3px,color:#042f2e
  classDef merBlockH fill:#bae6fd,stroke:#1d4ed8,stroke-width:3px,color:#0c4a6e
  classDef merBlockM fill:#ddd6fe,stroke:#5b21b6,stroke-width:3px,color:#3b0764
  classDef tierRegion fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#334155

  state "Contribution [H]<br>Purpose: idea, fix, or evolution recorded<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: choose issue-first or direct PR" as H_Contrib
  state "Entry choice [H]<br>Purpose: pick intake path<br>Who: contributor<br>Wait: immediate choice<br>Next: open issue OR open direct PR" as H_Entrees
  state "Issue [H]<br>Purpose: GitHub issue (bug, feature, question, templates)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: triage by maintainers" as H_Issue
  state "Direct PR [H]<br>Purpose: PR without prior issue (small clear change or large topic)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: PR tier label by maintainer" as H_PRdir
  state "Issue triage [H]<br>Purpose: scope, labels, readiness to classify<br>Who: CoreMaintainer ± ScientificModuleExpert<br>BLOCKING: human-async — maintainer queue (typ. 1–5 business days TBD)<br>Gate: intent clarified before A–E<br>Next: ready to classify" as H_Triage
  state "PR tier label [H]<br>Purpose: tag tier or reroute if mis-scoped<br>Who: maintainer<br>BLOCKING: human-async — maintainer queue (typ. 1–3 business days TBD)<br>Next: labeled OK to tree OR reroute proposal/governance" as H_ClassPR
  state "Reroute proposal / governance [H]<br>Purpose: major algo or product policy off direct PR<br>Who: maintainer + contributor follow-up<br>BLOCKING: human-async — new issue/doc prep (weeks TBD)<br>Next: new issue then triage again" as H_Renvoi
  state "Ready to classify [H]<br>Purpose: stable intent on issue or PR<br>Who: team + contributor<br>Wait: immediate before A–E<br>Next: run A–E classification tree" as H_ReadyClass
  state "A–E tree [H]<br>Purpose: map change to Tier 0–3<br>Who: contributor / maintainer (answers)<br>Wait: minutes to days (classification)<br>Next: Q_A then branches; does not replace merge gates" as H_ArbreT
  state "Q_A [H]<br>Purpose: docs or CI config only?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 path OR continue to Q_B" as H_QA

  state S_T0 {
    direction TB
    state "Tier 0 entry [H]<br>Purpose: start light path (doc / no-output bug)<br>Who: contributor<br>Wait: immediate<br>Next: optional issue or PR" as H_T0_Entry
    state "Optional issue [H]<br>Purpose: repo-specific optional issue step<br>Who: contributor<br>Wait: 0 if skipped; else triage already done<br>Next: open PR" as H_T0_IssueOpt
    state "Open PR [H]<br>Purpose: PR from template<br>Who: contributor<br>Wait: contributor<br>Gate: merge blocked without CI green<br>Next: CI V0" as H_T0_PROpen
    state "CI V0 [A]<br>Purpose: tests + invariants (GitHub Actions)<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Gate: merge button off if red<br>Next: CoreM review OR fix loop" as A_T0_CI
    state "CI red [A]<br>Purpose: failing checks; fixes on PR<br>Who: contributor commits<br>BLOCKING: CI — until green rerun<br>Gate: no merge<br>Next: back to open PR" as H_T0_CIrouge
    state "CoreMaintainer review [H]<br>Purpose: one async approval on GitHub<br>Who: CoreMaintainer<br>BLOCKING: human-async — typ. 1–5 business days TBD<br>Gate: after green CI + approval<br>Next: merge" as H_T0_CoreM
    state "Merge [H]<br>Purpose: integrate to protected branch<br>Who: maintainer with rights<br>BLOCKING: human-async — maintainer action (short queue)<br>Next: end Tier 0 path" as H_T0_Merge
    H_T0_Entry --> H_T0_IssueOpt
    H_T0_IssueOpt --> H_T0_PROpen
    H_T0_PROpen --> A_T0_CI
    A_T0_CI --> H_T0_CoreM : ci_green
    A_T0_CI --> H_T0_CIrouge : ci_red
    H_T0_CIrouge --> H_T0_PROpen : push_fix
    H_T0_CoreM --> H_T0_Merge
  }

  [*] --> H_Contrib
  H_Contrib --> H_Entrees
  H_Entrees --> H_Issue : issue_first_doc
  H_Entrees --> H_PRdir : direct_PR_doc
  H_Issue --> H_Triage
  H_Triage --> H_ReadyClass
  H_PRdir --> H_ClassPR
  H_ClassPR --> H_Renvoi : algo_or_policy_on_PR
  H_ClassPR --> H_ReadyClass : labeled_ok
  H_Renvoi --> H_Issue
  H_ReadyClass --> H_ArbreT
  H_ArbreT --> H_QA
  H_QA --> H_T0_Entry : guard_doc_ci_only
  H_T0_Merge --> [*]

  note right of H_QA
    If not docs/CI-only (not_doc_ci_only), continue Q_B… on
    open_science_scenarios_global_state.mmd
  end note

  class H_Contrib,H_Entrees,H_Issue,H_PRdir,H_ReadyClass,H_ArbreT,H_QA merH
  class H_Triage,H_ClassPR,H_Renvoi,H_T0_CoreM,H_T0_Merge merBlockH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen merH
  class A_T0_CI merBlockA
  class H_T0_CIrouge merBlockA
  class S_T0 tierRegion
```

---
## `open_science_scenarios/scenario_02_issue_T0_bug_sans_sortie.mmd`

```mermaid
%% Case 2 — GitHub issue path, Tier 0 bugfix (no default output impact)
%% classDef / class / labels synced with open_science_scenarios_global_state.mmd as of 2026-03-27

stateDiagram-v2
  direction TB

  classDef merA fill:#ccfbf1,stroke:#0f766e,stroke-width:2px,color:#134e4a
  classDef merH fill:#e0f2fe,stroke:#0369a1,stroke-width:2px,color:#0c4a6e
  classDef merM fill:#f5f3ff,stroke:#6d28d9,stroke-width:2px,color:#4c1d95
  classDef merBlockA fill:#99f6e4,stroke:#0d9488,stroke-width:3px,color:#042f2e
  classDef merBlockH fill:#bae6fd,stroke:#1d4ed8,stroke-width:3px,color:#0c4a6e
  classDef merBlockM fill:#ddd6fe,stroke:#5b21b6,stroke-width:3px,color:#3b0764
  classDef tierRegion fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#334155

  state "Contribution [H]<br>Purpose: idea, fix, or evolution recorded<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: choose issue-first or direct PR" as H_Contrib
  state "Entry choice [H]<br>Purpose: pick intake path<br>Who: contributor<br>Wait: immediate choice<br>Next: open issue OR open direct PR" as H_Entrees
  state "Issue [H]<br>Purpose: GitHub issue (bug, feature, question, templates)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: triage by maintainers" as H_Issue
  state "Issue triage [H]<br>Purpose: scope, labels, readiness to classify<br>Who: CoreMaintainer ± ScientificModuleExpert<br>BLOCKING: human-async — maintainer queue (typ. 1–5 business days TBD)<br>Gate: intent clarified before A–E<br>Next: ready to classify" as H_Triage
  state "Ready to classify [H]<br>Purpose: stable intent on issue or PR<br>Who: team + contributor<br>Wait: immediate before A–E<br>Next: run A–E classification tree" as H_ReadyClass
  state "A–E tree [H]<br>Purpose: map change to Tier 0–3<br>Who: contributor / maintainer (answers)<br>Wait: minutes to days (classification)<br>Next: Q_A then branches; does not replace merge gates" as H_ArbreT
  state "Q_A [H]<br>Purpose: docs or CI config only?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 path OR continue to Q_B" as H_QA
  state "Q_B [H]<br>Purpose: refactor/bugfix with no default output impact?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 OR Q_C" as H_QB

  state S_T0 {
    direction TB
    state "Tier 0 entry [H]<br>Purpose: start light path (doc / no-output bug)<br>Who: contributor<br>Wait: immediate<br>Next: optional issue or PR" as H_T0_Entry
    state "Optional issue [H]<br>Purpose: repo-specific optional issue step<br>Who: contributor<br>Wait: 0 if skipped; else triage already done<br>Next: open PR" as H_T0_IssueOpt
    state "Open PR [H]<br>Purpose: PR from template<br>Who: contributor<br>Wait: contributor<br>Gate: merge blocked without CI green<br>Next: CI V0" as H_T0_PROpen
    state "CI V0 [A]<br>Purpose: tests + invariants (GitHub Actions)<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Gate: merge button off if red<br>Next: CoreM review OR fix loop" as A_T0_CI
    state "CI red [A]<br>Purpose: failing checks; fixes on PR<br>Who: contributor commits<br>BLOCKING: CI — until green rerun<br>Gate: no merge<br>Next: back to open PR" as H_T0_CIrouge
    state "CoreMaintainer review [H]<br>Purpose: one async approval on GitHub<br>Who: CoreMaintainer<br>BLOCKING: human-async — typ. 1–5 business days TBD<br>Gate: after green CI + approval<br>Next: merge" as H_T0_CoreM
    state "Merge [H]<br>Purpose: integrate to protected branch<br>Who: maintainer with rights<br>BLOCKING: human-async — maintainer action (short queue)<br>Next: end Tier 0 path" as H_T0_Merge
    H_T0_Entry --> H_T0_IssueOpt
    H_T0_IssueOpt --> H_T0_PROpen
    H_T0_PROpen --> A_T0_CI
    A_T0_CI --> H_T0_CoreM : ci_green
    A_T0_CI --> H_T0_CIrouge : ci_red
    H_T0_CIrouge --> H_T0_PROpen : push_fix
    H_T0_CoreM --> H_T0_Merge
  }

  [*] --> H_Contrib
  H_Contrib --> H_Entrees
  H_Entrees --> H_Issue
  H_Issue --> H_Triage
  H_Triage --> H_ReadyClass
  H_ReadyClass --> H_ArbreT
  H_ArbreT --> H_QA
  H_QA --> H_QB : not_doc_ci_only
  H_QB --> H_T0_Entry : guard_no_output_impact
  H_T0_Merge --> [*]

  note right of H_QB
    If outputs may change (output_may_change), continue Q_C on
    open_science_scenarios_global_state.mmd. If doc/CI-only at Q_A, Tier 0 via guard_doc_ci_only (case 1).
  end note

  class H_Contrib,H_Entrees,H_Issue,H_ReadyClass,H_ArbreT,H_QA,H_QB merH
  class H_Triage,H_T0_CoreM,H_T0_Merge merBlockH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen merH
  class A_T0_CI merBlockA
  class H_T0_CIrouge merBlockA
  class S_T0 tierRegion
```

---
## `open_science_scenarios/scenario_03_issue_T1_impact_sorties.mmd`

```mermaid
%% Case 3 — Tier 1: output impact / V1 (parametric_T1 or experimental_ok_T1)
%% classDef / class / labels synced with open_science_scenarios_global_state.mmd as of 2026-03-27

stateDiagram-v2
  direction TB

  classDef merA fill:#ccfbf1,stroke:#0f766e,stroke-width:2px,color:#134e4a
  classDef merH fill:#e0f2fe,stroke:#0369a1,stroke-width:2px,color:#0c4a6e
  classDef merM fill:#f5f3ff,stroke:#6d28d9,stroke-width:2px,color:#4c1d95
  classDef merBlockA fill:#99f6e4,stroke:#0d9488,stroke-width:3px,color:#042f2e
  classDef merBlockH fill:#bae6fd,stroke:#1d4ed8,stroke-width:3px,color:#0c4a6e
  classDef merBlockM fill:#ddd6fe,stroke:#5b21b6,stroke-width:3px,color:#3b0764
  classDef tierRegion fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#334155

  state "Contribution [H]<br>Purpose: idea, fix, or evolution recorded<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: choose issue-first or direct PR" as H_Contrib
  state "Entry choice [H]<br>Purpose: pick intake path<br>Who: contributor<br>Wait: immediate choice<br>Next: open issue OR open direct PR" as H_Entrees
  state "Issue [H]<br>Purpose: GitHub issue (bug, feature, question, templates)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: triage by maintainers" as H_Issue
  state "Issue triage [H]<br>Purpose: scope, labels, readiness to classify<br>Who: CoreMaintainer ± ScientificModuleExpert<br>BLOCKING: human-async — maintainer queue (typ. 1–5 business days TBD)<br>Gate: intent clarified before A–E<br>Next: ready to classify" as H_Triage
  state "Ready to classify [H]<br>Purpose: stable intent on issue or PR<br>Who: team + contributor<br>Wait: immediate before A–E<br>Next: run A–E classification tree" as H_ReadyClass
  state "A–E tree [H]<br>Purpose: map change to Tier 0–3<br>Who: contributor / maintainer (answers)<br>Wait: minutes to days (classification)<br>Next: Q_A then branches; does not replace merge gates" as H_ArbreT
  state "Q_A [H]<br>Purpose: docs or CI config only?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 path OR continue to Q_B" as H_QA
  state "Q_B [H]<br>Purpose: refactor/bugfix with no default output impact?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 OR Q_C" as H_QB
  state "Q_C [H]<br>Purpose: default outputs / product meaning affected?<br>Who: classifier<br>Wait: short<br>Next: Tier 2 OR Q_D" as H_QC
  state "Q_D [H]<br>Purpose: new algorithm?<br>Who: classifier<br>Wait: short<br>Next: Q_D2 OR Q_E" as H_QD
  state "Q_D2 [H]<br>Purpose: experimental path, defaults unchanged?<br>Who: classifier<br>Wait: short<br>Next: Tier 1 OR Tier 2 full" as H_QD2
  state "Q_E [H]<br>Purpose: parametric bounded change OR release/policy governance?<br>Who: classifier<br>Wait: short<br>Next: Tier 1 OR Tier 3" as H_QE

  state S_T1 {
    direction TB
    state "Tier 1 entry [H]<br>Purpose: light scientific path (V1 in PR)<br>Who: contributor<br>Wait: immediate<br>Next: optional issue or PR" as H_T1_Entry
    state "Optional issue [H]<br>Purpose: repo optional issue<br>Who: contributor<br>Wait: 0 if skipped<br>Next: open PR" as H_T1_IssueOpt
    state "Open PR [H]<br>Purpose: PR with space for V1 evidence<br>Who: contributor<br>Wait: contributor<br>Next: CI then V1 text" as H_T1_PROpen
    state "CI V0 [A]<br>Purpose: same automation gate as Tier 0<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Next: V1 justification OR fix loop" as A_T1_CI
    state "CI red [A]<br>Purpose: failing checks<br>Who: contributor<br>BLOCKING: CI — until green<br>Next: back to PR" as H_T1_CIrouge
    state "V1 justification [H]<br>Purpose: effect on outputs, fixtures, metrics in PR<br>Who: contributor<br>Wait: contributor writing (days TBD)<br>Gate: before ModExp approval<br>Next: ModuleExpert review" as H_T1_V1
    state "ModuleExpert review [H]<br>Purpose: async scientific review on GitHub<br>Who: ScientificModuleExpert<br>BLOCKING: human-async — typ. 2–10 business days TBD<br>Next: CoreMaintainer approval" as H_T1_ModX
    state "CoreMaintainer approval [H]<br>Purpose: final human gate on PR<br>Who: CoreMaintainer<br>BLOCKING: human-async — typ. 1–5 business days TBD<br>Next: merge" as H_T1_CoreM
    state "Merge [H]<br>Purpose: integrate when green + V1 + approvals<br>Who: maintainer<br>BLOCKING: human-async — maintainer action<br>Next: end Tier 1 path" as H_T1_Merge
    H_T1_Entry --> H_T1_IssueOpt
    H_T1_IssueOpt --> H_T1_PROpen
    H_T1_PROpen --> A_T1_CI
    A_T1_CI --> H_T1_V1 : ci_green
    A_T1_CI --> H_T1_CIrouge : ci_red
    H_T1_CIrouge --> H_T1_PROpen : push_fix
    H_T1_V1 --> H_T1_ModX
    H_T1_ModX --> H_T1_CoreM
    H_T1_CoreM --> H_T1_Merge
  }

  note right of H_QC
    guard_output_impact → Tier 2 entry (case 4) on
    open_science_scenarios_global_state.mmd — not shown in this zoom.
  end note

  note right of S_T1
    V1 may iterate (draft / review) without changing global topology.
  end note

  note right of H_QE
    policy_governance_T3 → Tier 3 (case 5), not shown here.
  end note

  [*] --> H_Contrib
  H_Contrib --> H_Entrees
  H_Entrees --> H_Issue
  H_Issue --> H_Triage
  H_Triage --> H_ReadyClass
  H_ReadyClass --> H_ArbreT
  H_ArbreT --> H_QA
  H_QA --> H_QB : not_doc_ci_only
  H_QB --> H_QC : output_may_change
  H_QC --> H_QD : no_output_impact_continue
  H_QD --> H_QD2 : new_algo_yes
  H_QD --> H_QE : new_algo_no
  H_QD2 --> H_T1_Entry : experimental_ok_T1
  H_QE --> H_T1_Entry : parametric_T1
  H_T1_Merge --> [*]

  class H_Contrib,H_Entrees,H_Issue,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2,H_QE merH
  class H_Triage merBlockH
  class H_T1_Entry,H_T1_IssueOpt,H_T1_PROpen,H_T1_V1 merH
  class H_T1_ModX,H_T1_CoreM,H_T1_Merge merBlockH
  class A_T1_CI merBlockA
  class H_T1_CIrouge merBlockA
  class S_T1 tierRegion
```

---
## `open_science_scenarios/scenario_04_T2_algo_majeur.mmd`

```mermaid
%% Case 4 — Tier 2: major algorithm / V3 / Tier2ReviewBoard
%% classDef / class / labels synced with open_science_scenarios_global_state.mmd as of 2026-03-27

stateDiagram-v2
  direction TB

  classDef merA fill:#ccfbf1,stroke:#0f766e,stroke-width:2px,color:#134e4a
  classDef merH fill:#e0f2fe,stroke:#0369a1,stroke-width:2px,color:#0c4a6e
  classDef merM fill:#f5f3ff,stroke:#6d28d9,stroke-width:2px,color:#4c1d95
  classDef merBlockA fill:#99f6e4,stroke:#0d9488,stroke-width:3px,color:#042f2e
  classDef merBlockH fill:#bae6fd,stroke:#1d4ed8,stroke-width:3px,color:#0c4a6e
  classDef merBlockM fill:#ddd6fe,stroke:#5b21b6,stroke-width:3px,color:#3b0764
  classDef tierRegion fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#334155

  state "Contribution [H]<br>Purpose: idea, fix, or evolution recorded<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: choose issue-first or direct PR" as H_Contrib
  state "Entry choice [H]<br>Purpose: pick intake path<br>Who: contributor<br>Wait: immediate choice<br>Next: open issue OR open direct PR" as H_Entrees
  state "Issue [H]<br>Purpose: GitHub issue (bug, feature, question, templates)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: triage by maintainers" as H_Issue
  state "Issue triage [H]<br>Purpose: scope, labels, readiness to classify<br>Who: CoreMaintainer ± ScientificModuleExpert<br>BLOCKING: human-async — maintainer queue (typ. 1–5 business days TBD)<br>Gate: intent clarified before A–E<br>Next: ready to classify" as H_Triage
  state "Ready to classify [H]<br>Purpose: stable intent on issue or PR<br>Who: team + contributor<br>Wait: immediate before A–E<br>Next: run A–E classification tree" as H_ReadyClass
  state "A–E tree [H]<br>Purpose: map change to Tier 0–3<br>Who: contributor / maintainer (answers)<br>Wait: minutes to days (classification)<br>Next: Q_A then branches; does not replace merge gates" as H_ArbreT
  state "Q_A [H]<br>Purpose: docs or CI config only?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 path OR continue to Q_B" as H_QA
  state "Q_B [H]<br>Purpose: refactor/bugfix with no default output impact?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 OR Q_C" as H_QB
  state "Q_C [H]<br>Purpose: default outputs / product meaning affected?<br>Who: classifier<br>Wait: short<br>Next: Tier 2 OR Q_D" as H_QC
  state "Q_D [H]<br>Purpose: new algorithm?<br>Who: classifier<br>Wait: short<br>Next: Q_D2 OR Q_E" as H_QD
  state "Q_D2 [H]<br>Purpose: experimental path, defaults unchanged?<br>Who: classifier<br>Wait: short<br>Next: Tier 1 OR Tier 2 full" as H_QD2

  state S_T2 {
    direction TB
    state "Tier 2 entry [H]<br>Purpose: major algo / V3 / formal board track<br>Who: contributor + maintainers<br>Wait: immediate at tier boundary<br>Next: algorithm proposal issue" as H_T2_Entry
    state "Algorithm proposal issue [H]<br>Purpose: scope topic and intent<br>Who: contributor<br>Wait: contributor drafting (weeks TBD)<br>Next: optional workshop OR triage/plan" as H_T2_Proposal
    state "Workshop [M]<br>Purpose: optional alignment / datasets<br>Who: project calendar<br>BLOCKING: meeting — next slot TBD<br>Next: triage + validation plan" as M_T2_Optional
    state "Triage + validation plan [H]<br>Purpose: labels, plan on issue<br>Who: maintainers / OS lead<br>BLOCKING: human-async — typ. 3–15 business days TBD<br>Next: optional clinic OR agreed plan" as H_T2_TriagePlan
    state "Open Science clinic [M]<br>Purpose: optional algo/tier/V discussion<br>Who: project calendar<br>BLOCKING: meeting — next slot TBD<br>Next: agreed plan" as M_T2_Clinic
    state "Agreed plan [H]<br>Purpose: frozen plan tracked on issue<br>Who: team<br>Wait: short handoff<br>Next: linked PR" as H_T2_PlanOK
    state "PR linked to issue [H]<br>Purpose: explicit PR–issue link<br>Who: contributor<br>Wait: contributor<br>Next: CI" as H_T2_PRlink
    state "CI [A]<br>Purpose: V0/V1 checks as required by plan<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Next: V3 work OR fix loop" as A_T2_CI
    state "CI red [A]<br>Purpose: failing checks on Tier 2 PR<br>Who: contributor<br>BLOCKING: CI — until green<br>Next: back to linked PR" as H_T2_CIrouge
    state "V3 package [H]<br>Purpose: extended justification, report, artefacts, TDS if required<br>Who: contributor + maintainers<br>BLOCKING: human-async — days to weeks TBD<br>Gate: before board<br>Next: Tier2ReviewBoard" as H_T2_V3work
    state "Tier2ReviewBoard [M]<br>Purpose: formal scientific decision instance<br>Who: board + ESA/OS/ModExp/CoreM (per governance)<br>BLOCKING: meeting — board cadence TBD<br>Next: written decision" as M_T2_Board
    state "Written decision [H]<br>Purpose: publish merge / experimental / defer / reject<br>Who: board secretariat / maintainers<br>BLOCKING: human-async — post-meeting write-up TBD<br>Next: end Tier 2 path" as H_T2_Decision
    H_T2_Entry --> H_T2_Proposal
    H_T2_Proposal --> M_T2_Optional : optional_workshop
    H_T2_Proposal --> H_T2_TriagePlan : skip_workshop
    M_T2_Optional --> H_T2_TriagePlan
    H_T2_TriagePlan --> M_T2_Clinic : needs_clinic
    H_T2_TriagePlan --> H_T2_PlanOK : no_clinic
    M_T2_Clinic --> H_T2_PlanOK
    H_T2_PlanOK --> H_T2_PRlink
    H_T2_PRlink --> A_T2_CI
    A_T2_CI --> H_T2_V3work : ci_green
    A_T2_CI --> H_T2_CIrouge : ci_red
    H_T2_CIrouge --> H_T2_PRlink : push_fix
    H_T2_V3work --> M_T2_Board
    M_T2_Board --> H_T2_Decision
  }

  [*] --> H_Contrib
  H_Contrib --> H_Entrees
  H_Entrees --> H_Issue
  H_Issue --> H_Triage
  H_Triage --> H_ReadyClass
  H_ReadyClass --> H_ArbreT
  H_ArbreT --> H_QA
  H_QA --> H_QB : not_doc_ci_only
  H_QB --> H_QC : output_may_change
  H_QC --> H_T2_Entry : guard_output_impact
  H_QC --> H_QD : no_output_impact_continue
  H_QD --> H_QD2 : new_algo_yes
  H_QD2 --> H_T2_Entry : full_T2_required
  H_T2_Decision --> [*]

  note right of H_T2_Decision
    Typical board outcomes: merge, experimental under conditions,
    defer, reject — see plan A5 and decision issue.
  end note

  class H_Contrib,H_Entrees,H_Issue,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2 merH
  class H_Triage merBlockH
  class H_T2_Entry,H_T2_Proposal,H_T2_PlanOK,H_T2_PRlink merH
  class H_T2_TriagePlan,H_T2_V3work,H_T2_Decision merBlockH
  class A_T2_CI merBlockA
  class H_T2_CIrouge merBlockA
  class M_T2_Optional,M_T2_Clinic,M_T2_Board merBlockM
  class S_T2 tierRegion
```

---
## `open_science_scenarios/scenario_05_T3_nouvel_algo_gouvernance.mmd`

```mermaid
%% Case 5 — Tier 3 zoom: policy_governance_T3 (governance / policy / release track)
%% Filename retains "nouvel_algo" for history; this diagram is the Q_E → policy_governance_T3 entry.
%% classDef / class / labels synced with open_science_scenarios_global_state.mmd as of 2026-03-27

stateDiagram-v2
  direction TB

  classDef merA fill:#ccfbf1,stroke:#0f766e,stroke-width:2px,color:#134e4a
  classDef merH fill:#e0f2fe,stroke:#0369a1,stroke-width:2px,color:#0c4a6e
  classDef merM fill:#f5f3ff,stroke:#6d28d9,stroke-width:2px,color:#4c1d95
  classDef merBlockA fill:#99f6e4,stroke:#0d9488,stroke-width:3px,color:#042f2e
  classDef merBlockH fill:#bae6fd,stroke:#1d4ed8,stroke-width:3px,color:#0c4a6e
  classDef merBlockM fill:#ddd6fe,stroke:#5b21b6,stroke-width:3px,color:#3b0764
  classDef tierRegion fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#334155

  state "Contribution [H]<br>Purpose: idea, fix, or evolution recorded<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: choose issue-first or direct PR" as H_Contrib
  state "Entry choice [H]<br>Purpose: pick intake path<br>Who: contributor<br>Wait: immediate choice<br>Next: open issue OR open direct PR" as H_Entrees
  state "Issue [H]<br>Purpose: GitHub issue (bug, feature, question, templates)<br>Who: contributor<br>Wait: contributor (no external queue)<br>Next: triage by maintainers" as H_Issue
  state "Issue triage [H]<br>Purpose: scope, labels, readiness to classify<br>Who: CoreMaintainer ± ScientificModuleExpert<br>BLOCKING: human-async — maintainer queue (typ. 1–5 business days TBD)<br>Gate: intent clarified before A–E<br>Next: ready to classify" as H_Triage
  state "Ready to classify [H]<br>Purpose: stable intent on issue or PR<br>Who: team + contributor<br>Wait: immediate before A–E<br>Next: run A–E classification tree" as H_ReadyClass
  state "A–E tree [H]<br>Purpose: map change to Tier 0–3<br>Who: contributor / maintainer (answers)<br>Wait: minutes to days (classification)<br>Next: Q_A then branches; does not replace merge gates" as H_ArbreT
  state "Q_A [H]<br>Purpose: docs or CI config only?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 path OR continue to Q_B" as H_QA
  state "Q_B [H]<br>Purpose: refactor/bugfix with no default output impact?<br>Who: classifier<br>Wait: short<br>Next: Tier 0 OR Q_C" as H_QB
  state "Q_C [H]<br>Purpose: default outputs / product meaning affected?<br>Who: classifier<br>Wait: short<br>Next: Tier 2 OR Q_D" as H_QC
  state "Q_D [H]<br>Purpose: new algorithm?<br>Who: classifier<br>Wait: short<br>Next: Q_D2 OR Q_E" as H_QD
  state "Q_E [H]<br>Purpose: parametric bounded change OR release/policy governance?<br>Who: classifier<br>Wait: short<br>Next: Tier 1 OR Tier 3" as H_QE

  state S_T3 {
    direction TB
    state "Tier 3 entry [H]<br>Purpose: governance / policy / release track<br>Who: contributor / program<br>Wait: immediate at tier boundary<br>Next: proposal material" as H_T3_Entry
    state "Proposal doc / issue [H]<br>Purpose: pack for governance instance<br>Who: contributors / ESA TO<br>Wait: drafting (weeks TBD)<br>Next: governance meeting" as H_T3_Prop
    state "Governance instance [M]<br>Purpose: formal ESA governance decision forum<br>Who: ESA + stakeholders<br>BLOCKING: meeting — cadence or ad hoc TBD<br>Next: recorded decision" as M_T3_Gov
    state "Recorded ESA decision [H]<br>Purpose: written record of outcome<br>Who: ESA / secretariat<br>BLOCKING: human-async — post-meeting TBD<br>Gate: if yes → implementation chain<br>Next: implementation PR (if approved)" as H_T3_ESA
    state "Implementation PR [H]<br>Purpose: branch / PR / release work per decision<br>Who: contributor + maintainers<br>Wait: contributor/engineering<br>Next: CI (Tier-2-class gate)" as H_T3_ImplPR
    state "CI [A]<br>Purpose: same class of gate as Tier 2 on implementation<br>Who: automation<br>BLOCKING: CI — typ. minutes to ~1 h TBD<br>Next: Tier 2 parity checks OR fix loop" as A_T3_CI
    state "CI red [A]<br>Purpose: fix implementation PR until green<br>Who: contributor<br>BLOCKING: CI — until green<br>Next: back to implementation PR" as H_T3_CIrouge
    state "Tier 2 equivalent bar [H]<br>Purpose: meet at least Tier 2 evidence (V3 parity, traceability, board outcomes as required)<br>Who: maintainers / reviewers per decision<br>BLOCKING: human-async — until sign-off TBD<br>Next: ESA extra tests" as H_T3_T2Equivalent
    state "ESA extra tests [H]<br>Purpose: validation/tests explicitly agreed in ESA decision<br>Who: project + ESA as applicable<br>BLOCKING: human-async or CI sub-loop per decision TBD<br>Next: complete (merge/release)" as H_T3_ESAExtraTests
    state "Complete [H]<br>Purpose: merge, release, comms per decision<br>Who: maintainer / release manager<br>BLOCKING: human-async — final actions TBD<br>Next: end Tier 3 path" as H_T3_Complete
    H_T3_Entry --> H_T3_Prop
    H_T3_Prop --> M_T3_Gov
    M_T3_Gov --> H_T3_ESA
    H_T3_ESA --> H_T3_ImplPR : esa_approval_yes
    H_T3_ImplPR --> A_T3_CI
    A_T3_CI --> H_T3_T2Equivalent : ci_green
    A_T3_CI --> H_T3_CIrouge : ci_red
    H_T3_CIrouge --> H_T3_ImplPR : push_fix
    H_T3_T2Equivalent --> H_T3_ESAExtraTests
    H_T3_ESAExtraTests --> H_T3_Complete
  }

  note right of S_T3
    After esa_approval_yes: CI loop, Tier 2 equivalent bar,
    then ESA-agreed extra tests before complete.
    If ESA does not approve, stop or replan (not shown).
  end note

  note right of H_T3_T2Equivalent
    At least Tier 2 parity: CI green, V3-level evidence,
    board traceability as recorded in the ESA decision.
  end note

  note right of H_T3_ESAExtraTests
    Plus tests / checks explicitly agreed with ESA
    (may include automated and human steps).
  end note

  note right of M_T3_Gov
    Scientific dossier and Tier 2 board often precede
    or accompany the policy decision.
  end note

  note left of H_QE
    Other Q_E exit: parametric_T1 → Tier 1 (case 3), not shown here.
  end note

  [*] --> H_Contrib
  H_Contrib --> H_Entrees
  H_Entrees --> H_Issue
  H_Issue --> H_Triage
  H_Triage --> H_ReadyClass
  H_ReadyClass --> H_ArbreT
  H_ArbreT --> H_QA
  H_QA --> H_QB : not_doc_ci_only
  H_QB --> H_QC : output_may_change
  H_QC --> H_QD : no_output_impact_continue
  H_QD --> H_QE : new_algo_no
  H_QE --> H_T3_Entry : policy_governance_T3
  H_T3_Complete --> [*]

  class H_Contrib,H_Entrees,H_Issue,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QE merH
  class H_Triage merBlockH
  class H_T3_Entry,H_T3_Prop,H_T3_ImplPR merH
  class H_T3_ESA,H_T3_T2Equivalent,H_T3_ESAExtraTests,H_T3_Complete merBlockH
  class M_T3_Gov merBlockM
  class A_T3_CI merBlockA
  class H_T3_CIrouge merBlockA
  class S_T3 tierRegion
```

---
