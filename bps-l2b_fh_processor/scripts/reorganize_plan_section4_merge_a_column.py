#!/usr/bin/env python3
"""§4: drop dedicated [A] column; merge badge into # column; list [A] tasks first per table."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "OSS_PROJECT_PLAN_FH.html"

START = '<h2 id="4-task-list-by-category">'
END = '<h2 id="5-roles-and-responsibilities-raci">'

THEAD_PATTERN = re.compile(
    r"<thead>\s*<tr>\s*"
    r'<th scope="col" class="plan-task-auto-th"[^>]*>\[A\]</th>\s*'
    r"<th>#</th>",
    re.IGNORECASE | re.DOTALL,
)

ROW_RE = re.compile(
    r"<tr>\s*"
    r'<td class="plan-task-auto-td">(.*?)</td>\s*'
    r'<td class="plan-task-id-td">([A-G]\d+)</td>'
    r"(.*?)</tr>",
    re.DOTALL,
)


def _merge_id_cell(auto_inner: str, tid: str) -> str:
    inner = auto_inner.strip()
    if "plan-task-os-ci-badge" in inner:
        return f'<td class="plan-task-id-td">{inner} {tid}</td>'
    return f'<td class="plan-task-id-td">{tid}</td>'


def _process_table(table_html: str) -> str:
    table_html, n_h = THEAD_PATTERN.subn("<thead>\n<tr>\n<th>#</th>", table_html, count=1)
    if n_h != 1:
        raise SystemExit(f"Expected one [A] thead per table, got {n_h}")

    m_tb = re.search(r"(<tbody>\s*)(.*?)(\s*</tbody>)", table_html, re.DOTALL)
    if not m_tb:
        raise SystemExit("Missing tbody")
    pre, body, post = m_tb.group(1), m_tb.group(2), m_tb.group(3)
    parsed: list[tuple[bool, int, str]] = []
    for m in ROW_RE.finditer(body):
        auto_inner, tid, rest = m.group(1), m.group(2), m.group(3)
        is_a = "plan-task-os-ci-badge" in auto_inner
        row = f"<tr>\n{_merge_id_cell(auto_inner, tid)}{rest}\n</tr>"
        parsed.append((is_a, int(tid[1:]), row))
    if not parsed:
        raise SystemExit("No task rows parsed in table")
    parsed.sort(key=lambda x: (0 if x[0] else 1, x[1]))
    new_body = "\n".join(p[2] for p in parsed)
    return table_html[: m_tb.start()] + pre + new_body + post + table_html[m_tb.end() :]


def main() -> None:
    text = PLAN.read_text(encoding="utf-8")
    i = text.index(START)
    j = text.index(END)
    before, section, after = text[:i], text[i:j], text[j:]

    pos = 0
    parts: list[str] = []
    n_tables = 0
    while True:
        t0 = section.find("<table>", pos)
        if t0 == -1:
            parts.append(section[pos:])
            break
        t1 = section.find("</table>", t0) + len("</table>")
        parts.append(section[pos:t0])
        tbl = section[t0:t1]
        if "plan-task-auto-th" in tbl:
            tbl = _process_table(tbl)
            n_tables += 1
        parts.append(tbl)
        pos = t1

    if n_tables != 7:
        raise SystemExit(f"Expected 7 §4 task tables, transformed {n_tables}")

    legend_old = (
        "The <strong>first column</strong> (<code>[A]</code>) marks tasks that implement or directly feed"
    )
    legend_new = (
        "Within each category, <strong><code>[A]</code> tasks are listed first</strong>; the "
        "<strong>#</strong> column shows the <code>[A]</code> badge next to the task id for those rows. "
        "Those tasks implement or directly feed"
    )
    section = "".join(parts)
    if legend_old not in section:
        raise SystemExit("Legend substring not found")
    section = section.replace(legend_old, legend_new, 1)

    other = "other rows leave that cell empty. Task IDs stay in the <strong>#</strong> column."
    other_new = "other rows have id only in the <strong>#</strong> column."
    if other not in section:
        raise SystemExit("Legend follow-up not found")
    section = section.replace(other, other_new, 1)

    PLAN.write_text(before + section + after, encoding="utf-8")
    print("OK: §4 — merged [A] into #, [A] rows first, legend updated")


if __name__ == "__main__":
    main()
