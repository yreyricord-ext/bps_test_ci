#!/usr/bin/env python3
"""
Build OSS_PROJECT_PLAN_FH.html from OSS_PROJECT_PLAN_FH.md.

The checked-in full plan HTML is normally hand-maintained: §4 tables use Open Science badge markup
in the # column, Priority selects, and plan-task-* cell classes that this pipeline does not
recreate. Running this script overwrites those details unless you extend post-processing.

Post-processing: <em>TBD</em> / To be assigned / To be decided cells → text inputs (localStorage);
Category A–G tables get Do it? / Who; §10 immediate actions get Do it? / Who; one interactive script.

Optional: OPEN_SCIENCE_MASTER_FLOW injection; Mermaid boot when class="mermaid" is present.
"""

from __future__ import annotations

import argparse
import html
import re
import subprocess
import sys
from pathlib import Path

TOC_BLOCK = re.compile(
    r"^## Table of Contents\n\n(?:\d+\. \[.*?\]\(.*?\)\n)+?\n---\n\n",
    re.MULTILINE,
)

MASTER_MARKER_COMMENT = "<!-- OPEN_SCIENCE_MASTER_FLOW -->"
MASTER_DIV = '<div data-open-science-master-flow></div>'

LOCAL_NOTE = """<p class="local-links-note">Note: links to other repository files use relative paths; they work when this HTML file sits in the same tree as the rest of the checkout (e.g. opening via <code>file://</code> from a local clone).</p>"""

MERMAID_ESM_URL = "https://cdn.jsdelivr.net/npm/mermaid@11.6.0/dist/mermaid.esm.min.mjs"

MERMAID_BOOT_SCRIPT = f"""<script type="module">
import mermaid from "{MERMAID_ESM_URL}";
mermaid.initialize({{ startOnLoad: true, securityLevel: "loose", theme: "default" }});
</script>"""

TASK_TABLE_HEAD_SUFFIX = re.compile(
    r"(<th>Dependency</th>)(\s*</tr>\s*</thead>\s*<tbody>)",
    re.IGNORECASE,
)
# First §4 column is # (task id); optional Open Science badge span may precede the id text.
TASK_TABLE_ROW = re.compile(
    r"<tr>\s*<td[^>]*>(?:<span[^>]*class=\"plan-task-os-ci-badge\"[^>]*>.*?</span>\s*)?([A-Z]\d+)</td>.*?</tr>",
    re.DOTALL,
)

IMMEDIATE_SECTION_MARKER = 'id="10-immediate-actions-next-steps"'
IMMEDIATE_HEAD_PATCH = re.compile(
    r"(<th>Blocks</th>)(\s*</tr>\s*</thead>\s*<tbody>)",
    re.IGNORECASE,
)
IMMEDIATE_ROW = re.compile(r"<tr>\s*<td>(\d{1,2})</td>.*?</tr>", re.DOTALL)

EM_PLACEHOLDER_TD = re.compile(
    r"<td>\s*<em>(TBD|To be assigned|To be decided|To be decided \(Mar\. 27\))</em>\s*</td>",
)

