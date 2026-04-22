# Open Science — ce que le schéma doit transmettre (5 scénarios)

Document de préparation à la présentation : il décrit **ce que l’audience doit comprendre en une slide ou un diagramme**, et comment les **cinq familles de changements** se mappent sur l’arbre A–E, les **tiers**, les **gates** (CI, humain async, réunion), et les **obligations de justification / revue scientifique**.

Référence diagramme HTML : [OSS_PROJECT_PLAN_FH.html](OSS_PROJECT_PLAN_FH.html) (bloc *Open Science master flow*, ancre `#uf-state-global`). Régénération : `python3 scripts/render_plan_html.py`.

---

## 1. Message clé en 30 secondes

| Symbole | Signification | Nature de l’attente |
|--------|----------------|---------------------|
| **A** | CI / checks automatiques (GitHub Actions) | Boucles courtes (minutes à ~1 h, TBD) |
| **H** | Actions humaines **asynchrones** (issue, PR, commentaires, approbations) | Jours ouvrés (TBD) |
| **M** | **Synchrones** au sens calendrier : réunion ou instance à créneau (board, clinic, gouvernance) | Dépend des créneaux projet (TBD) |

- **Tier 0 / 1** : surtout **A + H** ; peu ou pas de **M** obligatoire.
- **Tier 2 / 3** : **justification scientifique plus lourde** sur la PR (et hors PR pour V3 / dossiers) ; **revue scientifique formelle** via **Tier2ReviewBoard** (**M**) en T2, et **gouvernance ESA** (**M**) en T3.

---

## 2. Les cinq scénarios (mapping vers le schéma)

### Scénario 1 — Modification de la documentation

- **Intent** : README, guide utilisateur, commentaires, doc technique **sans** changement de comportement des sorties produit ni algo.
- **Arbre A–E** : en général **A = oui** (documentation / CI config seulement) → **Tier 0**.
- **Validations visibles sur le schéma** : **[A]** CI (lint, build doc si applicable) ; **[H]** relecture **CoreMaintainer** async.
- **Justification scientifique** : en général **non requise** (sauf doc scientifique à risque, auquel cas remonter en Tier 1 par décision mainteneur).
- **Revue scientifique (ModuleExpert)** : **non obligatoire** en T0.

### Scénario 2 — Bug fix sans impact sur les sorties

- **Intent** : correctif interne, refactor, bug **ne modifiant pas** les sorties par défaut ni le sens produit exposé.
- **Arbre A–E** : **B = oui** → **Tier 0**.
- **Validations** : **[A]** V0 CI ; **[H]** 1 CoreMaintainer.
- **Justification scientifique** : **légère ou nulle** selon complexité ; pas d’exigence V1 systématique si le risque sortie est nul.
- **Revue scientifique formelle** : **non** (T0).

### Scénario 3 — Algo mineur / bugfix **impactant les sorties** (changement paramétrique, impact borné)

- **Intent** : changement qui **modifie** sorties par défaut, sens produit, ou incertitudes exposées, mais **sans** nouveau grand algorithme ni refonte majeure.
- **Arbre A–E** : typiquement **E = oui** (paramétrique / mineur à impact borné) → **Tier 1** ; parfois chemin **D2** (expérimental, défauts inchangés) peut réduire le formalisme (voir plan A5 / experimental).
- **Validations** : **[A]** CI V0 ; **[H]** **justification scientifique légère dans la PR** au niveau **V1** (description de l’effet, fixtures, métriques synthétiques) ; puis approbations **ScientificModuleExpert** puis **CoreMaintainer** (tout **async** sur GitHub).
- **Revue scientifique** : **oui, en asynchrone** (ModuleExpert) — **pas** d’instance **M** obligatoire sauf demande d’alignement (clinic optionnelle).

### Scénario 4 — Modification d’algorithme **majeure** (TDS, validation étendue, traçabilité forte)

- **Intent** : refonte ou nouveau développement **lourd** : impact scientifique fort, besoin de **TDS / document de conception**, campagnes de validation, parfois référence externe.
- **Arbre A–E** : **C = oui** (sorties / sens produit) et **D = oui** (nouvel algo) avec **D2 = non** (pas seulement mode expérimental sans impact défauts) → **Tier 2** ; **proposal** + **plan de validation** sur issue avant / en parallèle de la grosse PR.
- **Validations** : **[A]** CI sur la PR ; **[H]** rédaction **dossier V3**, rapports, artefacts ; **[M]** **Tier2ReviewBoard** (décision **synchrone** au calendrier du projet).
- **Justification scientifique** : **étendue** — contenu PR + livrables V3 (selon `scientific_validation_levels.md` et plan convenu sur l’issue). **TDS / doc d’algo** : à inclure dans le **plan de validation** ou les exigences board quand le projet l’exige.
- **Revue scientifique** : **formelle** — collège board (ModuleExpert, OS Lead, représentation ESA, CoreMaintainers, etc., selon gouvernance).

