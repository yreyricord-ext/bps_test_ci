#!/usr/bin/env python3
"""Build OPEN_SCIENCE_SCENARIOS_MERMAID.md + .html from the seven open_science_scenarios assets only."""

from __future__ import annotations

import html
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs_assets"
MD_PATH = DOCS / "OPEN_SCIENCE_SCENARIOS_MERMAID.md"
OUT_PATH = DOCS / "OPEN_SCIENCE_SCENARIOS_MERMAID.html"

SCENARIO_RELS = [
    "open_science_scenarios/open_science_scenarios_global_state.mmd",
    "open_science_scenarios/README_SCENARIOS_STATE.md",
    "open_science_scenarios/scenario_01_documentation_T0.mmd",
    "open_science_scenarios/scenario_02_issue_T0_bug_sans_sortie.mmd",
    "open_science_scenarios/scenario_03_issue_T1_impact_sorties.mmd",
    "open_science_scenarios/scenario_04_T2_algo_majeur.mmd",
    "open_science_scenarios/scenario_05_T3_nouvel_algo_gouvernance.mmd",
]

MD_HEADER = """# Open Science — scenario state diagrams (BPS)

Bundled Mermaid for [`open_science_scenarios/`](open_science_scenarios/) only: one global machine, README (no diagram), and five scenario zooms. Regenerate this file and the HTML with `python3 scripts/render_open_science_scenarios_mermaid_html.py`.

**HTML**: [`OPEN_SCIENCE_SCENARIOS_MERMAID.html`](OPEN_SCIENCE_SCENARIOS_MERMAID.html) (same folder as `oss_plan_fh.css`).

---
"""


def slug_id(path: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", path).strip("-").lower()
    return "d-" + s[:120]


def intro_to_html(text: str) -> str:
    out: list[str] = []
    pos = 0
    for match in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", text):
        out.append(html.escape(text[pos : match.start()]))
        href = html.escape(match.group(2), quote=True)
        out.append(f'<a href="{href}">{html.escape(match.group(1))}</a>')
        pos = match.end()
    out.append(html.escape(text[pos:]))
    body = "".join(out)
    paras = [p.strip() for p in body.split("\n\n") if p.strip()]
    return "\n".join(f"<p>{p}</p>" for p in paras)


def build_scenarios_markdown() -> str:
    parts = [MD_HEADER.rstrip() + "\n"]
    for rel in SCENARIO_RELS:
        p = DOCS / rel
        raw = p.read_text(encoding="utf-8")
        if rel.endswith(".md"):
            parts.append(f"## `{rel}`\n\n")
            parts.append("_(Markdown source — see file in repo; not rendered as Mermaid.)_\n\n")
            parts.append(raw.rstrip() + "\n\n---\n")
        else:
            parts.append(f"## `{rel}`\n\n```mermaid\n{raw.rstrip()}\n```\n\n---\n")
    return "".join(parts).rstrip() + "\n"


def build_html_from_markdown(raw: str) -> str:
    m = re.match(r"^#\s+(.+?)\n\n(.*?)\n---\s*\n", raw, re.DOTALL)
    if not m:
        raise ValueError("Could not parse MD header (expect # title, intro, ---).")
    page_title = m.group(1).strip()
    intro_block = m.group(2).strip()
    rest = raw[m.end() :]

    pat = re.compile(r"^## `([^`]+)`\s*\n\n(.*?)(?=^## `|\Z)", re.MULTILINE | re.DOTALL)
    sections = list(pat.finditer(rest))

    toc_items = []
    sections_html = []
    diagram_count = 0

    for sec in sections:
        path = sec.group(1)
        body = sec.group(2).strip()
        sid = slug_id(path)

        if body.startswith("```mermaid"):
            end = body.rfind("```")
            if end <= 0:
                raise ValueError(f"Bad mermaid fence in section {path}")
            mermaid_src = body[len("```mermaid\n") : end].strip()
            diagram_count += 1
            toc_items.append(
                f'      <li><a href="#{sid}"><code>{html.escape(path)}</code></a></li>'
            )
            sections_html.append(
                f'    <section class="diagram-section" id="{sid}" aria-labelledby="{sid}-title">\n'
                f'      <h2 class="diagram-title" id="{sid}-title"><code>{html.escape(path)}</code></h2>\n'
                f'      <div class="mermaid">\n{mermaid_src}\n</div>\n'
                f"    </section>\n"
            )
        else:
            toc_items.append(
                f'      <li><a href="#{sid}"><code>{html.escape(path)}</code></a> (README)</li>'
            )
            prose_html = f"<div class='scenarios-readme-md'>{html.escape(body)}</div>"
            sections_html.append(
                f'    <section class="diagram-section" id="{sid}" aria-labelledby="{sid}-title">\n'
                f'      <h2 class="diagram-title" id="{sid}-title"><code>{html.escape(path)}</code></h2>\n'
                f"      {prose_html}\n"
                f"    </section>\n"
            )

    toc = "\n".join(toc_items)
    sections = "\n".join(sections_html)
    n = diagram_count

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(page_title)}</title>
  <link rel="stylesheet" href="oss_plan_fh.css" />
  <style>
    body.open-science-all-mermaid {{
      margin: 0;
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      line-height: 1.5;
      color: #0f172a;
      background: #f8fafc;
    }}
    .all-mermaid-wrap {{
      max-width: 72rem;
      margin: 0 auto;
      padding: 1.5rem 1.25rem 3rem;
    }}
    .all-mermaid-header h1 {{
      font-size: 1.65rem;
      font-weight: 700;
      margin: 0 0 0.75rem;
      letter-spacing: -0.02em;
    }}
    .all-mermaid-intro p {{
      margin: 0 0 0.75rem;
      color: #334155;
      max-width: 55rem;
    }}
    .all-mermaid-intro a {{
      color: #0369a1;
    }}
    .all-mermaid-legend {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem 1.25rem;
      padding: 0.75rem 1rem;
      margin: 1rem 0 1.5rem;
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      font-size: 0.9rem;
    }}
    .all-mermaid-toc {{
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 1rem 1.25rem;
      margin-bottom: 2rem;
    }}
    .all-mermaid-toc h2 {{
      font-size: 1rem;
      margin: 0 0 0.75rem;
    }}
    .all-mermaid-toc ul {{
      margin: 0;
      padding-left: 1.2rem;
      columns: 1;
      font-size: 0.85rem;
    }}
    .all-mermaid-toc a {{
      color: #0369a1;
      text-decoration: none;
    }}
    .diagram-section {{
      margin-bottom: 2.5rem;
      padding-bottom: 2rem;
      border-bottom: 1px solid #e2e8f0;
    }}
    .diagram-section:last-of-type {{
      border-bottom: none;
    }}
    .diagram-title {{
      font-size: 1.05rem;
      font-weight: 600;
      margin: 0 0 1rem;
    }}
    .diagram-title code {{
      font-size: 0.95em;
      background: #f1f5f9;
      padding: 0.15rem 0.4rem;
      border-radius: 4px;
    }}
    .diagram-section .mermaid {{
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 1.25rem;
      overflow-x: auto;
    }}
    .diagram-section .mermaid svg {{
      max-width: 100%;
      height: auto;
    }}
    .diagram-section .mermaid svg .nodeLabel,
    .diagram-section .mermaid svg .edgeLabel {{
      font-size: 13px !important;
      line-height: 1.35 !important;
    }}
    .scenarios-readme-md {{
      background: #fff;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 1rem 1.25rem;
      white-space: pre-wrap;
      font-size: 0.9rem;
      max-height: 70vh;
      overflow: auto;
    }}
    .all-mermaid-footer {{
      margin-top: 2rem;
      font-size: 0.85rem;
      color: #64748b;
    }}
  </style>
