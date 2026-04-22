#!/usr/bin/env python3
"""Generate OSS_PROJECT_PLAN_FH_BRIEF.html from OSS_PROJECT_PLAN_FH.html (read-only slice)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "OSS_PROJECT_PLAN_FH.html"
OUT = ROOT / "OSS_PROJECT_PLAN_FH_BRIEF.html"
SCENARIO_DIR = ROOT / "docs_assets" / "open_science_scenarios"
CRITICAL_PATH_FRAGMENT = ROOT / "docs_assets" / "plan_fh_critical_path.html"

# Brief-only chapter ids (1–6); do not reuse full-plan §4/§5 fragment ids here.
BRIEF_CH01_QUICK = "brief-ch01-quick-intro"
BRIEF_CH02_TASKS = "brief-ch02-task-list-by-category"
BRIEF_CH03_RACI = "brief-ch03-roles-and-responsibilities-raci"
BRIEF_CH04_TIMELINE = "brief-ch04-timeline"
BRIEF_CH05_SCENARIOS = "brief-ch05-open-science-scenarios"
BRIEF_CH06_ANNEX = "brief-ch06-annex-meetings"

# Five business scenarios — Mermaid sources (stateDiagram-v2)
SCENARIO_DIAGRAMS: list[tuple[str, str, Path]] = [
    (
        "Scenario 1 — Documentation / CI-only (Tier 0)",
        "mermaid-scenario-01",
        SCENARIO_DIR / "scenario_01_documentation_T0.mmd",
    ),
    (
        "Scenario 2 — Issue path, Tier 0 bugfix (no output impact)",
        "mermaid-scenario-02",
        SCENARIO_DIR / "scenario_02_issue_T0_bug_sans_sortie.mmd",
    ),
    (
        "Scenario 3 — Tier 1 (output impact, V1)",
        "mermaid-scenario-03",
        SCENARIO_DIR / "scenario_03_issue_T1_impact_sorties.mmd",
    ),
    (
        "Scenario 4 — Tier 2 (major algorithm, board)",
        "mermaid-scenario-04",
        SCENARIO_DIR / "scenario_04_T2_algo_majeur.mmd",
    ),
    (
        "Scenario 5 — Tier 3 (policy / governance, ESA)",
        "mermaid-scenario-05",
        SCENARIO_DIR / "scenario_05_T3_nouvel_algo_gouvernance.mmd",
    ),
]


def extract_between(html: str, start_marker: str, end_marker: str) -> str:
    i = html.index(start_marker)
    j = html.index(end_marker, i)
    return html[i:j]


def brief_fix_plan_links(section: str) -> str:
    """Point in-document annex hrefs that are absent from the brief to the full plan."""
    section = section.replace(
        'href="#annex-scientific-breakpoint-forest-height-pilot"',
        'href="OSS_PROJECT_PLAN_FH.html#annex-scientific-breakpoint-forest-height-pilot"',
    )
    section = section.replace(
        'href="#annex-engineering-practices-reference-detail"',
        'href="OSS_PROJECT_PLAN_FH.html#annex-engineering-practices-reference-detail"',
    )
    return section


def plan_interactive_script(html: str) -> str:
    """Same localStorage hydration as OSS_PROJECT_PLAN_FH.html (shared keys with full plan)."""
    marker = "<script>\n/* oss_plan_fh_interactive_v1 */"
    i = html.index(marker)
    j = html.index("</script>", i)
    return html[i : j + len("</script>")]


def build_meeting_flow_linked() -> str:
    steps = [
        ("disc", "annex-meeting-discussion", "Discussion meeting (27 Mar 2026)"),
        ("r0", "annex-meeting-r0", "R0 — Launch meeting (6–7 Apr 2026)"),
        ("review", "annex-meeting-r1", "R1 — Licences review (14 Apr 2026)"),
        ("gv", "annex-meeting-gv1", "GV1 — Governance validation (15 Apr 2026)"),
        ("review", "annex-meeting-r2", "R2 — Technical CI/CD review (22 Apr 2026)"),
        ("gv", "annex-meeting-gv2", "GV2 — Contribution process validation (23 Apr 2026)"),
        ("review", "annex-meeting-r3", "R3 — Documentation &amp; governance review (29 Apr 2026)"),
        ("review", "annex-meeting-r4", "R4 — Acceptance (6 May 2026)"),
        ("buffer", "annex-meeting-buffer", "ESA buffer (9–15 May 2026)"),
    ]
    outcomes = [
        "Responsible persons assigned + May 2026 scope agreed",
        "Blocking decisions agreed",
        "MS1 validated (17 Apr 2026)",
        "Governance model agreed",
        "MS2 validated (24 Apr 2026)",
        "Standards and processes agreed",
        "MS3 validated (2 May 2026)",
        "MS4 sign-off (8 May 2026)",
        "10 working days — agency review window after MS4",
    ]
    lines = [
        f'<p class="plan-fh-meeting-flow-caption">Chronological flow (Mar–May 2026). Click a meeting title for full agenda in the <a href="#{BRIEF_CH06_ANNEX}">annex</a> (ch. 6). Colours match the Gantt legend below.</p>',
        '<ol class="plan-fh-meeting-flow" role="list">',
    ]
    for (mod, aid, title), out in zip(steps, outcomes):
        lines.append(f'<li class="plan-fh-meeting-step plan-fh-meeting-step--{mod}">')
        lines.append(f'<span class="plan-fh-meeting-step__title"><a href="#{aid}">{title}</a></span>')
        lines.append(f'<span class="plan-fh-meeting-step__outcome">{out}</span>')
        lines.append("</li>")
    lines.append("</ol>")
    return "\n".join(lines)


def milestone_table_readonly(html: str) -> str:
    chunk = extract_between(
        html,
        '<h3 id="milestone-table">Milestone Table</h3>',
        '<h3 id="critical-path">Critical Path</h3>',
    )
    chunk = re.sub(
        r'<td class="plan-tbd-td"><input type="text" class="plan-tbd-input"[^>]*placeholder="([^"]*)"[^>]*/></td>',
        r"<td>\1</td>",
        chunk,
    )
    return chunk


def gantt_block(html: str) -> str:
    return extract_between(
        html,
        '<div class="plan-fh-gantt" role="region"',
        '</div>\n\n<h3 id="milestone-table">',
    )


def annex_block(html: str) -> str:
    raw = extract_between(
        html,
        '<h3 id="62-governance-document-validation-meetings">',
        '<hr />\n<h2 id="7-timeline-and-milestones">',
    )
    # Stable annex anchors
    raw = raw.replace(
        '<h3 id="62-governance-document-validation-meetings">',
        '<h3 id="annex-meeting-governance-docs">',
    )
    raw = raw.replace(
        '<h4 id="gv1-governance-model-validation">',
        '<h4 id="annex-meeting-gv1">',
    )
    raw = raw.replace(
        '<h4 id="gv2-contribution-process-and-technical-standards-validation">',
        '<h4 id="annex-meeting-gv2">',
    )
    raw = raw.replace('<h3 id="r0-launch-meeting">', '<h3 id="annex-meeting-r0">')
    raw = raw.replace(
        '<h3 id="r1-licences-legal-review">', '<h3 id="annex-meeting-r1">'
    )
    raw = raw.replace(
        '<h3 id="r2-technical-cicd-review">', '<h3 id="annex-meeting-r2">'
    )
    raw = raw.replace(
        '<h3 id="r3-documentation-governance-review">',
        '<h3 id="annex-meeting-r3">',
    )
    raw = raw.replace(
        '<h3 id="r4-release-candidate-acceptance-ms4">',
        '<h3 id="annex-meeting-r4">',
    )
    return raw


def load_critical_path_html() -> str:
    if not CRITICAL_PATH_FRAGMENT.is_file():
        raise FileNotFoundError(f"Critical path fragment missing: {CRITICAL_PATH_FRAGMENT}")
    return CRITICAL_PATH_FRAGMENT.read_text(encoding="utf-8").strip()


def load_scenario_mermaid(path: Path) -> str:
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError(f"Empty scenario file: {path}")
    return text


def mermaid_section() -> str:
    parts = []
    intro = f"""<h2 id="{BRIEF_CH05_SCENARIOS}">5. Open Science — five scenario pipelines</h2>