PLAN_INTERACTIVE_SCRIPT = (
    "<script>\n"
    "/* oss_plan_fh_interactive_v1 */\n"
    "(function () {\n"
    '  var KEYS = { task: "oss_plan_fh_task_tracker_v1", tbd: "oss_plan_fh_tbd_v1", '
    'ia: "oss_plan_fh_ia_v1", raci: "oss_plan_fh_raci_v1" };\n'
    "  function load(key) {\n"
    '    try { return JSON.parse(localStorage.getItem(key) || "{}"); } catch (e) { return {}; }\n'
    "  }\n"
    "  function save(key, data) {\n"
    "    try { localStorage.setItem(key, JSON.stringify(data)); } catch (e) {}\n"
    "  }\n"
    "  function persistAll() {\n"
    "    var td = load(KEYS.task);\n"
    '    document.querySelectorAll("input.plan-task-select").forEach(function (cb) {\n'
    '      var id = cb.getAttribute("data-task-id");\n'
    "      if (!id) return;\n"
    "      if (!td[id]) td[id] = {};\n"
    "      td[id].selected = cb.checked;\n"
    "    });\n"
    '    document.querySelectorAll("input.plan-task-who-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-task-id");\n'
    "      if (!id) return;\n"
    "      if (!td[id]) td[id] = {};\n"
    "      td[id].who = inp.value;\n"
    "    });\n"
    "    save(KEYS.task, td);\n"
    "    var tb = load(KEYS.tbd);\n"
    '    document.querySelectorAll("input.plan-tbd-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-tbd-id");\n'
    "      if (id) tb[id] = inp.value;\n"
    "    });\n"
    "    save(KEYS.tbd, tb);\n"
    "    var ia = load(KEYS.ia);\n"
    '    document.querySelectorAll("input.plan-ia-select").forEach(function (cb) {\n'
    '      var id = cb.getAttribute("data-ia-id");\n'
    "      if (!id) return;\n"
    "      if (!ia[id]) ia[id] = {};\n"
    "      ia[id].selected = cb.checked;\n"
    "    });\n"
    '    document.querySelectorAll("input.plan-ia-who-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-ia-id");\n'
    "      if (!id) return;\n"
    "      if (!ia[id]) ia[id] = {};\n"
    "      ia[id].who = inp.value;\n"
    "    });\n"
    "    save(KEYS.ia, ia);\n"
    "    var rc = load(KEYS.raci);\n"
    '    document.querySelectorAll("input.plan-raci-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-raci-id");\n'
    "      if (id) rc[id] = inp.value;\n"
    "    });\n"
    "    save(KEYS.raci, rc);\n"
    "  }\n"
    "  function hydrate() {\n"
    "    var td = load(KEYS.task);\n"
    '    document.querySelectorAll("input.plan-task-select").forEach(function (cb) {\n'
    '      var id = cb.getAttribute("data-task-id");\n'
    "      if (id && td[id] && td[id].selected) cb.checked = true;\n"
    "      cb.addEventListener('change', persistAll);\n"
    "    });\n"
    '    document.querySelectorAll("input.plan-task-who-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-task-id");\n'
    "      if (id && td[id] && td[id].who) inp.value = td[id].who;\n"
    "      inp.addEventListener('input', persistAll);\n"
    "    });\n"
    "    var tb = load(KEYS.tbd);\n"
    '    document.querySelectorAll("input.plan-tbd-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-tbd-id");\n'
    "      if (id && tb[id]) inp.value = tb[id];\n"
    "      inp.addEventListener('input', persistAll);\n"
    "    });\n"
    "    var ia = load(KEYS.ia);\n"
    '    document.querySelectorAll("input.plan-ia-select").forEach(function (cb) {\n'
    '      var id = cb.getAttribute("data-ia-id");\n'
    "      if (id && ia[id] && ia[id].selected) cb.checked = true;\n"
    "      cb.addEventListener('change', persistAll);\n"
    "    });\n"
    '    document.querySelectorAll("input.plan-ia-who-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-ia-id");\n'
    "      if (id && ia[id] && ia[id].who) inp.value = ia[id].who;\n"
    "      inp.addEventListener('input', persistAll);\n"
    "    });\n"
    "    var rc = load(KEYS.raci);\n"
    '    document.querySelectorAll("input.plan-raci-input").forEach(function (inp) {\n'
    '      var id = inp.getAttribute("data-raci-id");\n'
    "      if (id && Object.prototype.hasOwnProperty.call(rc, id)) inp.value = rc[id];\n"
    "      inp.addEventListener('input', persistAll);\n"
    "    });\n"
    "  }\n"
    "  if (document.readyState === 'loading')\n"
    "    document.addEventListener('DOMContentLoaded', hydrate);\n"
    "  else\n"
    "    hydrate();\n"
    "})();\n"
    "</script>\n"
)


def _em_placeholder_cells_to_inputs(doc: str) -> str:
    if "plan-tbd-input" in doc:
        return doc
    n = [0]

    def sub(m: re.Match[str]) -> str:
        n[0] += 1
        label = m.group(1)
        tid = f"tbd-{n[0]:04d}"
        ph = html.escape(label)
        return (
            f'<td class="plan-tbd-td"><input type="text" class="plan-tbd-input" '
            f'data-tbd-id="{tid}" placeholder="{ph}" size="14" '
            f'aria-label="Fill: {ph}" /></td>'
        )

    return EM_PLACEHOLDER_TD.sub(sub, doc)