</head>
<body class="open-science-all-mermaid">
  <div class="all-mermaid-wrap">
    <header class="all-mermaid-header">
      <h1>{html.escape(page_title)}</h1>
      <div class="all-mermaid-intro">
        {intro_to_html(intro_block)}
      </div>
      <div class="all-mermaid-legend" role="list">
        <span role="listitem"><strong>[A]</strong> — automation (teal in global diagram)</span>
        <span role="listitem"><strong>[H]</strong> — human async (sky blue)</span>
        <span role="listitem"><strong>[M]</strong> — meeting / calendar (violet)</span>
        <span role="listitem"><strong>Thick border</strong> — typical wait / gate (queue, CI, merge)</span>
      </div>
    </header>

    <nav class="all-mermaid-toc" aria-label="Diagram table of contents">
      <h2>Contents ({n} Mermaid diagrams + README)</h2>
      <ul>
{toc}
      </ul>
    </nav>

    <main>
{sections}
    </main>

    <footer class="all-mermaid-footer">
      <p>Source: <code>OPEN_SCIENCE_SCENARIOS_MERMAID.md</code> — regenerate with
        <code>python3 scripts/render_open_science_scenarios_mermaid_html.py</code>.</p>
    </footer>
  </div>

  <script type="module">
    import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11.6.0/dist/mermaid.esm.min.mjs";
    mermaid.initialize({{
      startOnLoad: true,
      securityLevel: "loose",
      theme: "base",
      themeVariables: {{
        fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif",
        fontSize: "14px",
        primaryTextColor: "#0f172a",
        secondaryTextColor: "#334155",
        tertiaryTextColor: "#475569",
        lineColor: "#64748b",
        noteBkgColor: "#f1f5f9",
        noteTextColor: "#1e293b",
      }},
    }});
  </script>
</body>
</html>
"""


def main() -> None:
    md = build_scenarios_markdown()
    MD_PATH.write_text(md, encoding="utf-8")
    OUT_PATH.write_text(build_html_from_markdown(md), encoding="utf-8")
    print(f"Wrote {MD_PATH} and {OUT_PATH}")


if __name__ == "__main__":
    main()
