# Suite avancée de diagrammes d’état — Open Science (BIOMASS BPS)

Ensemble **Mermaid** (`.mmd`) + documentation pour explorer le processus *idea → merge / décision* sous plusieurs angles : **UML**, **produit**, **expérimental**, et **15 vues workflow** (5 branches × 3 niveaux de lecture).

**Prévisualisation** : coller chaque `.mmd` dans [mermaid.live](https://mermaid.live) ou **Insert → Mermaid** dans [diagrams.net](https://app.diagrams.net/).

**Référence métier** : [`../oss_open_science_master.html`](../oss_open_science_master.html), [`../OPEN_SCIENCE_SCENARIOS_SCHEMA.md`](../OPEN_SCIENCE_SCENARIOS_SCHEMA.md).

---

## Méthodologie (résumé)

### 1. Analyse du contenu

Voir [`01_ANALYSE_INVENTAIRE.md`](01_ANALYSE_INVENTAIRE.md) : états, transitions, événements, gardes, actions, cas d’erreur, use cases.

### 2. Conventions graphiques

| Convention | Usage |
|------------|--------|
| `[A]` / `[H]` / `[M]` | Automatique (CI) / humain async / réunion calendrier |
| Garde sur flèche | Texte court après `:` sur la transition Mermaid |
| `CI_red` / `rouge` | Échec pipeline ; action = commits correctifs sur PR |
| États terminaux | `[*]` ou nœuds *End* explicites (merge, reject, defer, experimental) |

### 3. Trois diagrammes globaux

| Fichier | Rôle |
|---------|------|
| [`global_01_uml_classic.mmd`](global_01_uml_classic.mmd) | `stateDiagram-v2` dense, proche UML (régions Tier, choix A–E nommés). |
| [`global_02_product_readable.mmd`](global_02_product_readable.mmd) | Moins de nœuds externes, **4 macro-phases** + sous-graphes tier. |
| [`global_03_innovative_lanes.mmd`](global_03_innovative_lanes.mmd) | `flowchart` **pistes A / H / M** + chemin métier (lecture transversale). |

### 4. Cinq workflows (justification du découpage)

| ID | Workflow | Justification |
|----|-----------|---------------|
| **W1** | Admission & classification | Tout contributeur passe par entrée + stabilisation + arbre A–E ; découple la logique « quel tier » de l’exécution. |
| **W2** | Exécution Tier 0 | Chemin minimal CI + 1 relecteur ; boucle d’erreur CI. |
| **W3** | Exécution Tier 1 | Ajout V1 + deux approvals async ; boucle CI. |
| **W4** | Exécution Tier 2 | Proposal → plan → PR → V3 → board ; **sorties multiples** board + optional M + CI red. |
| **W5** | Tier 3 & voies exceptionnelles | Gouvernance ESA + **renvoi** PR→proposal + rappel **merge expérimental** (policy A5). |

### 5. Quinze diagrammes workflow (3 × 5)

Pour chaque `wN` :

| Suffixe | Approche |
|---------|----------|
| `*_detail_state.mmd` | `stateDiagram-v2` fin (garde, erreurs, forks). |
| `*_abstract.mmd` | 5–8 états, lecture exécutif. |
| `*_timeline.mmd` | `flowchart TB` type frise temporelle. |

---

## Liste des fichiers

**Globaux** : `global_01_uml_classic.mmd`, `global_02_product_readable.mmd`, `global_03_innovative_lanes.mmd`

**W1** : `w1_admission_classify_detail_state.mmd`, `w1_admission_classify_abstract.mmd`, `w1_admission_classify_timeline.mmd`

**W2** : `w2_tier0_detail_state.mmd`, `w2_tier0_abstract.mmd`, `w2_tier0_timeline.mmd`

**W3** : `w3_tier1_detail_state.mmd`, `w3_tier1_abstract.mmd`, `w3_tier1_timeline.mmd`

**W4** : `w4_tier2_detail_state.mmd`, `w4_tier2_abstract.mmd`, `w4_tier2_timeline.mmd`

**W5** : `w5_tier3_exception_detail_state.mmd`, `w5_tier3_exception_abstract.mmd`, `w5_tier3_exception_timeline.mmd`

**Total** : 3 globaux + 15 workflows = **18 diagrammes Mermaid**.