def _enhance_plan_task_tables(doc: str) -> str:
    if "plan-task-select" in doc:
        return doc

    def thead_repl(m: re.Match[str]) -> str:
        return (
            m.group(1)
            + '\n<th class="plan-task-track-th" title="Stored in browser localStorage">Do it?</th>'
            + '\n<th class="plan-task-track-th" title="Stored in browser localStorage">Who (tracker)</th>'
            + m.group(2)
        )

    html2, n = TASK_TABLE_HEAD_SUFFIX.subn(thead_repl, doc)
    if n == 0:
        return doc

    def row_repl(m: re.Match[str]) -> str:
        row = m.group(0)
        if "plan-task-select" in row:
            return row
        tid = m.group(1)
        cells = (
            '<td class="plan-task-track-td"><input type="checkbox" class="plan-task-select" '
            f'data-task-id="{html.escape(tid)}" title="Include this task / mark done" '
            f'aria-label="Task {html.escape(tid)}: include or done" /></td>'
            '<td class="plan-task-track-td"><input type="text" class="plan-task-who-input" '
            f'data-task-id="{html.escape(tid)}" placeholder="Name / team" '
            f'aria-label="Who does task {html.escape(tid)}" size="14" /></td>'
        )
        stripped = row.rstrip()
        if not stripped.endswith("</tr>"):
            return row
        return stripped[:-5].rstrip() + cells + "\n</tr>"

    return TASK_TABLE_ROW.sub(row_repl, html2)


def _patch_immediate_table(table: str) -> str:
    table2, n = IMMEDIATE_HEAD_PATCH.subn(
        lambda m: m.group(1)
        + '\n<th class="plan-task-track-th">Do it?</th>\n<th class="plan-task-track-th">Who</th>'
        + m.group(2),
        table,
        count=1,
    )
    if n == 0:
        return table

    def row_repl(m: re.Match[str]) -> str:
        row = m.group(0)
        if "plan-ia-select" in row:
            return row
        num = int(m.group(1))
        iid = f"IA{num}"
        cells = (
            '<td class="plan-task-track-td"><input type="checkbox" class="plan-ia-select" '
            f'data-ia-id="{html.escape(iid)}" title="Do this action" aria-label="Immediate action {num}" /></td>'
            '<td class="plan-task-track-td"><input type="text" class="plan-ia-who-input" '
            f'data-ia-id="{html.escape(iid)}" placeholder="Who" size="12" /></td>'
        )
        stripped = row.rstrip()
        if not stripped.endswith("</tr>"):
            return row
        return stripped[:-5].rstrip() + cells + "\n</tr>"

    return IMMEDIATE_ROW.sub(row_repl, table2)


def _enhance_immediate_actions_table(doc: str) -> str:
    if "plan-ia-select" in doc:
        return doc
    pos = doc.find(IMMEDIATE_SECTION_MARKER)
    if pos == -1:
        return doc
    chunk_end = doc.find("<h2", pos + 20)
    if chunk_end == -1:
        chunk_end = len(doc)
    pre = doc[:pos]
    chunk = doc[pos:chunk_end]
    post = doc[chunk_end:]
    t0 = chunk.find("<table>")
    if t0 == -1:
        return doc
    t1 = chunk.find("</table>", t0)
    if t1 == -1:
        return doc
    end = t1 + len("</table>")
    old_t = chunk[t0:end]
    new_t = _patch_immediate_table(old_t)
    return pre + chunk[:t0] + new_t + chunk[end:] + post


def _inject_plan_interactive_script(html: str) -> str:
    if "oss_plan_fh_interactive_v1" in html:
        return html
    if not any(
        s in html
        for s in (
            "plan-task-select",
            "plan-tbd-input",
            "plan-ia-select",
            "plan-raci-input",
        )
    ):
        return html
    lower = html.lower()
    idx = lower.rfind("</body>")
    if idx == -1:
        return html
    return html[:idx] + PLAN_INTERACTIVE_SCRIPT + html[idx:]


def _postprocess_plan_html(full_html: str) -> str:
    full_html = _em_placeholder_cells_to_inputs(full_html)
    full_html = _enhance_plan_task_tables(full_html)
    full_html = _enhance_immediate_actions_table(full_html)
    full_html = _inject_plan_interactive_script(full_html)
    full_html = _inject_mermaid_if_needed(full_html)
    return full_html


