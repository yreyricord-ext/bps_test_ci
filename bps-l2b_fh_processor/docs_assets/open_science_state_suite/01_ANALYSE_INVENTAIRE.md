# Inventaire analytique — machine d’états Open Science (BPS)

Document de fond pour la suite de diagrammes. Aligné sur le fragment [`oss_open_science_master.html`](../oss_open_science_master.html) et le plan OSS (A1–A7).

---

## 1. États (sommaire fonctionnel)

### 1.1 Spine — admission

| ID | État | Type | Description courte |
|----|------|------|-------------------|
| S0 | Contribution | H | Idée / besoin de changement |
| S1 | Choix entrée | H | Issue d’abord vs PR directe |
| S2 | Issue ouverte | H | Avant triage |
| S3 | Triage issue | H | CoreM ± ModExp |
| S4 | PR directe / classement | H | Étiquette tier ; bifurcation renvoi |
| S5 | Renvoi proposal / gouvernance | H | Algo majeur ou politique |
| S6 | Prêt à classifier | H | Intention stable |
| S7 | Arbre A–E | H | Questions de classification |
| Q_A…Q_E, Q_D2 | Questions | H | Gardes booléennes métier |

### 1.2 Région Tier 0

| ID | État | Type |
|----|------|------|
| T0_E | Entrée tier | H |
| T0_Io | Issue optionnelle | H |
| T0_PR | PR ouverte | H |
| T0_CI | CI V0 | A |
| T0_CIbad | CI rouge / correctifs | A→H loop |
| T0_Rev | Revue CoreM | H |
| T0_Mrg | Merge | H |

### 1.3 Région Tier 1

| ID | État | Type |
|----|------|------|
| T1_* | Analogue T0 + V1 + ModExp + CoreM | H/A |

### 1.4 Région Tier 2

| ID | État | Type |
|----|------|------|
| T2_Prop | Proposal | H |
| T2_Opt | Office/Workshop | M (opt) |
| T2_Plan | Triage + plan | H |
| T2_Clin | Clinic | M (opt) |
| T2_OK | Plan convenu | H |
| T2_Link | PR liée | H |
| T2_CI | CI | A |
| T2_CIbad | CI rouge | A |
| T2_V3 | Dossier V3 | H |
| T2_Brd | Board | M |
| T2_Dec | Décision publiée | H |

### 1.5 Région Tier 3

| ID | État | Type |
|----|------|------|
| T3_Prep | Proposition doc/issue | H |
| T3_Gov | Réunion gouvernance | M |
| T3_ESA | Décision tracée | H |
| T3_Impl | Mise en œuvre | H |

### 1.6 États terminaux (sorties)

- **Merge** (T0/T1)
- **Décision T2** : merge standard, **experimental**, **defer**, **reject**
- **Fin T3** : mise en œuvre selon décision
- **Boucle** : renvoi vers nouvelle issue ; **CI red** vers PR

---

## 2. Événements (déclencheurs)

| Événement | Où |
|-----------|-----|
| `open_issue` | Entrée issue |
| `open_pr` | PR directe / après plan |
| `triage_done` | Fin triage |
| `label_tier` | Classement PR |
| `reroute_policy` | Renvoi proposal/gouvernance |
| `classify_A…E` | Réponses arbre |
| `ci_run_complete` | Résultat vert/rouge |
| `push_fix` | Correctif après CI rouge |
| `approve_coreM` / `approve_modexp` | Approbations GitHub |
| `board_slot` | Instance M board |
| `gov_slot` | Instance gouvernance |
| `decision_published` | Écriture décision |

---

## 3. Gardes (conditions sur transitions)

Exemples alignés sur le Mermaid existant :

| Garde | Transition |
|-------|------------|
| `doc_or_ci_only` | Q_A → Tier 0 |
| `no_output_impact` | Q_B → Tier 0 |
| `output_impact` | Q_C → Tier 2 |
| `new_algo` | Q_D → Q_D2 ou Q_E |
| `experimental_ok` | Q_D2 → Tier 1 |
| `full_T2` | Q_D2 → Tier 2 |
| `param_T1` | Q_E → Tier 1 |
| `policy_T3` | Q_E → Tier 3 |
| `ci_green` | CI → revue / V1 / V3 |
| `ci_red` | CI → état correctif |
| `algo_or_policy_on_PR` | Classement PR → Renvoi |

---

## 4. Actions (effets — texte processus)

- **entry/**exit UML complets : hors scope Mermaid strict ; décrites dans les libellés d’état (`Merge bloqué si CI rouge`, etc.).
- Actions implicites : publication décision board, ouverture `Validation request (V3)` en parcours expérimental (policy A5 — rappel dans W5).

---

## 5. Cas d’erreur & extrêmes

| Cas | Comportement modélisé |
|-----|----------------------|
| CI rouge | Retour sur PR / commits ; pas de merge |
| Board **reject** | Fin négative ; éventuel nouveau cycle hors diagramme |
| Board **defer** | Attente ressources / re-calendar |
| Board **experimental** | Merge sous conditions (defaults inchangés, issue V3 suivie) |
| PR « trop grosse » sans issue T2 | Renvoi maintainer vers proposal (aligné renvoi) |
| Désaccord classification | Humain : re-triage / reclassement (état `Prêt à classifier` ou triage) — modélisé comme retour H implicite |

---

## 6. Use cases (couverture)

| UC | Chemin principal |
|----|------------------|
| UC1 Doc seule | Spine → A → T0 → merge |
| UC2 Bug sans sortie | Spine → B → T0 |
| UC3 Mineur + sorties | Spine → E → T1 |
| UC4 Algo expérimental | Spine → D → D2 → T1 |
| UC5 Algo majeur | Spine → C/D → T2 → board |
| UC6 Politique / release | Spine → E → T3 ou enchaînement T2→T3 selon org |
| UC7 CI échec répété | Boucles A sur toutes tiers avec CI |
| UC8 Renvoi gouvernance | ClassPR → Renvoi → Issue |

**Objectif** : les diagrammes `w2`–`w5` + `w1` couvrent ces UC ; les globaux donnent la vue intégrée.
