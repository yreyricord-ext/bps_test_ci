#!/usr/bin/env python3
"""§4 task tables: [A] automation rows first, then others; each group by task number."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

HTML_PLAN = ROOT / "OSS_PROJECT_PLAN_FH.html"
MD_PLAN = ROOT / "OSS_PROJECT_PLAN_FH.md"

HTML_START = '<h2 id="4-task-list-by-category">'
HTML_END = '<h2 id="5-roles-and-responsibilities-raci">'

MD_START = "## 4. Task List by Category"
MD_END = "## 5. Roles and Responsibilities (RACI)"

ROW_RE_HTML = re.compile(r"<tr>\s*(.*?)\s*</tr>\s*", re.DOTALL)

MD_HEADER = "| # | Task | Dependency |"
MD_SEP = "|---|------|------------|"
MD_ROW = re.compile(
    r"^\|\s*([A-G]\d{1,2})\s*\|\s*(.+)\s*\|\s*(.+)\s*\|\s*$"
)

BADGE_IDS = {
    "A1",
    "A7",
    "A8",
    "A10",
    "A11",
    "B4",
    "C1",
    "D3",
    "D4",
    "D8",
    "E1",
    "E2",
    "E3",
    "E4",
    "E5",
    "E6",
    "E7",
    "E8",
    "E9",
    "G1",
    "G2",
    "G4",
    "G5",
    "G6",
    "G8",
}


def _sort_html_table(table_html: str) -> str:
    if "<th>#</th>" not in table_html or "plan-task-id-td" not in table_html:
        return table_html
    m_tb = re.search(r"(<tbody>\s*)(.*?)(\s*</tbody>)", table_html, re.DOTALL)
    if not m_tb:
        return table_html
    pre, body, post = m_tb.group(1), m_tb.group(2), m_tb.group(3)
    parsed: list[tuple[tuple[int, int], str]] = []
    for m in ROW_RE_HTML.finditer(body):
        chunk = m.group(0)
        idm = re.search(r'data-task-id="([A-G]\d+)"', chunk)
        if not idm:
            continue
        tid = idm.group(1)
        is_a = "plan-task-os-ci-badge" in chunk
        parsed.append(((0 if is_a else 1, int(tid[1:])), chunk))
    if len(parsed) < 2:
        return table_html
    parsed.sort(key=lambda x: x[0])
    new_body = "".join(p[1] for p in parsed)
    return table_html[: m_tb.start()] + pre + new_body + post + table_html[m_tb.end() :]


def _patch_html_legend(section: str) -> str:
    old = (
        "Rows are in <strong>task id order</strong> (A1, A2, … within each category). The "
        "<strong>#</strong> column shows the <code>[A]</code> badge next to the task id for automation "
        "tasks. Those tasks implement or directly feed"
    )
    new = (
        "Within each category, <strong><code>[A]</code> tasks are listed first</strong>; the "
        "<strong>#</strong> column shows the <code>[A]</code> badge next to the task id for those rows. "
        "Those tasks implement or directly feed"
    )
    if old not in section:
        raise SystemExit("HTML legend fragment not found (task id order)")
    return section.replace(old, new, 1)


def _patch_md_legend(section: str) -> str:
    old = (
        "use **task id order** (A1, A2, …) within each category; in the HTML plan the **`[A]`** badge "
        "appears in the **#** column beside the task id for automation tasks (no row background)."
    )
    new = (
        "list **[A]** automation tasks **first** within each category; in the HTML plan the **`[A]`** "
        "badge appears in the **#** column beside the task id for those rows (no row background)."
    )
    if old not in section:
        raise SystemExit("MD Open Science fragment not found (task id order)")
    return section.replace(old, new, 1)


def _sort_md_table(lines: list[str]) -> list[str]:
    if not lines or lines[0].strip() != MD_HEADER:
        raise SystemExit(f"Bad MD header: {lines[0]!r}")
    if len(lines) < 2 or lines[1].strip() != MD_SEP:
        raise SystemExit(f"Bad MD sep: {lines[1]!r}")
    body: list[tuple[tuple[int, int], str]] = []
    for line in lines[2:]:
        if not line.strip():
            continue
        m = MD_ROW.match(line)
        if not m:
            raise SystemExit(f"Bad MD row: {line[:100]!r}")
        tid, tcol, dcol = m.group(1), m.group(2), m.group(3)
        is_a = tid in BADGE_IDS
        row_line = f"| {tid} | {tcol} | {dcol} |"
        body.append(((0 if is_a else 1, int(tid[1:])), row_line))
    body.sort(key=lambda x: x[0])
    return [MD_HEADER, MD_SEP] + [x[1] for x in body]


def main() -> None:
    ht = HTML_PLAN.read_text(encoding="utf-8")
    i = ht.index(HTML_START)
    j = ht.index(HTML_END)
    before, section, after = ht[:i], ht[i:j], ht[j:]
    pos = 0
    parts: list[str] = []
    n = 0
    while True:
        t0 = section.find("<table>", pos)
        if t0 == -1:
            parts.append(section[pos:])
            break
        t1 = section.find("</table>", t0) + len("</table>")
        parts.append(section[pos:t0])
        tbl = section[t0:t1]
        if "plan-task-track-th" in tbl and "plan-task-id-td" in tbl:
            tbl = _sort_html_table(tbl)
            n += 1
        parts.append(tbl)
        pos = t1
    if n != 7:
        raise SystemExit(f"Expected 7 §4 task tables, got {n}")
    section = _patch_html_legend("".join(parts))
    HTML_PLAN.write_text(before + section + after, encoding="utf-8")
    print(f"OK: {HTML_PLAN.name} — [A] tasks first")

    mt = MD_PLAN.read_text(encoding="utf-8")
    i = mt.index(MD_START)
    j = mt.index(MD_END)
    head, section, tail = mt[:i], mt[i:j], mt[j:]
    section = _patch_md_legend(section)
    lines = section.split("\n")
    out: list[str] = []
    k = 0
    n_md = 0
    while k < len(lines):
        if lines[k].strip() == MD_HEADER:
            block = [lines[k]]
            k += 1
            while k < len(lines) and lines[k].strip().startswith("|"):
                block.append(lines[k])
                k += 1
            out.extend(_sort_md_table(block))
            if k < len(lines) and not lines[k].strip():
                out.append("")
            n_md += 1
            continue
        out.append(lines[k])
        k += 1
    if n_md != 7:
        raise SystemExit(f"Expected 7 MD tables, got {n_md}")
    MD_PLAN.write_text(head + "\n".join(out) + tail, encoding="utf-8")
    print(f"OK: {MD_PLAN.name} — [A] tasks first")


if __name__ == "__main__":
    main()