def _repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _preprocess_md(raw: str) -> str:
    replaced, n = TOC_BLOCK.subn(
        "<h2>Table of Contents</h2>\n\n[TOC]\n\n---\n\n",
        raw,
        count=1,
    )
    if n != 1:
        raise SystemExit("Expected exactly one '## Table of Contents' block to replace.")
    return replaced


def _markdown_to_fragment(md: str) -> str:
    import markdown
    from markdown.extensions.toc import TocExtension

    return markdown.markdown(
        md,
        extensions=[
            TocExtension(permalink=False, toc_depth=3),
            "tables",
            "fenced_code",
            "sane_lists",
        ],
    )


def _inject_master_flow(fragment: str, root: Path) -> str:
    if MASTER_MARKER_COMMENT not in fragment and MASTER_DIV not in fragment:
        return fragment
    master_path = root / "docs_assets" / "oss_open_science_master.html"
    if not master_path.is_file():
        raise SystemExit(f"Missing master flow fragment: {master_path}")
    body = master_path.read_text(encoding="utf-8").strip()
    if MASTER_MARKER_COMMENT in fragment:
        return fragment.replace(MASTER_MARKER_COMMENT, body, 1)
    return fragment.replace(MASTER_DIV, body, 1)


def _wrap_html(fragment: str, *, title: str, css_href: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" href="{html.escape(css_href)}" />
</head>
<body>
{LOCAL_NOTE}
{fragment}
</body>
</html>
"""


def _try_pandoc(md_path: Path, css_href_from_md_parent: str, title: str) -> str | None:
    try:
        r = subprocess.run(
            [
                "pandoc",
                str(md_path),
                "-o",
                "-",
                "--standalone",
                "--toc",
                "--toc-depth=3",
                f"--metadata=title={title}",
                f"--css={css_href_from_md_parent}",
            ],
            cwd=str(md_path.parent),
            capture_output=True,
            text=True,
            check=True,
        )
        return r.stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def _inject_mermaid_if_needed(html: str) -> str:
    if 'class="mermaid"' not in html:
        return html
    if "mermaid.initialize" in html:
        return html
    lower = html.lower()
    idx = lower.rfind("</body>")
    if idx == -1:
        return html
    return html[:idx] + MERMAID_BOOT_SCRIPT + "\n" + html[idx:]


def _inject_after_body_open(html: str, snippet: str) -> str:
    lower = html.lower()
    idx = lower.find("<body>")
    if idx == -1:
        return html
    end = idx + len("<body>")
    return html[:end] + "\n" + snippet + "\n" + html[end:]


def build(*, use_pandoc: bool = False) -> None:
    root = _repo_root()
    md_path = root / "OSS_PROJECT_PLAN_FH.md"
    out_path = root / "OSS_PROJECT_PLAN_FH.html"
    css_path = root / "docs_assets" / "oss_plan_fh.css"
    css_href = css_path.relative_to(root).as_posix()

    if not md_path.is_file():
        raise SystemExit(f"Missing source: {md_path}")
    if not css_path.is_file():
        raise SystemExit(f"Missing stylesheet: {css_path}")

    title = "Project Plan - Open-Sourcing the Forest Height (FH) Processor"
    raw = md_path.read_text(encoding="utf-8")

    full_html: str | None = None

    if use_pandoc:
        full_html = _try_pandoc(md_path, css_href, title)
        if full_html is None:
            print("pandoc not available or failed; using Python-Markdown.", file=sys.stderr)

    if full_html is None:
        md = _preprocess_md(raw)
        fragment = _markdown_to_fragment(md)
        fragment = _inject_master_flow(fragment, root)
        full_html = _wrap_html(fragment, title=title, css_href=css_href)
    else:
        if "local-links-note" not in full_html:
            full_html = _inject_after_body_open(full_html, LOCAL_NOTE)
        full_html = _inject_master_flow(full_html, root)

    full_html = _postprocess_plan_html(full_html)

    out_path.write_text(full_html, encoding="utf-8")
    print(f"Wrote {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render OSS project plan Markdown to HTML.")
    parser.add_argument(
        "--pandoc",
        action="store_true",
        help="Try pandoc first (falls back to Python-Markdown on failure).",
    )
    args = parser.parse_args()
    build(use_pandoc=args.pandoc)


if __name__ == "__main__":
    main()