### Scénario 5 — **Gouvernance / politique / release** (Tier 3)

- **Intent** : décision **ESA / programme** (politique produit, release, gouvernance) ; le fichier zoom `scenario_05_*.mmd` illustre l’entrée **`policy_governance_T3`** depuis **Q_E** (un dossier de type T2 peut précéder la réunion de gouvernance).
- **Arbre A–E** : **Q_E** avec branche **`policy_governance_T3`** → **Tier 3** (voir machine globale).
- **Validations** : **[M]** gouvernance ESA + **[H]** mise en œuvre ; en amont, souvent parcours **T2-like** pour la preuve scientifique avant décision politique.
- **Justification scientifique** : **maximale** attendue (proposal, V3, board, puis décision).
- **Revue scientifique** : **board T2** et/ou **instance gouvernance T3** selon le cas.

---

## 3. Tableau récapitulatif « une ligne par scénario »

| # | Scénario | Tier typique | CI (A) | Humain async (H) | Réunion / instance (M) | Justification sur PR | Revue scientifique |
|---|----------|--------------|--------|------------------|-------------------------|----------------------|--------------------|
| 1 | Doc seule | T0 | Oui | CoreMaintainer | Rare | Non sauf cas particulier | Non |
| 2 | Bugfix sans sortie | T0 | Oui | CoreMaintainer | Non | Non | Non |
| 3 | Mineur + sortie | T1 | Oui | V1 + ModExp + CoreM | Optionnel (clinic) | **Oui — V1 légère** | **Oui — async ModExp** |
| 4 | Algo majeur / TDS / V3 | T2 | Oui | V3 + préparation PR | **Board T2** | **Oui — étendue + dossier** | **Oui — board (M)** |
| 5 | Gouvernance / politique (T3) | T3 (`policy_governance_T3`) | Oui | PR + barre T2 + tests ESA | **Gouvernance ESA** | **Oui — complète** | **Oui — formelle** |

---

## 3 bis. Style Mermaid (alignement global ↔ zooms)

Les fichiers `docs_assets/open_science_scenarios/*.mmd` partagent avec **`open_science_scenarios_global_state.mmd`** :

- Les **`classDef`** `merA`, `merH`, `merM`, **`merBlockA`**, **`merBlockH`**, **`merBlockM`**, et **`tierRegion`** (bord épais = point d’attente / CI / réunion ; cadre gris = région Tier 0–3).
- Les **étiquettes multi-lignes** des états (Purpose, Who, Wait/BLOCKING, Gate, Next) — pas de version « courte » dans les zooms.
- Les **assignations `class`** : les nœuds CI (`A_T*_CI`, `H_T*_CIrouge`) sont en **`merBlockA`** ; files d’attente humaines lourdes en **`merBlockH`** ; instances **M** en **`merBlockM`** ; sous-graphes **`S_T0`…`S_T3`** en **`tierRegion`**.

Toute modification du global impose une passe sur les cinq scénarios. Date de synchro indiquée dans l’en-tête `%%` de chaque `scenario_*.mmd`.

---

## 4. Points d’attente à montrer clairement sur le diagramme

Pour chaque colonne tier, le schéma doit faire apparaître **dans l’ordre chronologique** :

1. **Où ça attend le créneau humain** (file de relecture, rédaction V1/V3).
2. **Où ça attend la machine** (CI, re-runs).
3. **Où ça attend une date de réunion** (**M**), distinct des cases **H** async.

Les **couleurs pastels** dans Mermaid reprennent cette tripartition (A / H / M) pour lecture rapide en salle.

---

## 5. Alignement avec l’arbre A–E (rappel)

- **A** : doc / CI uniquement → souvent **T0**.
- **B** : refactor / bugfix **sans** changement sorties → **T0**.
- **C** : sorties / sens produit / incertitudes → vers **T2** si oui (dans le schéma actuel).
- **D / D2** : nouvel algo — **D2** distingue expérimental (piste **T1** possible) vs complet (**T2**).
- **E** : paramétrique / mineur impact borné → **T1** vs **T3** selon branche « non_T3 » du diagramme (à expliquer oralement si politique release).

---

## 6. Fichiers à tenir cohérents

- [open_science_scenarios/README_SCENARIOS_STATE.md](open_science_scenarios/README_SCENARIOS_STATE.md) — **global** state diagram + **five scenario zooms** (cases 1–5), aligned with this document (English).
- [oss_open_science_master.html](oss_open_science_master.html) — diagrammes Mermaid + texte copiable.
- [OSS_PROJECT_PLAN_FH.md](../OSS_PROJECT_PLAN_FH.md) — annexes A1–A7.
- [scientific_validation_levels.md](../../../../docs/open_science/scientific_validation_levels.md) — définitions V0–V3 (référence normative du contenu des preuves), relatif à la racine du dépôt BIOMASS.
