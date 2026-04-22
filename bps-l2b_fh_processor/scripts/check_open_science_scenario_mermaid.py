#!/usr/bin/env python3
"""Fail if scenario zooms regress CI nodes to thin merA (must use merBlockA)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "docs_assets" / "open_science_scenarios"
FILES = sorted(DIR.glob("scenario_*.mmd"))

# CI automation states must be styled as blocking gates (thick border).
BAD_CI = re.compile(
    r"class\s+[^;\n]*\bA_T[0-3]_CI\b[^;\n]*\bmerA\b",
    re.IGNORECASE,
)
BAD_RED = re.compile(
    r"class\s+[^;\n]*\bH_T[0-3]_CIrouge\b[^;\n]*\bmerH\b",
    re.IGNORECASE,
)

err = 0
for path in FILES:
    text = path.read_text(encoding="utf-8")
    for i, line in enumerate(text.splitlines(), 1):
        if BAD_CI.search(line) or BAD_RED.search(line):
            print(f"{path.name}:{i}: CI node must use merBlockA, not merA/merH: {line.strip()}", file=sys.stderr)
            err += 1

if err:
    sys.exit(1)
print(f"OK: {len(FILES)} scenario file(s) — no A_T*_CI → merA / H_T*_CIrouge → merH class lines.")
