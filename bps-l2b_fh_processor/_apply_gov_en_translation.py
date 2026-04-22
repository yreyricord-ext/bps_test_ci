#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-shot translation pass for GOVERNANCE_WORKSHOP_QUESTION_TABLES_BPS_V2_EN.html.
   Run from repo: python3 _apply_gov_en_translation.py
   Order: longest / most specific strings first where needed."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATH = ROOT / "GOVERNANCE_WORKSHOP_QUESTION_TABLES_BPS_V2_EN.html"


def main():
    t = PATH.read_text(encoding="utf-8")

    # --- Ordered replacements (French → English) ---
    pairs = [
        # Script / storage (must differ from FR file)
        (
            "/* Incrémenter si le HTML par défaut change (sinon localStorage écrase le fichier avec d’anciennes saisies). */\nconst STORAGE_KEY = 'gov_bps_v42';",
            "/* Bump if default HTML changes (otherwise localStorage may overwrite the file with old entries). */\nconst STORAGE_KEY = 'gov_bps_workshop_en_v1';",
        ),
        # Global mechanical
        ('data-placeholder="Notes / modifications…"', 'data-placeholder="Notes / changes…"'),
        ("<span class=\"validate-badge\">Validé</span>", "<span class=\"validate-badge\">Validated</span>"),
        ('aria-label="Valeur RACI ', 'aria-label="RACI value '),
        ("Cochez <strong>Validé</strong>", "Check <strong>Validated</strong>"),
        # Footer & print
        (
            "Imprimer / Sauvegarder en PDF",
            "Print / Save as PDF",
        ),
        (
            "SPDX-License-Identifier: MIT — document de facilitation BIOMASS BPS (tous processeurs) · v8 avril 2026.",
            "SPDX-License-Identifier: MIT — BIOMASS BPS facilitation document (all processors) · v8 April 2026.",
        ),
        # RACI table header & rows (partial — rest in big blocks)
        ("<th class=\"raci-th raci-th-domain\">Domaine de tâches</th>", '<th class="raci-th raci-th-domain">Task domain</th>'),
        (
            '<div class="raci-legend"><span><span class="leg" style="background:#dbeafe;color:#1e40af;">R</span> Réalise</span><span><span class="leg" style="background:#fee2e2;color:#991b1b;">A</span> Accountable</span><span><span class="leg" style="background:#ede9fe;color:#5b21b6;">RA</span> Réalise &amp; Accountable</span><span><span class="leg" style="background:#fef9c3;color:#854d0e;">C</span> Consulté</span><span><span class="leg" style="background:#f1f5f9;color:#475569;">I</span> Informé</span><span><span class="leg" style="background:#f8fafc;color:#cbd5e1;">−</span> Sans rôle</span> · <em>Cliquez sur une cellule pour modifier · Rôles : Tech. Lead (ARESYS) · Scientific Lead · ESA Tech. Officer · Open Science Mgr (ACRI-ST) · Ext. maint.</em></div>',
            '<div class="raci-legend"><span><span class="leg" style="background:#dbeafe;color:#1e40af;">R</span> Responsible</span><span><span class="leg" style="background:#fee2e2;color:#991b1b;">A</span> Accountable</span><span><span class="leg" style="background:#ede9fe;color:#5b21b6;">RA</span> Responsible &amp; Accountable</span><span><span class="leg" style="background:#fef9c3;color:#854d0e;">C</span> Consulted</span><span><span class="leg" style="background:#f1f5f9;color:#475569;">I</span> Informed</span><span><span class="leg" style="background:#f8fafc;color:#cbd5e1;">−</span> No role</span> · <em>Click a cell to edit · Roles: Tech. Lead (ARESYS) · Scientific Lead · ESA Tech. Officer · Open Science Mgr (ACRI-ST) · Ext. maint.</em></div>',
        ),
        (
            '<p class="embed-caption">Matrice RACI — rôles issus de GOVERNANCE.md · cliquez sur une cellule pour modifier</p>',
            '<p class="embed-caption">RACI matrix — roles from GOVERNANCE.md · click a cell to edit</p>',
        ),
    ]

    for old, new in pairs:
        if old not in t:
            raise SystemExit(f"Missing fragment ({len(old)} chars): {old[:80]}…")
        t = t.replace(old, new, 1)

    PATH.write_text(t, encoding="utf-8")
    print("OK:", PATH)


if __name__ == "__main__":
    main()
