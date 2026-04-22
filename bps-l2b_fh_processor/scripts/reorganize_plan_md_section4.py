#!/usr/bin/env python3
"""§4 Markdown: remove [A] column, sort [A] tasks first per category table."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MD = ROOT / "OSS_PROJECT_PLAN_FH.md"

START = "## 4. Task List by Category"
END = "## 5. Roles and Responsibilities (RACI)"

HEADER_OLD = "| [A] | # | Task | Dependency |"
HEADER_NEW = "| # | Task | Dependency |"
SEP_OLD = "|-----|-----|------|------------|"
SEP_NEW = "|---|------|------------|"

ROW_RE = re.compile(
    r"^\|\s*(\[A\]|)\s*\|\s*([A-G]\d{1,2})\s*\|\s*(.+)\s*\|\s*(.+)\s*\|\s*$"
)


def _transform_table(lines: list[str]) -> list[str]:
    if not lines or lines[0].strip() != HEADER_OLD:
        raise SystemExit(f"Unexpected table header: {lines[0]!r}")
    if len(lines) < 2 or lines[1].strip() != SEP_OLD:
        raise SystemExit(f"Unexpected table sep: {lines[1]!r}")
    out = [HEADER_NEW, SEP_NEW]
    body: list[tuple[bool, int, str]] = []
    for line in lines[2:]:
        if not line.strip():
            continue
        m = ROW_RE.match(line)
        if not m:
            raise SystemExit(f"Bad row: {line[:80]!r}...")
        mark, tid, task_col, dep_col = m.group(1), m.group(2), m.group(3), m.group(4)
        is_a = mark == "[A]"
        row_line = f"| {tid} | {task_col} | {dep_col} |"
        body.append((is_a, int(tid[1:]), row_line))
    body.sort(key=lambda x: (0 if x[0] else 1, x[1]))
    out.extend(t[2] for t in body)
    return out


def main() -> None:
    text = MD.read_text(encoding="utf-8")
    i = text.index(START)
    j = text.index(END)
    head, section, tail = text[:i], text[i:j], text[j:]

    note_old = (
        "use a **first column** (`[A]`) for the automation marker when applicable; "
        "the **#** column holds the task id only (no row background)."
    )
    note_new = (
        "list **[A]** automation tasks **first** within each category in section 4; "
        "in the HTML plan the **`[A]`** badge appears in the **#** column beside the task id for those rows (no row background)."
    )
    if note_old not in section:
        raise SystemExit("Open Science note fragment not found")
    section = section.replace(note_old, note_new, 1)

    lines = section.split("\n")
    out_lines: list[str] = []
    i = 0
    n_tables = 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == HEADER_OLD:
            block = [line]
            i += 1
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            out_lines.extend(_transform_table(block))
            n_tables += 1
            if i < len(lines) and not lines[i].strip():
                out_lines.append("")
            continue
        out_lines.append(line)
        i += 1

    if n_tables != 7:
        raise SystemExit(f"Expected 7 task tables, got {n_tables}")

    MD.write_text(head + "\n".join(out_lines) + tail, encoding="utf-8")
    print("OK: OSS_PROJECT_PLAN_FH.md §4 tables + note updated")


if __name__ == "__main__":
    main()