<p>These <code>stateDiagram-v2</code> figures are the same sources as under <a href="docs_assets/open_science_scenarios/"><code>docs_assets/open_science_scenarios/</code></a> (aligned with <a href="docs_assets/open_science_scenarios/open_science_scenarios_global_state.mmd"><code>open_science_scenarios_global_state.mmd</code></a>). Legend: <strong>A</strong> = automation (CI); <strong>H</strong> = human async (GitHub); <strong>M</strong> = meeting or formal board.</p>
<p>Schema and narrative: <a href="docs_assets/OPEN_SCIENCE_SCENARIOS_SCHEMA.md"><code>docs_assets/OPEN_SCIENCE_SCENARIOS_SCHEMA.md</code></a>. Full chronological master: <a href="docs_assets/oss_open_science_master.html#uf-state-global"><code>docs_assets/oss_open_science_master.html</code></a>.</p>
"""
    parts.append(intro)

    def wrap(title: str, mid: str, rel_mmd: str, diagram: str) -> str:
        return f"""<h3 id="{mid}">{title}</h3>
<p class="plan-fh-brief-mermaid-caption">Source: <a href="{rel_mmd}"><code>{rel_mmd}</code></a> · <strong>A</strong> automation · <strong>H</strong> human async · <strong>M</strong> meeting</p>
<div class="plan-fh-brief-mermaid-wrap"><div class="mermaid">
{diagram}
</div></div>
"""

    for title, anchor, path in SCENARIO_DIAGRAMS:
        if not path.is_file():
            raise FileNotFoundError(f"Scenario diagram not found: {path}")
        rel = path.relative_to(ROOT).as_posix()
        parts.append(wrap(title, anchor, rel, load_scenario_mermaid(path)))
    return "\n".join(parts)


def main() -> None:
    html = PLAN.read_text(encoding="utf-8")
    tasks = extract_between(
        html,
        '<h2 id="4-task-list-by-category">',
        '<h2 id="5-roles-and-responsibilities-raci">',
    )
    tasks = brief_fix_plan_links(tasks)
    tasks = tasks.replace(
        '<h2 id="4-task-list-by-category">4. Task List by Category</h2>',
        f'<h2 id="{BRIEF_CH02_TASKS}">2. Task list by category</h2>',
    )

    raci = extract_between(
        html,
        '<h2 id="5-roles-and-responsibilities-raci">',
        '<h2 id="6-meetings-and-governance-workshops">',
    )
    raci = brief_fix_plan_links(raci)
    raci = raci.replace(
        '<h2 id="5-roles-and-responsibilities-raci">5. Roles and Responsibilities (RACI)</h2>',
        f'<h2 id="{BRIEF_CH03_RACI}">3. Roles and responsibilities (RACI)</h2>',
    )

    interactive_js = plan_interactive_script(html)

    gantt = gantt_block(html)
    milestones = milestone_table_readonly(html)
    annex = annex_block(html)
    critical_path = load_critical_path_html()

    body = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>FH open-source plan — brief</title>
  <link rel="stylesheet" href="docs_assets/oss_plan_fh.css" />
</head>
<body>
<h1 id="fh-plan-brief">Forest Height open-source plan — brief</h1>
<!-- SPDX-License-Identifier: MIT -->
<p><strong>Derived from:</strong> full plan v1.11 (26 March 2026). Chapters 2–3 match the full plan’s interactive task and RACI tables.</p>

<h2>Table of contents</h2>
<div class="toc">
<ul>
  <li><a href="#{BRIEF_CH01_QUICK}">1. Quick intro</a></li>
  <li><a href="#{BRIEF_CH02_TASKS}">2. Task list by category</a></li>
  <li><a href="#{BRIEF_CH03_RACI}">3. Roles and responsibilities (RACI)</a></li>
  <li><a href="#{BRIEF_CH04_TIMELINE}">4. Timeline</a></li>
  <li><a href="#{BRIEF_CH05_SCENARIOS}">5. Open Science — five scenario pipelines (Mermaid)</a></li>
  <li><a href="#{BRIEF_CH06_ANNEX}">6. Annex — Meetings and workshops</a></li>
</ul>
</div>
<hr />

<h2 id="{BRIEF_CH01_QUICK}">1. Quick intro</h2>
<p>The <strong>Forest Height (FH)</strong> processor is part of the <strong>BIOMASS Processing Suite (BPS)</strong>, developed by ARESYS S.r.l. under contract with ESA. It must meet community and legal open-source standards before public release.</p>
<p><strong>Objective:</strong> deliver the FH processor as an open package on GitHub by <strong>May 2026</strong>, installable by external users, with stakeholder validation.</p>
<hr />

{tasks}
<hr />

{raci}
<hr />

<h2 id="{BRIEF_CH04_TIMELINE}">4. Timeline</h2>
<h3 id="meeting-flow-brief">4.1 Meeting flow</h3>
{build_meeting_flow_linked()}
<h3 id="calendar-brief">4.2 Gantt (Mar–May 2026)</h3>
<p>CSS timeline — works offline. Reviews (R), governance validation (GV), milestones (MS), ESA buffer, then <strong>1st dev meeting</strong> (after 13 May) and <strong>Open Science scenario test</strong>. Jump: <a href="#annex-meeting-discussion">Discussion</a> · <a href="#annex-meeting-r0">R0</a> · <a href="#annex-meeting-r1">R1</a> · <a href="#annex-meeting-gv1">GV1</a> · <a href="#annex-meeting-r2">R2</a> · <a href="#annex-meeting-gv2">GV2</a> · <a href="#annex-meeting-r3">R3</a> · <a href="#annex-meeting-r4">R4</a> · <a href="#annex-meeting-buffer">Buffer</a></p>
{gantt}
{milestones}
<h3 id="critical-path-brief">4.3 Critical path</h3>
{critical_path}
<hr />

{mermaid_section()}
<hr />

<h2 id="{BRIEF_CH06_ANNEX}">6. Annex — Meetings and workshops</h2>
<p><a href="#{BRIEF_CH04_TIMELINE}">← Back to ch. 4 (Timeline)</a></p>

<h3 id="annex-meeting-discussion">6.1 Discussion meeting (27 March 2026)</h3>
<p>Nominal assignment of responsible persons via the full-plan task tables, agreement on <strong>May 2026</strong> vs <strong>next phase</strong> scope, and distribution of this plan before R0. Outputs feed the milestone table in <a href="#{BRIEF_CH04_TIMELINE}">ch. 4 (Timeline)</a>.</p>
<hr />

{annex}

<h3 id="annex-meeting-buffer">6.2 ESA buffer (9–15 May 2026)</h3>
<p>Ten working days after MS4 sign-off for agency review; no separate workshop. See the buffer bar in the <a href="#calendar-brief">Gantt</a> (ch. 4.2) above.</p>

{interactive_js}
<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script>
mermaid.initialize({{ startOnLoad: true, theme: "neutral" }});
</script>
</body>
</html>
"""
    OUT.write_text(body, encoding="utf-8")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
