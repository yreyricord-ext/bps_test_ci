# Open Science — all Mermaid diagrams (BPS)

Single file aggregating every `.mmd` under `docs_assets/` for this repo (preview in Mermaid-capable Markdown editors, [mermaid.live](https://mermaid.live), draw.io). Includes [`open_science_scenarios/`](open_science_scenarios/) (global state machine + five business-scenario zooms, English).

**HTML (scenario diagrams only)**: open [`OPEN_SCIENCE_SCENARIOS_MERMAID.html`](OPEN_SCIENCE_SCENARIOS_MERMAID.html) — global + 5 scenario `.mmd` files from [`open_science_scenarios/`](open_science_scenarios/), not the rest of this bundle. Regenerate with `python3 scripts/render_open_science_scenarios_mermaid_html.py`. This Markdown file has no single HTML export for all diagrams.

---

## `open_science_master_state_en.mmd`

```mermaid
%% Open Science master flow — state diagram (English)
%% Import into draw.io: Insert → Advanced → Mermaid (paste this file)
%% Same topology as oss_open_science_master.html (FR)

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  state "Contribution [H]<br>Idea, fix, or evolution<br>Wait: 0 (contributor side)<br>Next: open issue or PR" as H_Contrib
  state "Entry choice [H]<br>Issue first or direct PR<br>Wait: immediate<br>Next: two branches" as H_Entrees
  state "Issue [H]<br>Bug, feature, question, templates<br>Recommended for new contributors<br>Wait: 0 before triage" as H_Issue
  state "Direct PR [H]<br>Small clear change T0 T1 if V1 obvious<br>T2 T3: issue usually expected<br>Wait: 0 after open" as H_PRdir
  state "Issue triage [H]<br>CoreMaintainer +/- ScientificModuleExpert<br>Wait: typ. 1-5 business days TBD<br>Next: ready to classify" as H_Triage
  state "PR tier label [H]<br>Tier tag by maintainer<br>Wait: typ. 1-3 business days TBD<br>Next: clear PR or reroute" as H_ClassPR
  state "Reroute proposal / governance [H]<br>Major algo or product policy<br>Wait: weeks TBD<br>Next: new issue / doc then triage" as H_Renvoi
  state "Ready to classify [H]<br>Stable intent on issue or PR<br>Wait: 0 before A-E<br>Next: tier tree" as H_ReadyClass
  state "A-E tree [H]<br>Determines tier for path below<br>Wait: minutes to days (contributor)<br>Does not replace merge gate" as H_ArbreT
  state "A [H] Docs or CI only?<br>Classification question<br>Wait: short" as H_QA
  state "B [H] Refactor / bugfix without output impact?<br>Classification question<br>Wait: short" as H_QB
  state "C [H] Default outputs / product meaning affected?<br>Classification question<br>Wait: short" as H_QC
  state "D [H] New algorithm?<br>Classification question<br>Wait: short" as H_QD
  state "D2 [H] Experimental / optional, defaults unchanged?<br>Classification question<br>Wait: short" as H_QD2
  state "E [H] Parametric change, bounded impact?<br>Classification question<br>Wait: short" as H_QE

  state S_T0 {
    direction TB
    state "Tier 0 entry [H]<br>Docs only or bugfix without output impact (scen. 1-2)<br>No mandatory sci. review, no mandatory ESA<br>Wait: 0<br>Profile: mostly GitHub async" as H_T0_Entry
    H_T0_Entry --> H_T0_IssueOpt
    state "Optional issue [H]<br>Per repo process<br>Wait: 0 if skipped<br>else triage already done" as H_T0_IssueOpt
    H_T0_IssueOpt --> H_T0_PROpen
    state "Open PR [H]<br>GitHub template<br>Wait: contributor<br>Merge blocked without CI" as H_T0_PROpen
    H_T0_PROpen --> A_T0_CI
    state "CI V0 [A]<br>GitHub Actions tests + invariants<br>Wait: typ. min to ~1 h TBD<br>Merge: button off if red" as A_T0_CI
    A_T0_CI --> H_T0_CoreM : green
    A_T0_CI --> H_T0_CIrouge : red
    state "CI red [A]<br>Fix commits on PR<br>Wait: CI loop<br>Merge: no" as H_T0_CIrouge
    H_T0_CIrouge --> H_T0_PROpen
    H_T0_CoreM --> H_T0_Merge
    state "CoreMaintainer review [H]<br>1 async approval<br>Wait: typ. 1-5 business days TBD<br>Merge: after green CI + approval" as H_T0_CoreM
    state "Merge [H]<br>Protected branch<br>Wait: maintainer action<br>End Tier 0 path" as H_T0_Merge
  }

  state S_T1 {
    direction TB
    state "Tier 1 entry [H]<br>Light scientific justification required (V1 in PR)<br>Async sci. review: ModuleExpert then CoreM<br>Wait: 0<br>Profile: GitHub, no mandatory board" as H_T1_Entry
    H_T1_Entry --> H_T1_IssueOpt
    state "Optional issue [H]<br>Per repo process<br>Wait: 0 if skipped" as H_T1_IssueOpt
    H_T1_IssueOpt --> H_T1_PROpen
    state "Open PR [H]<br>Describe V1 evidence<br>Wait: contributor" as H_T1_PROpen
    H_T1_PROpen --> A_T1_CI
    state "CI V0 [A]<br>GitHub Actions<br>Wait: typ. min to ~1 h TBD<br>Merge gate with V1" as A_T1_CI
    A_T1_CI --> H_T1_V1 : green
    A_T1_CI --> H_T1_CIrouge : red
    state "CI red [A]<br>Fixes on PR<br>Wait: loop" as H_T1_CIrouge
    H_T1_CIrouge --> H_T1_PROpen
    H_T1_V1 --> H_T1_ModX
    state "Scientific justification V1 [H]<br>Effect on outputs + fixtures / metrics<br>Wait: contributor writing<br>Merge: before ModExp approvals" as H_T1_V1
    H_T1_ModX --> H_T1_CoreM
    state "Async scientific review [H]<br>ScientificModuleExpert on GitHub<br>Wait: typ. 2-10 business days TBD<br>Merge: before CoreMaintainer" as H_T1_ModX
    H_T1_CoreM --> H_T1_Merge
    state "CoreMaintainer approval [H]<br>Async GitHub<br>Wait: typ. 1-5 business days TBD<br>Merge: last human gate" as H_T1_CoreM
    state "Merge [H]<br>When green CI + V1 + approvals<br>Wait: maintainer action<br>End Tier 1 path" as H_T1_Merge
  }

  state S_T2 {
    direction TB
    state "Tier 2 entry [H]<br>Major algo / V3 / TDS per issue plan<br>Formal sci. review at board [M]<br>Wait: 0<br>Profile: M queue + async PR" as H_T2_Entry
    H_T2_Entry --> H_T2_Proposal
    state "Algorithm proposal issue [H]<br>Scope the topic<br>Wait: drafting TBD<br>Next: plan + linked PR" as H_T2_Proposal
    H_T2_Proposal --> M_T2_Optional : setup_or_tests
    H_T2_Proposal --> H_T2_TriagePlan : no_workshop
    state "Office or workshop [M]<br>Optional env alignment or test datasets<br>Wait: next slot TBD<br>No fixed order vs clinic / board" as M_T2_Optional
    M_T2_Optional --> H_T2_TriagePlan
    H_T2_TriagePlan --> M_T2_Clinic : needs_algo_alignment
    H_T2_TriagePlan --> H_T2_PlanOK : no_clinic
    state "Triage + validation plan [H]<br>Team labels on issue<br>Wait: typ. 3-15 business days TBD<br>Next: linked PR" as H_T2_TriagePlan
    state "Open Science clinic [M]<br>Discuss algo, tier, target V<br>Wait: next slot TBD<br>Optional" as M_T2_Clinic
    M_T2_Clinic --> H_T2_PlanOK
    state "Agreed plan [H]<br>Tracked on issue<br>Wait: 0<br>Next: open / update PR" as H_T2_PlanOK
    H_T2_PlanOK --> H_T2_PRlink
    state "PR linked to issue [H]<br>Explicit link<br>Wait: contributor" as H_T2_PRlink
    H_T2_PRlink --> A_T2_CI
    state "CI V0 / V1 as needed [A]<br>GitHub Actions<br>Wait: typ. min to ~1 h TBD" as A_T2_CI
    A_T2_CI --> H_T2_V3work : green
    A_T2_CI --> H_T2_CIrouge : red
    state "CI red [A]<br>PR fixes<br>Wait: loop" as H_T2_CIrouge
    H_T2_CIrouge --> H_T2_PRlink
    H_T2_V3work --> M_T2_Board
    state "Extended scientific justification V3 [H]<br>Report + artefacts + TDS if plan requires<br>Wait: days to weeks TBD<br>Gate before board [M]" as H_T2_V3work
    state "Formal scientific review [M]<br>Tier2ReviewBoard (calendar slot)<br>ESA rep, OS Lead, ModExp, CoreM<br>Wait: board cadence TBD<br>Written decision merge / exp / defer / reject" as M_T2_Board
    M_T2_Board --> H_T2_Decision
    state "Decision [H]<br>Merge / experimental / defer / reject<br>Wait: publish decision<br>End Tier 2 path" as H_T2_Decision
  }

  state S_T3 {
    direction TB
    state "Tier 3 entry [H]<br>Governance / policy / release<br>Wait: 0<br>Profile: ESA instances" as H_T3_Entry
    H_T3_Entry --> H_T3_Prop
    state "Proposal issue / doc [H]<br>Material for instance<br>Wait: weeks prep TBD" as H_T3_Prop
    H_T3_Prop --> M_T3_Gov
    state "Governance meeting [M]<br>Cadence or ad hoc TBD<br>Wait: next instance TBD<br>Formal decision" as M_T3_Gov
    M_T3_Gov --> H_T3_ESA
    state "ESA decision [H]<br>Written record<br>Wait: post-meeting TBD<br>Next: execution" as H_T3_ESA
    H_T3_ESA --> H_T3_Impl
    state "Implementation [H]<br>PR / release / comms<br>Wait: per decision<br>End Tier 3 path" as H_T3_Impl
  }

  [*] --> H_Contrib
  H_Contrib --> H_Entrees
  H_Entrees --> H_Issue
  H_Entrees --> H_PRdir
  H_Issue --> H_Triage
  H_Triage --> H_ReadyClass
  H_PRdir --> H_ClassPR
  H_ClassPR --> H_Renvoi : algo_or_policy
  H_ClassPR --> H_ReadyClass : small_clear_change
  H_Renvoi --> H_Issue
  H_ReadyClass --> H_ArbreT
  H_ArbreT --> H_QA
  H_QA --> H_QB : no
  H_QA --> H_T0_Entry : yes_T0
  H_QB --> H_T0_Entry : yes_T0
  H_QB --> H_QC : no
  H_QC --> H_T2_Entry : yes_T2
  H_QC --> H_QD : no
  H_QD --> H_QD2 : yes_new_algo
  H_QD --> H_QE : no_new_algo
  H_QD2 --> H_T1_Entry : yes_T1_experimental
  H_QD2 --> H_T2_Entry : full_T2
  H_QE --> H_T1_Entry : yes_T1
  H_QE --> H_T3_Entry : tier3

  H_T0_Merge --> [*]
  H_T1_Merge --> [*]
  H_T2_Decision --> [*]
  H_T3_Impl --> [*]

  class H_Contrib,H_Entrees,H_Issue,H_PRdir,H_Triage,H_ClassPR,H_Renvoi,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2,H_QE merH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen,H_T0_CoreM,H_T0_Merge,H_T0_CIrouge merH
  class H_T1_Entry,H_T1_IssueOpt,H_T1_PROpen,H_T1_V1,H_T1_ModX,H_T1_CoreM,H_T1_Merge,H_T1_CIrouge merH
  class H_T2_Entry,H_T2_Proposal,H_T2_TriagePlan,H_T2_PlanOK,H_T2_PRlink,H_T2_V3work,H_T2_Decision,H_T2_CIrouge merH
  class H_T3_Entry,H_T3_Prop,H_T3_ESA,H_T3_Impl merH
  class A_T0_CI,A_T1_CI,A_T2_CI merA
  class M_T2_Optional,M_T2_Clinic,M_T2_Board,M_T3_Gov merM
```

---

## `open_science_referential_en.mmd`

```mermaid
%% Referential chart (English) — self-contained for beginners
%% This is a MAP, not the timeline. Read top to bottom as three bands of meaning.
%% Import: draw.io Insert > Advanced > Mermaid

flowchart TB
  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  TITRO["Referential reading<br>MAP not movie<br>Three bands top to bottom"]

  subgraph VGRID["Band 1 - How strong must scientific evidence be? V0 to V3"]
    direction TB
    N0["V0 [A] Minimum machine proof<br>Tests + invariants in GitHub CI<br>Wait typ. minutes to ~1 h TBD<br>Analogy: automated MOT check"]
    N1["V1 [H] Light human proof in the PR<br>Text + fixtures + short metrics<br>Wait: PR writing time<br>For: changes that affect outputs"]
    N2["V2 [H] Compare to a public reference<br>Representative behaviour<br>Wait: days TBD"]
    N3["V3 [H] Extended validation + report + artefacts<br>Often TDS / dossier per plan<br>Wait: weeks TBD<br>For: major algo Tier 2"]
  end

  subgraph BARR["Band 2 - Before merge (or before T3 policy decision) what is REQUIRED?"]
    direction TB
    B0["Tier 0 [A+H]<br>Green V0 + 1 CoreMaintainer async<br>No meeting required"]
    B1["Tier 1 [A+H]<br>Green V0 + V1 visible in PR<br>ScientificModuleExpert then CoreMaintainer async"]
    B2["Tier 2 [A+H+M]<br>V3 ready + Tier2ReviewBoard<br>Written decision merge / experimental / defer / reject"]
    B3["Tier 3 [M+H]<br>ESA governance instance<br>Then PR / release / comms per decision"]
  end

  subgraph MHUB["Band 3 - Where to get help or a calendar decision? M"]
    direction TB
    M1["Office hours [M]<br>Install / reproduction help<br>Calendar slot TBD<br>Optional"]
    M2["Open Science clinic [M]<br>Discuss algo tier target V<br>Optional"]
    M3["Validation workshop [M]<br>Align test sets / baselines<br>Optional"]
    M4["Tier2ReviewBoard [M]<br>Formal Tier 2 decision<br>Required for standard T2 merge path"]
  end

  TITRO --> VGRID
  VGRID --> BARR
  BARR --> MHUB

  class N0 merA
  class N1,N2,N3 merH
  class B0,B1 merH
  class B2,B3 merM
  class M1,M2,M3,M4 merM
  class TITRO merH
```

---

## `open_science_workflow_tier0_en.mmd`

```mermaid
%% Simplified Tier 0 workflow (English) — docs or fix without product output impact
flowchart TB
  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  w0a["Open GitHub PR [H]<br>Project template<br>Wait: contributor"] --> w0b["CI V0 [A]<br>Tests + invariants<br>Wait: min to ~1 h TBD"]
  w0b --> w0c["1 CoreMaintainer review [H]<br>Async on GitHub<br>Wait: 1-5 business days TBD"]
  w0c --> w0d["Merge protected branch [H]<br>After green CI + approval<br>End"]
  class w0b merA
  class w0a,w0c,w0d merH
```

---

## `open_science_workflow_tier1_en.mmd`

```mermaid
%% Simplified Tier 1 workflow (English) — output impact, light V1 + experts
flowchart TB
  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  w1a["Open PR [H]<br>Describe effect on outputs<br>Wait: contributor"] --> w1b["CI V0 [A]<br>Wait: min to ~1 h TBD"]
  w1b --> w1c["V1 justification in PR [H]<br>Fixtures + metrics<br>Wait: writing"]
  w1c --> w1d["ScientificModuleExpert approval [H]<br>Async GitHub<br>Wait: 2-10 business days TBD"]
  w1d --> w1e["CoreMaintainer approval [H]<br>Async GitHub<br>Wait: 1-5 business days TBD"]
  w1e --> w1f["Merge [H]<br>Green CI + V1 + 2 approvals<br>End"]
  class w1b merA
  class w1a,w1c,w1d,w1e,w1f merH
```

---

## `open_science_workflow_tier2_en.mmd`

```mermaid
%% Simplified Tier 2 workflow (English) — major algo; dashed = optional M
flowchart TB
  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764
  w2a["Algorithm proposal issue [H]<br>Scope topic<br>Wait: drafting TBD"] --> w2b["Triage + validation plan on issue [H]<br>Team labels<br>Wait: 3-15 business days TBD"]
  w2b -.->|optional| w2opt["Office / workshop / clinic [M]<br>Alignment no fixed order<br>Wait: slot TBD"]
  w2opt -.-> w2b
  w2b --> w2c["Linked PR + pushes [H]<br>Wait: implementation"]
  w2c --> w2d["CI V0 / V1 as needed [A]<br>Wait: min to ~1 h TBD"]
  w2d --> w2e["V3 dossier + report + TDS if plan [H]<br>Extended validation<br>Wait: days to weeks TBD"]
  w2e --> w2f["Tier2ReviewBoard [M]<br>Formal scientific review<br>Wait: board cadence TBD"]
  w2f --> w2g["Written decision [H]<br>merge / experimental / defer / reject<br>End T2 path"]
  class w2d merA
  class w2a,w2b,w2c,w2e,w2g merH
  class w2opt,w2f merM
```

---

## `open_science_workflow_tier3_en.mmd`

```mermaid
%% Simplified Tier 3 workflow (English) — policy / release / ESA governance
flowchart TB
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764
  w3a["Proposal issue or doc [H]<br>Material for instance<br>Wait: weeks prep TBD"] --> w3b["Governance meeting [M]<br>ESA + stakeholders<br>Wait: next instance TBD"]
  w3b --> w3c["Recorded ESA decision [H]<br>Post-meeting TBD"]
  w3c --> w3d["Implementation PR / release / comms [H]<br>Per decision<br>End T3 path"]
  class w3a,w3c,w3d merH
  class w3b merM
```

---

## `open_science_state_suite/global_01_uml_classic.mmd`

```mermaid
%% Global state machine — classic UML-style regions (aligned with open_science_master_state_en.mmd)
%% Legend: [A] automation, [H] human async, [M] meeting / calendar

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  state "Contribution [H]" as H_Contrib
  state "EntryChoice [H]" as H_Entrees
  state "Issue [H]" as H_Issue
  state "DirectPR [H]" as H_PRdir
  state "IssueTriage [H]" as H_Triage
  state "PRTierLabel [H]" as H_ClassPR
  state "RerouteProposalOrGov [H]" as H_Renvoi
  state "ReadyToClassify [H]" as H_ReadyClass
  state "ClassificationTree [H]" as H_ArbreT
  state "Q_A_docsOrCIOnly [H]" as H_QA
  state "Q_B_noOutputImpact [H]" as H_QB
  state "Q_C_outputImpact [H]" as H_QC
  state "Q_D_newAlgorithm [H]" as H_QD
  state "Q_D2_experimentalScope [H]" as H_QD2
  state "Q_E_parametricOrPolicy [H]" as H_QE

  state S_T0 {
    direction TB
    state "T0_Entry [H]" as H_T0_Entry
    state "T0_OptionalIssue [H]" as H_T0_IssueOpt
    state "T0_PROpen [H]" as H_T0_PROpen
    state "T0_CI [A]" as A_T0_CI
    state "T0_CIRed [A]" as H_T0_CIrouge
    state "T0_CoreMReview [H]" as H_T0_CoreM
    state "T0_Merge [H]" as H_T0_Merge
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
    state "T1_Entry [H]" as H_T1_Entry
    state "T1_OptionalIssue [H]" as H_T1_IssueOpt
    state "T1_PROpen [H]" as H_T1_PROpen
    state "T1_CI [A]" as A_T1_CI
    state "T1_CIRed [A]" as H_T1_CIrouge
    state "T1_V1 [H]" as H_T1_V1
    state "T1_ModExp [H]" as H_T1_ModX
    state "T1_CoreM [H]" as H_T1_CoreM
    state "T1_Merge [H]" as H_T1_Merge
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
    state "T2_Entry [H]" as H_T2_Entry
    state "T2_Proposal [H]" as H_T2_Proposal
    state "T2_Workshop [M]" as M_T2_Optional
    state "T2_TriagePlan [H]" as H_T2_TriagePlan
    state "T2_Clinic [M]" as M_T2_Clinic
    state "T2_PlanOK [H]" as H_T2_PlanOK
    state "T2_PRlinked [H]" as H_T2_PRlink
    state "T2_CI [A]" as A_T2_CI
    state "T2_CIRed [A]" as H_T2_CIrouge
    state "T2_V3 [H]" as H_T2_V3work
    state "T2_Board [M]" as M_T2_Board
    state "T2_Decision [H]" as H_T2_Decision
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
    state "T3_Entry [H]" as H_T3_Entry
    state "T3_ProposalDoc [H]" as H_T3_Prop
    state "T3_Governance [M]" as M_T3_Gov
    state "T3_ESADecision [H]" as H_T3_ESA
    state "T3_Implementation [H]" as H_T3_Impl
    H_T3_Entry --> H_T3_Prop
    H_T3_Prop --> M_T3_Gov
    M_T3_Gov --> H_T3_ESA
    H_T3_ESA --> H_T3_Impl
  }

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
  H_T3_Impl --> [*]

  class H_Contrib,H_Entrees,H_Issue,H_PRdir,H_Triage,H_ClassPR,H_Renvoi,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2,H_QE merH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen,H_T0_CoreM,H_T0_Merge,H_T0_CIrouge merH
  class H_T1_Entry,H_T1_IssueOpt,H_T1_PROpen,H_T1_V1,H_T1_ModX,H_T1_CoreM,H_T1_Merge,H_T1_CIrouge merH
  class H_T2_Entry,H_T2_Proposal,H_T2_TriagePlan,H_T2_PlanOK,H_T2_PRlink,H_T2_V3work,H_T2_Decision,H_T2_CIrouge merH
  class H_T3_Entry,H_T3_Prop,H_T3_ESA,H_T3_Impl merH
  class A_T0_CI,A_T1_CI,A_T2_CI merA
  class M_T2_Optional,M_T2_Clinic,M_T2_Board,M_T3_Gov merM
```

---

## `open_science_state_suite/global_02_product_readable.mmd`

```mermaid
%% Global view — four macro-phases for product / program readers
%% Same guards as classic diagram; tier internals collapsed where safe

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764
  classDef merMacro fill:#f8fafc,stroke:#64748b,stroke-width:3px,color:#0f172a

  state "Phase1_GetOnTheRails [H]" as P1 {
    direction TB
    state "HaveIdea [H]" as p1_start
    state "IssueOrPR [H]" as p1_route
    state "TriageOrLabel [H]" as p1_gate
    state "StableIntent [H]" as p1_ready
    p1_start --> p1_route
    p1_route --> p1_gate
    p1_gate --> p1_ready : issue_path
    p1_gate --> p1_reroute : needs_proposal_or_policy
    state "NewIssueFromReroute [H]" as p1_reroute
    p1_reroute --> p1_gate
    p1_gate --> p1_ready : pr_labeled_ok
  }

  state "Phase2_ChooseDepth [H]" as P2 {
    direction TB
    state "TreeEntry [H]" as p2_tree
    state "LightPath_T0 [H]" as p2_t0
    state "SciLight_T1 [H]" as p2_t1
    state "MajorAlgo_T2 [H]" as p2_t2
    state "Policy_T3 [H]" as p2_t3
    p2_tree --> p2_t0 : docs_or_bug_no_output
    p2_tree --> p2_t1 : param_or_exp_algo
    p2_tree --> p2_t2 : output_impact_or_full_T2
    p2_tree --> p2_t3 : governance_track
  }

  state "Phase3_BuildAndAutomate [A+H]" as P3 {
    direction TB
    state "OpenOrUpdatePR [H]" as p3_pr
    state "CILoop [A]" as p3_ci
    state "FixOnRed [H]" as p3_fix
    p3_pr --> p3_ci
    p3_ci --> p3_fix : ci_red
    p3_fix --> p3_pr
    note right of p3_ci
      Applies to T0 T1 T2
      before human merge gates
    end note
  }

  state "Phase4_CloseWithGovernance [H+M]" as P4 {
    direction TB
    state "AsyncApprovals [H]" as p4_async
    state "BoardOrESA [M]" as p4_meet
    state "PublishedOutcome [H]" as p4_out
    p4_async --> p4_out : T0_or_T1_merge
    p4_async --> p4_meet : T2_needs_board
    p4_meet --> p4_out : decision_recorded
    state "Tier3OnlyPath [M+H]" as p4_t3
    p4_t3 --> p4_out
  }

  [*] --> P1
  P1 --> P2 : intent_ready
  P2 --> P3 : T0_T1_T2_need_PR_and_CI
  P2 --> P4 : T3_governance_track
  P3 --> P4 : ci_green_and_gates_ok

  note left of P1
    Phase1: contribution to
    labeled issue or PR
    reroute loop if misrouted
  end note

  class P1,P2,P3,P4 merMacro
  class p1_start,p1_route,p1_gate,p1_ready,p1_reroute merH
  class p2_tree,p2_t0,p2_t1,p2_t2,p2_t3 merH
  class p3_pr,p3_fix merH
  class p3_ci merA
  class p4_async,p4_out merH
  class p4_meet,p4_t3 merM
```

---

## `open_science_state_suite/global_03_innovative_lanes.mmd`

```mermaid
%% Innovative global view — flowchart with parallel reading lanes [A] [H] [M]
%% Read left-to-right within a row where edges connect across lanes

flowchart TB
  subgraph laneH1 [H - Intake and decisions]
    direction TB
    n0[Contribution] --> n1{Issue_first_or_direct_PR}
    n1 -->|issue| n2[Issue_triage_CoreM]
    n1 -->|pr| n3[PR_tier_label]
    n3 -->|algo_or_policy| nReroute[Reroute_new_issue]
    nReroute --> n2
    n3 -->|ok| n4[Ready_to_classify]
    n2 --> n4
    n4 --> n5[Tree_QA_to_QE]
  end

  subgraph laneH2 [H - Tier entry after tree]
    direction TB
    n5 --> t0e[T0_entry]
    n5 --> t1e[T1_entry]
    n5 --> t2e[T2_entry]
    n5 --> t3e[T3_entry]
  end

  subgraph laneA [A - CI automation loop]
    direction TB
    ci0[PR_open] --> ci1[CI_run]
    ci1 -->|green| ci2[Proceed_human_gates]
    ci1 -->|red| ci3[Fix_commits]
    ci3 --> ci0
  end

  subgraph laneM [M - Calendar instances]
    direction TB
    m1[Optional_workshop_T2]
    m2[Optional_clinic_T2]
    m3[Board_T2]
    m4[Governance_T3]
  end

  t2e --> m1
  m1 -.-> m2
  m2 -.-> m3
  t3e --> m4

  t0e --> ci0
  t1e --> ci0
  t2e --> ci0

  ci2 --> hClose[Async_approvals_or_board_writeup]
  m3 --> hClose
  m4 --> hClose
  hClose --> endNode([Done_merge_or_decision])

  classDef clsH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef clsA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef clsM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764
  class n0,n1,n2,n3,n4,n5,nReroute,t0e,t1e,t2e,t3e,hClose clsH
  class ci0,ci1,ci2,ci3 clsA
  class m1,m2,m3,m4 clsM
```

---

## `open_science_state_suite/w1_admission_classify_detail_state.mmd`

```mermaid
%% W1 — Admission and classification (detail)
stateDiagram-v2
  direction TB
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a

  state "Contribution [H]" as c0
  state "EntryChoice [H]" as c1
  state "Issue_open [H]" as i0
  state "PR_direct [H]" as p0
  state "Triage_issue [H]" as i1
  state "Label_PR [H]" as p1
  state "Reroute_proposal [H]" as r0
  state "Ready_classify [H]" as r1
  state "Q_A [H]" as qA
  state "Q_B [H]" as qB
  state "Q_C [H]" as qC
  state "Q_D [H]" as qD
  state "Q_D2 [H]" as qD2
  state "Q_E [H]" as qE
  state "Exit_T0 [H]" as x0
  state "Exit_T1 [H]" as x1
  state "Exit_T2 [H]" as x2
  state "Exit_T3 [H]" as x3

  [*] --> c0
  c0 --> c1
  c1 --> i0
  c1 --> p0
  i0 --> i1
  i1 --> r1
  p0 --> p1
  p1 --> r0 : algo_or_policy
  p1 --> r1 : small_clear
  r0 --> i0
  r1 --> qA
  qA --> qB : not_doc_ci_only
  qA --> x0 : doc_ci_only
  qB --> x0 : bug_no_output
  qB --> qC : may_affect_output
  qC --> x2 : output_impact
  qC --> qD : no_algo_path
  qD --> qD2 : new_algo
  qD --> qE : no_new_algo
  qD2 --> x1 : experimental_T1
  qD2 --> x2 : full_T2
  qE --> x1 : parametric_T1
  qE --> x3 : governance_T3
  x0 --> [*]
  x1 --> [*]
  x2 --> [*]
  x3 --> [*]

  class c0,c1,i0,p0,i1,p1,r0,r1,qA,qB,qC,qD,qD2,qE,x0,x1,x2,x3 merH
```

---

## `open_science_state_suite/w1_admission_classify_abstract.mmd`

```mermaid
%% W1 — Executive abstract
stateDiagram-v2
  direction LR
  [*] --> Intake
  Intake --> Routed : triage_or_label
  Routed --> Classify : stable_intent
  note right of Intake
    Issue path or direct PR
  end note
  note right of Routed
    PR may reroute to new issue
  end note
  Classify --> Tier0 : light_docs_bug
  Classify --> Tier1 : light_sci_change
  Classify --> Tier2 : major_algo
  Classify --> Tier3 : policy_release
  Tier0 --> [*]
  Tier1 --> [*]
  Tier2 --> [*]
  Tier3 --> [*]
```

---

## `open_science_state_suite/w1_admission_classify_timeline.mmd`

```mermaid
%% W1 — Timeline-style flowchart
flowchart LR
  T0[Day0_Idea] --> T1[Open_entry]
  T1 --> T2{Triage_or_label}
  T2 -->|misroute| T1b[New_issue_loop]
  T1b --> T2
  T2 --> T3[Stable_for_A_to_E]
  T3 --> T4{Tree}
  T4 --> T5[Tier_selected]
  T5 --> EndNode([Handoff_to_W2_W5])
```

---

## `open_science_state_suite/w2_tier0_detail_state.mmd`

```mermaid
%% W2 — Tier 0 execution (detail)
stateDiagram-v2
  direction TB
  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a

  state "T0_entry [H]" as e0
  state "Optional_issue [H]" as e1
  state "PR_open [H]" as e2
  state "CI_V0 [A]" as a0
  state "CI_red [A]" as aR
  state "CoreM_review [H]" as e3
  state "Merge [H]" as e4

  [*] --> e0
  e0 --> e1
  e1 --> e2
  e2 --> a0
  a0 --> e3 : green
  a0 --> aR : red
  aR --> e2 : fix_push
  e3 --> e4
  e4 --> [*]

  class a0,aR merA
  class e0,e1,e2,e3,e4 merH
```

---

## `open_science_state_suite/w2_tier0_abstract.mmd`

```mermaid
%% W2 — Tier 0 abstract
stateDiagram-v2
  direction LR
  [*] --> PR
  PR --> CIRun
  CIRun --> PR : ci_red
  CIRun --> Review : ci_green
  Review --> Merge
  Merge --> [*]
```

---

## `open_science_state_suite/w2_tier0_timeline.mmd`

```mermaid
%% W2 — Tier 0 timeline
flowchart TB
  s1[Open_PR] --> s2[CI_minutes_to_hour]
  s2 -->|fail| s3[Fix_commits]
  s3 --> s1
  s2 -->|pass| s4[CoreM_async_days]
  s4 --> s5[Merge]
```

---

## `open_science_state_suite/w3_tier1_detail_state.mmd`

```mermaid
%% W3 — Tier 1 execution (detail)
stateDiagram-v2
  direction TB
  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a

  state "T1_entry [H]" as e0
  state "Optional_issue [H]" as e1
  state "PR_open [H]" as e2
  state "CI_V0 [A]" as a0
  state "CI_red [A]" as aR
  state "V1_justification [H]" as v1
  state "ModExp_approval [H]" as m1
  state "CoreM_approval [H]" as c1
  state "Merge [H]" as mrg

  [*] --> e0
  e0 --> e1
  e1 --> e2
  e2 --> a0
  a0 --> v1 : green
  a0 --> aR : red
  aR --> e2 : fix_push
  v1 --> m1
  m1 --> c1
  c1 --> mrg
  mrg --> [*]

  class a0,aR merA
  class e0,e1,e2,v1,m1,c1,mrg merH
```

---

## `open_science_state_suite/w3_tier1_abstract.mmd`

```mermaid
%% W3 — Tier 1 abstract
stateDiagram-v2
  direction LR
  [*] --> PRplusV1
  PRplusV1 --> CI
  CI --> SciThenCore : green
  CI --> PRplusV1 : red_loop
  note right of CI
    Red CI returns to PR
  end note
  SciThenCore --> Merge
  Merge --> [*]
```

---

## `open_science_state_suite/w3_tier1_timeline.mmd`

```mermaid
%% W3 — Tier 1 timeline
flowchart TB
  a[PR_and_CI] --> b[V1_written]
  b --> c[ModExp_async]
  c --> d[CoreM_async]
  d --> e[Merge_when_green]
```

---

## `open_science_state_suite/w4_tier2_detail_state.mmd`

```mermaid
%% W4 — Tier 2 execution (detail)
stateDiagram-v2
  direction TB
  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  state "T2_entry [H]" as e0
  state "Proposal_issue [H]" as eP
  state "Workshop [M]" as mW
  state "Triage_plan [H]" as eT
  state "Clinic [M]" as mC
  state "Plan_OK [H]" as eOK
  state "PR_linked [H]" as ePR
  state "CI [A]" as aCI
  state "CI_red [A]" as aR
  state "V3_package [H]" as eV3
  state "Board [M]" as mB
  state "Decision [H]" as eD
  state "Outcome_merge [H]" as oM
  state "Outcome_experimental [H]" as oE
  state "Outcome_defer [H]" as oF
  state "Outcome_reject [H]" as oX

  [*] --> e0
  e0 --> eP
  eP --> mW : optional
  eP --> eT : skip
  mW --> eT
  eT --> mC : needs_clinic
  eT --> eOK : no_clinic
  mC --> eOK
  eOK --> ePR
  ePR --> aCI
  aCI --> eV3 : green
  aCI --> aR : red
  aR --> ePR : fix
  eV3 --> mB
  mB --> eD
  eD --> oM : merge_std
  eD --> oE : experimental
  eD --> oF : defer
  eD --> oX : reject
  oM --> [*]
  oE --> [*]
  oF --> [*]
  oX --> [*]

  class aCI,aR merA
  class e0,eP,eT,eOK,ePR,eV3,eD,oM,oE,oF,oX merH
  class mW,mC,mB merM
```

---

## `open_science_state_suite/w4_tier2_abstract.mmd`

```mermaid
%% W4 — Tier 2 abstract
stateDiagram-v2
  direction TB
  [*] --> Plan
  Plan --> PR_CI
  PR_CI --> V3
  V3 --> Board
  Board --> Decision
  Decision --> [*]
  note right of PR_CI
    CI_red loops
    to PR fixes
  end note
```

---

## `open_science_state_suite/w4_tier2_timeline.mmd`

```mermaid
%% W4 — Tier 2 timeline
flowchart LR
  p1[Proposal_weeks] --> p2[Plan_triage]
  p2 --> p3[Linked_PR_CI]
  p3 --> p4[V3_artefacts]
  p4 --> p5[Board_slot]
  p5 --> p6[Written_decision]
```

---

## `open_science_state_suite/w5_tier3_exception_detail_state.mmd`

```mermaid
%% W5 — Tier 3 and exception paths (detail)
stateDiagram-v2
  direction TB
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  state "Entry_hub [H]" as hub
  state "From_tree_T3 [H]" as tIn
  state "Proposal_doc [H]" as tP
  state "Governance_meeting [M]" as tG
  state "ESA_record [H]" as tE
  state "Implementation [H]" as tI

  state "PR_reroute [H]" as xR
  state "New_issue_after_reroute [H]" as xI

  state "Post_board_experimental [H]" as nExp
  state "Followup_V3_validation [H]" as nV3

  [*] --> hub
  hub --> tIn : tree_selected_T3
  hub --> xR : direct_PR_algo_or_policy
  tIn --> tP
  tP --> tG
  tG --> tE
  tE --> tI
  tI --> [*]

  xR --> xI
  xI --> [*]

  hub --> nExp : T2_decision_experimental
  nExp --> nV3 : policy_track_V3
  nV3 --> [*]

  note right of xR
    Maintainer opens formal issue;
    contributor retriggers W1
  end note

  class hub,tIn,tP,tE,tI,xR,xI,nExp,nV3 merH
  class tG merM
```

---

## `open_science_state_suite/w5_tier3_exception_abstract.mmd`

```mermaid
%% W5 — Abstract: governance plus safety valves
stateDiagram-v2
  direction TB
  [*] --> Hub
  Hub --> NormalT3 : governance_track
  Hub --> MisroutedPR : pr_reroute
  NormalT3 --> ESA_decision
  ESA_decision --> Ship
  MisroutedPR --> FreshIssue
  Hub --> BoardExp : after_T2_board
  BoardExp --> TrackV3 : experimental_merge
  Ship --> [*]
  FreshIssue --> [*]
  TrackV3 --> [*]
```

---

## `open_science_state_suite/w5_tier3_exception_timeline.mmd`

```mermaid
%% W5 — Timeline: governance vs reroute
flowchart TB
  subgraph gov [Tier3_track]
    g1[Draft_for_ESA] --> g2[Governance_instance]
    g2 --> g3[Recorded_decision]
    g3 --> g4[Implementation]
  end
  subgraph exc [Exception_reroute]
    e1[PR_too_large_or_policy] --> e2[Stop_merge_path]
    e2 --> e3[New_issue_and_triage]
  end
  subgraph post [After_experimental_board]
    p1[Merge_under_conditions] --> p2[Issue_Validation_V3]
  end
```

---

## `open_science_scenarios/open_science_scenarios_global_state.mmd`

```mermaid
%% Single source of truth — Open Science state machine (5 business scenarios)
%% Topology aligned with global_01_uml_classic.mmd / OSS plan (A1–A7)
%% Legend: [A] CI automation, [H] human async, [M] meeting / calendar slot

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  state "Contribution [H]<br>Idea, fix, or evolution" as H_Contrib
  state "Entry choice [H]<br>Issue first or direct PR" as H_Entrees
  state "Issue [H]<br>Open, repo templates" as H_Issue
  state "Direct PR [H]<br>Small clear change or large topic" as H_PRdir
  state "Issue triage [H]<br>CoreMaintainer ± ModuleExpert" as H_Triage
  state "PR tier label [H]<br>Tag or reroute" as H_ClassPR
  state "Reroute proposal / governance [H]<br>Major algo or product policy" as H_Renvoi
  state "Ready to classify [H]<br>Stable intent" as H_ReadyClass
  state "A–E tree [H]<br>Tier selection" as H_ArbreT
  state "Q_A [H]<br>Docs or CI config only?" as H_QA
  state "Q_B [H]<br>Refactor / bugfix with no output impact?" as H_QB
  state "Q_C [H]<br>Default outputs / product meaning affected?" as H_QC
  state "Q_D [H]<br>New algorithm?" as H_QD
  state "Q_D2 [H]<br>Experimental, defaults unchanged?" as H_QD2
  state "Q_E [H]<br>Parametric change or release policy?" as H_QE

  state S_T0 {
    direction TB
    state "Tier 0 entry [H]" as H_T0_Entry
    state "Optional issue [H]" as H_T0_IssueOpt
    state "Open PR [H]" as H_T0_PROpen
    state "CI V0 [A]" as A_T0_CI
    state "CI red [A]<br>Fixes on PR" as H_T0_CIrouge
    state "CoreMaintainer review [H]" as H_T0_CoreM
    state "Merge [H]" as H_T0_Merge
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
    state "Tier 1 entry [H]" as H_T1_Entry
    state "Optional issue [H]" as H_T1_IssueOpt
    state "Open PR [H]" as H_T1_PROpen
    state "CI V0 [A]" as A_T1_CI
    state "CI red [A]" as H_T1_CIrouge
    state "V1 justification [H]<br>In the PR" as H_T1_V1
    state "ModuleExpert review [H]<br>Async GitHub" as H_T1_ModX
    state "CoreMaintainer approval [H]" as H_T1_CoreM
    state "Merge [H]" as H_T1_Merge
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
    state "Tier 2 entry [H]" as H_T2_Entry
    state "Algorithm proposal issue [H]" as H_T2_Proposal
    state "Workshop [M]<br>Optional" as M_T2_Optional
    state "Triage + validation plan [H]" as H_T2_TriagePlan
    state "Open Science clinic [M]<br>Optional" as M_T2_Clinic
    state "Agreed plan [H]" as H_T2_PlanOK
    state "PR linked to issue [H]" as H_T2_PRlink
    state "CI [A]" as A_T2_CI
    state "CI red [A]" as H_T2_CIrouge
    state "V3 package [H]<br>Report, artefacts, TDS if required" as H_T2_V3work
    state "Tier2ReviewBoard [M]" as M_T2_Board
    state "Written decision [H]<br>merge / experimental / defer / reject" as H_T2_Decision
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
    state "Tier 3 entry [H]<br>Governance / policy" as H_T3_Entry
    state "Proposal doc / issue [H]" as H_T3_Prop
    state "Governance instance [M]" as M_T3_Gov
    state "Recorded ESA decision [H]" as H_T3_ESA
    state "Implementation [H]<br>PR, release, comms" as H_T3_Impl
    H_T3_Entry --> H_T3_Prop
    H_T3_Prop --> M_T3_Gov
    M_T3_Gov --> H_T3_ESA
    H_T3_ESA --> H_T3_Impl
  }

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
  H_T3_Impl --> [*]

  class H_Contrib,H_Entrees,H_Issue,H_PRdir,H_Triage,H_ClassPR,H_Renvoi,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2,H_QE merH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen,H_T0_CoreM,H_T0_Merge,H_T0_CIrouge merH
  class H_T1_Entry,H_T1_IssueOpt,H_T1_PROpen,H_T1_V1,H_T1_ModX,H_T1_CoreM,H_T1_Merge,H_T1_CIrouge merH
  class H_T2_Entry,H_T2_Proposal,H_T2_TriagePlan,H_T2_PlanOK,H_T2_PRlink,H_T2_V3work,H_T2_Decision,H_T2_CIrouge merH
  class H_T3_Entry,H_T3_Prop,H_T3_ESA,H_T3_Impl merH
  class A_T0_CI,A_T1_CI,A_T2_CI merA
  class M_T2_Optional,M_T2_Clinic,M_T2_Board,M_T3_Gov merM
```

---

## `open_science_scenarios/scenario_01_documentation_T0.mmd`

```mermaid
%% Case 1 — Documentation change (zoom aligned with open_science_scenarios_global_state.mmd)
%% Typical path: Q_A with guard_doc_ci_only → Tier 0

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a

  state "Contribution [H]" as H_Contrib
  state "Entry choice [H]" as H_Entrees
  state "Issue [H]" as H_Issue
  state "Direct PR [H]" as H_PRdir
  state "Issue triage [H]" as H_Triage
  state "PR tier label [H]" as H_ClassPR
  state "Reroute proposal / governance [H]" as H_Renvoi
  state "Ready to classify [H]" as H_ReadyClass
  state "A–E tree [H]" as H_ArbreT
  state "Q_A [H]<br>Docs or CI only?" as H_QA

  state S_T0 {
    direction TB
    state "Tier 0 entry [H]" as H_T0_Entry
    state "Optional issue [H]" as H_T0_IssueOpt
    state "Open PR [H]" as H_T0_PROpen
    state "CI V0 [A]" as A_T0_CI
    state "CI red [A]" as H_T0_CIrouge
    state "CoreMaintainer review [H]" as H_T0_CoreM
    state "Merge [H]" as H_T0_Merge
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
    If not docs/CI-only,
    continue via Q_B… on the global diagram
  end note

  class H_Contrib,H_Entrees,H_Issue,H_PRdir,H_Triage,H_ClassPR,H_Renvoi,H_ReadyClass,H_ArbreT,H_QA merH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen,H_T0_CoreM,H_T0_Merge,H_T0_CIrouge merH
  class A_T0_CI merA
```

---

## `open_science_scenarios/scenario_02_issue_T0_bug_sans_sortie.mmd`

```mermaid
%% Case 2 — GitHub issue Tier 0 (bugfix with no output impact)
%% Zoom: not Q_A → Q_B yes → guard_no_output_impact → Tier 0

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a

  state "Contribution [H]" as H_Contrib
  state "Entry choice [H]" as H_Entrees
  state "Issue [H]" as H_Issue
  state "Issue triage [H]" as H_Triage
  state "Ready to classify [H]" as H_ReadyClass
  state "A–E tree [H]" as H_ArbreT
  state "Q_A [H]" as H_QA
  state "Q_B [H]<br>No output impact?" as H_QB

  state S_T0 {
    direction TB
    state "Tier 0 entry [H]" as H_T0_Entry
    state "Optional issue [H]" as H_T0_IssueOpt
    state "Open PR [H]" as H_T0_PROpen
    state "CI V0 [A]" as A_T0_CI
    state "CI red [A]" as H_T0_CIrouge
    state "CoreMaintainer review [H]" as H_T0_CoreM
    state "Merge [H]" as H_T0_Merge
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
    If outputs are affected, follow Q_C or Q_E
    on the global diagram
  end note

  class H_Contrib,H_Entrees,H_Issue,H_Triage,H_ReadyClass,H_ArbreT,H_QA,H_QB merH
  class H_T0_Entry,H_T0_IssueOpt,H_T0_PROpen,H_T0_CoreM,H_T0_Merge,H_T0_CIrouge merH
  class A_T0_CI merA
```

---

## `open_science_scenarios/scenario_03_issue_T1_impact_sorties.mmd`

```mermaid
%% Case 3 — Tier 1: change with minor output impact / V1 justification
%% Global paths: Q_E → parametric_T1 OR Q_D → Q_D2 → experimental_ok_T1

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a

  state "Contribution [H]" as H_Contrib
  state "Entry choice [H]" as H_Entrees
  state "Issue [H]" as H_Issue
  state "Issue triage [H]" as H_Triage
  state "Ready to classify [H]" as H_ReadyClass
  state "A–E tree [H]" as H_ArbreT
  state "Q_A [H]" as H_QA
  state "Q_B [H]" as H_QB
  state "Q_C [H]" as H_QC
  state "Q_D [H]" as H_QD
  state "Q_D2 [H]" as H_QD2
  state "Q_E [H]" as H_QE

  state S_T1 {
    direction TB
    state "Tier 1 entry [H]" as H_T1_Entry
    state "Optional issue [H]" as H_T1_IssueOpt
    state "Open PR [H]" as H_T1_PROpen
    state "CI V0 [A]" as A_T1_CI
    state "CI red [A]" as H_T1_CIrouge
    state "V1 justification [H]<br>Output effect, fixtures, metrics" as H_T1_V1
    state "ModuleExpert review [H]" as H_T1_ModX
    state "CoreMaintainer approval [H]" as H_T1_CoreM
    state "Merge [H]" as H_T1_Merge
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

  note right of S_T1
    V1 may iterate (draft / review)
    without changing the global topology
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

  note right of H_QE
    Branch policy_governance_T3 leads to Tier 3
    (case 5), not shown here
  end note

  class H_Contrib,H_Entrees,H_Issue,H_Triage,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2,H_QE merH
  class H_T1_Entry,H_T1_IssueOpt,H_T1_PROpen,H_T1_V1,H_T1_ModX,H_T1_CoreM,H_T1_Merge,H_T1_CIrouge merH
  class A_T1_CI merA
```

---

## `open_science_scenarios/scenario_04_T2_algo_majeur.mmd`

```mermaid
%% Case 4 — Tier 2: major algorithm change (V3, board)
%% Global entry: guard_output_impact (Q_C) and/or full_T2_required (Q_D2)

stateDiagram-v2
  direction TB

  classDef merA fill:#cfe8f6,stroke:#6ba3c7,stroke-width:2px,color:#0f172a
  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  state "Contribution [H]" as H_Contrib
  state "Entry choice [H]" as H_Entrees
  state "Issue [H]" as H_Issue
  state "Issue triage [H]" as H_Triage
  state "Ready to classify [H]" as H_ReadyClass
  state "A–E tree [H]" as H_ArbreT
  state "Q_A [H]" as H_QA
  state "Q_B [H]" as H_QB
  state "Q_C [H]" as H_QC
  state "Q_D [H]" as H_QD
  state "Q_D2 [H]" as H_QD2

  state S_T2 {
    direction TB
    state "Tier 2 entry [H]" as H_T2_Entry
    state "Algorithm proposal issue [H]" as H_T2_Proposal
    state "Workshop [M]" as M_T2_Optional
    state "Triage + validation plan [H]" as H_T2_TriagePlan
    state "Open Science clinic [M]" as M_T2_Clinic
    state "Agreed plan [H]" as H_T2_PlanOK
    state "PR linked to issue [H]" as H_T2_PRlink
    state "CI [A]" as A_T2_CI
    state "CI red [A]" as H_T2_CIrouge
    state "V3 package [H]" as H_T2_V3work
    state "Tier2ReviewBoard [M]" as M_T2_Board
    state "Written decision [H]" as H_T2_Decision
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
    Typical board outcomes: standard merge,
    experimental under conditions, defer,
    reject — see plan A5 and decision issue
  end note

  class H_Contrib,H_Entrees,H_Issue,H_Triage,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QD2 merH
  class H_T2_Entry,H_T2_Proposal,H_T2_TriagePlan,H_T2_PlanOK,H_T2_PRlink,H_T2_V3work,H_T2_Decision,H_T2_CIrouge merH
  class A_T2_CI merA
  class M_T2_Optional,M_T2_Clinic,M_T2_Board merM
```

---

## `open_science_scenarios/scenario_05_T3_nouvel_algo_gouvernance.mmd`

```mermaid
%% Case 5 — Tier 3: new algorithm / policy / governance (ESA)
%% Global entry: Q_E with policy_governance_T3 → T3_Entry

stateDiagram-v2
  direction TB

  classDef merH fill:#d4e8ff,stroke:#7eb3e8,stroke-width:2px,color:#0f172a
  classDef merM fill:#ead9f5,stroke:#b590d6,stroke-width:2px,color:#3b0764

  state "Contribution [H]" as H_Contrib
  state "Entry choice [H]" as H_Entrees
  state "Issue [H]" as H_Issue
  state "Issue triage [H]" as H_Triage
  state "Ready to classify [H]" as H_ReadyClass
  state "A–E tree [H]" as H_ArbreT
  state "Q_A [H]" as H_QA
  state "Q_B [H]" as H_QB
  state "Q_C [H]" as H_QC
  state "Q_D [H]" as H_QD
  state "Q_E [H]<br>Parametric or release policy?" as H_QE

  state S_T3 {
    direction TB
    state "Tier 3 entry [H]" as H_T3_Entry
    state "Proposal doc / issue [H]" as H_T3_Prop
    state "Governance instance [M]" as M_T3_Gov
    state "Recorded ESA decision [H]" as H_T3_ESA
    state "Implementation [H]" as H_T3_Impl
    H_T3_Entry --> H_T3_Prop
    H_T3_Prop --> M_T3_Gov
    M_T3_Gov --> H_T3_ESA
    H_T3_ESA --> H_T3_Impl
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
  H_QC --> H_QD : no_output_impact_continue
  H_QD --> H_QE : new_algo_no
  H_QE --> H_T3_Entry : policy_governance_T3
  H_T3_Impl --> [*]

  note right of M_T3_Gov
    Scientific dossier and Tier 2 board often
    precede or accompany the policy decision;
    the global diagram is unchanged: T3 after Q_E branch
  end note

  note left of H_QE
    Other Q_E exit: parametric_T1 → Tier 1
    (not shown on this zoom)
  end note

  class H_Contrib,H_Entrees,H_Issue,H_Triage,H_ReadyClass,H_ArbreT merH
  class H_QA,H_QB,H_QC,H_QD,H_QE merH
  class H_T3_Entry,H_T3_Prop,H_T3_ESA,H_T3_Impl merH
  class M_T3_Gov merM
```

---
