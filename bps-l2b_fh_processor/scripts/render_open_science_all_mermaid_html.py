#!/usr/bin/env python3
"""Legacy entry point: scenario HTML is no longer built from OPEN_SCIENCE_ALL_MERMAID.md.

The full Markdown bundle [`docs_assets/OPEN_SCIENCE_ALL_MERMAID.md`](../docs_assets/OPEN_SCIENCE_ALL_MERMAID.md)
remains for editors that want every `.mmd` in one file. For the HTML page with **only**
`open_science_scenarios/` diagrams (plus README), run:

    python3 scripts/render_open_science_scenarios_mermaid_html.py

That writes `docs_assets/OPEN_SCIENCE_SCENARIOS_MERMAID.md` and `.html`.
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def main() -> None:
    scenarios = REPO / "scripts" / "render_open_science_scenarios_mermaid_html.py"
    runpy.run_path(str(scenarios), run_name="__main__")
    print(
        "\nNote: OPEN_SCIENCE_ALL_MERMAID.html is not generated anymore.\n"
        "Open docs_assets/OPEN_SCIENCE_SCENARIOS_MERMAID.html for the scenario diagrams.",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
