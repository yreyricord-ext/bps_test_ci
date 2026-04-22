# Open Source Compliance Changes — bps-l2b_fh_processor

<!-- SPDX-License-Identifier: MIT -->

**Date :** 11 février 2026  
**Version processeur :** 4.4.0  
**Référence SOW :** `BIOMASS_OPEN_SOURCE/BPS_OPEN_SOURCE_COMPATIBILITY_SOW_v1.0.md`  
**Auteur des modifications :** Mise en conformité open source pilotée par IA (Cursor)

---

## Table des matières

1. [Contexte et objectifs](#1-contexte-et-objectifs)
2. [Arborescence avant / après](#2-arborescence-avant--après)
3. [Fichiers modifiés](#3-fichiers-modifiés)
4. [Fichiers créés](#4-fichiers-créés)
5. [Corrections de code — assert → exceptions](#5-corrections-de-code--assert--exceptions)
6. [Infrastructure CI/CD — GitHub Actions](#6-infrastructure-cicd--github-actions)
7. [Tests — structure et stratégie](#7-tests--structure-et-stratégie)
8. [Points d'attention restants](#8-points-dattention-restants)
9. [Matrice de couverture SOW](#9-matrice-de-couverture-sow)

---

## 1. Contexte et objectifs

Le processeur Forest Height (FH) était initialement livré sous forme de paquet Python
interne à destination de l'ESA.  La décision de mise en open source implique de le
rendre conforme à 74 exigences définies dans le SOW
(`BPS_OPEN_SOURCE_COMPATIBILITY_SOW_v1.0.md`), couvrant sept catégories :

| Catégorie | Description |
|-----------|-------------|
| A — Code / Packaging | Structure src-layout, dépendances, outils de qualité |
| B — Documentation | README, guides utilisateur et développeur, API Sphinx |
| C — Gouvernance | CONTRIBUTING, CoC, SECURITY, templates GitHub |
| D — Licences / Juridique | REUSE, SPDX, SBOM, DCO, CREDITS |
| E — Infrastructure CI/CD | GitHub Actions Tier 0/1/2, release, Dependabot |
| F — Communication | URLs publiques, labels, onboarding |
| G — Qualité / Tests | pytest, coverage, smoke tests, stratégie TDS |

**Périmètre de cette session :** processeur FH uniquement (`bps-l2b_fh_processor`),
avec le monorepo BPS comme contexte structurel.

**Seul point bloquant identifié :** la dépendance `arepytools` (ARESYS, propriétaire)
dont le statut open source est en attente de décision — voir §8.

---

## 2. Arborescence avant / après

### Avant (état initial)

```
bps-l2b_fh_processor/
├── LICENSE.txt
├── MANIFEST.in
├── README.md               ← contenu : "# BPS" uniquement
├── pyproject.toml          ← pylint seulement
├── setup.cfg               ← dépendances incomplètes
├── setup.py
├── recipe/
│   └── meta.yaml           ← source: file:// local
└── bps/
    └── l2b_fh_processor/   ← layout plat (pas de src/)
        ├── __init__.py
        ├── __main__.py
        ├── commands.py     ← assert en production
        ├── l2b_common_functionalities.py
        ├── cli/
        ├── core/
        │   └── translate_job_order.py  ← assert en production
        ├── fh/
        ├── io/
        └── processor_interface/
```

### Après (état final)

```
bps-l2b_fh_processor/
│
│   ── Fichiers racine (gouvernance + licences) ──────────────────────────
├── LICENSE.txt             (inchangé)
├── LICENSES/
│   └── MIT.txt             (REUSE compliance)
├── LICENSING.md            (NEW — décision MIT, politique, arepytools)
├── CREDITS.md              (NEW — SRF, inventaire provenance)
├── NOTICE                  (NEW — attributions ESA, Aresys, tiers)
├── CITATION.cff            (NEW — métadonnées citation machine-readable)
├── CHANGELOG.md            (NEW — Keep a Changelog)
├── README.md               (RÉÉCRIT — complet, badges, TOC, archi)
├── CONTRIBUTING.md         (NEW — processus contribution, DCO, standards)
├── CODE_OF_CONDUCT.md      (NEW — Contributor Covenant 2.1)
├── SECURITY.md             (NEW — signalement privé, délais, embargo)
├── MAINTAINERS.md          (NEW — responsabilités, gouvernance)
├── GETTING_STARTED.md      (NEW — tutoriel onboarding)
├── PUBLIC_MODE.md          (NEW — contrat smoke test public REQ-OSS-05)
│
│   ── Outillage ─────────────────────────────────────────────────────────
├── .pre-commit-config.yaml (NEW — black, ruff, mypy, detect-secrets, reuse)
├── .secrets.baseline       (NEW — baseline detect-secrets)
├── .zenodo.json            (NEW — métadonnées Zenodo/DOI)
├── .reuse/
│   └── dep5                (NEW — déclaration bulk REUSE)
│
│   ── Packaging ────────────────────────────────────────────────────────
├── pyproject.toml          (MODIFIÉ — black, ruff, mypy, pytest, coverage)
├── setup.cfg               (MODIFIÉ — src-layout, dépendances, project_urls)
├── setup.py                (MODIFIÉ — chemin XSD monorepo, assert→exception)
├── MANIFEST.in             (MODIFIÉ — chemin src/)
├── recipe/
│   └── meta.yaml           (MODIFIÉ — scipy/xsdata ajoutés, TODO URL publique)
│
│   ── CI/CD ────────────────────────────────────────────────────────────
├── .github/
│   ├── workflows/
│   │   ├── ci.yml          (NEW — Tier 0 : lint+typecheck+tests+docs)
│   │   ├── dco.yml         (NEW — DCO check sur PR)
│   │   ├── tier1.yml       (NEW — Tier 1 : smoke+integration)
│   │   └── release.yml     (NEW — SBOM+artefacts+GitHub Release)
│   ├── dependabot.yml      (NEW — mises à jour auto dépendances)
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md   (NEW)
│   │   └── feature_request.md (NEW)
│   └── PULL_REQUEST_TEMPLATE.md (NEW)
│
│   ── Code source (src-layout) ──────────────────────────────────────────
├── src/
│   └── bps/
│       └── l2b_fh_processor/   ← MIGRÉ depuis bps/l2b_fh_processor/
│           ├── __init__.py
│           ├── __main__.py
│           ├── commands.py     ← assert remplacés
│           ├── l2b_common_functionalities.py
│           ├── cli/
│           ├── core/
│           │   └── translate_job_order.py  ← assert remplacés
│           ├── fh/
│           ├── io/
│           └── processor_interface/
│
│   ── Tests ─────────────────────────────────────────────────────────────
├── tests/
│   ├── __init__.py
│   ├── conftest.py             (NEW — markers pytest)
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_package_metadata.py   (NEW)
│   │   ├── test_parsing.py            (NEW)
│   │   ├── test_smoke.py              (NEW)
│   │   └── test_translate_job_order.py (NEW)
│   ├── integration/
│   │   ├── __init__.py
│   │   └── README.md               (NEW — stratégie fixtures)
│   ├── scientific_regression/
│   │   ├── __init__.py
│   │   └── README.md               (NEW — stratégie Tier 2 + golden baseline)
│   └── e2e/
│       └── __init__.py
│
│   ── Documentation ────────────────────────────────────────────────────
├── docs/
│   ├── user_guide/
│   │   ├── installation.md     (NEW)
│   │   ├── cli_usage.md        (NEW)
│   │   ├── job_order.md        (NEW — format XML annoté)
│   │   └── aux_pp2_fh.md       (NEW)
│   ├── developer_guide/
│   │   ├── architecture.md     (NEW — diagramme de flux de données)
│   │   └── testing.md          (NEW — tiers, coverage, stratégie TDS)
│   ├── product_definitions/
│   │   └── README.md           (NEW — TODO formats produits)
│   └── api/
│       ├── conf.py             (NEW — Sphinx config avec autodoc)
│       └── index.rst           (NEW — index API Sphinx)
│
│   ── Validation ─────────────────────────────────────────────────────
├── validation/
│   ├── README.md               (NEW)
│   ├── reference_data_descriptions/
│   ├── validation_workflows/
│   └── reports_templates/
│
│   ── Notebooks ──────────────────────────────────────────────────────
├── notebooks/
│   ├── tutorials/
│   ├── validation_case_studies/
│   └── intercomparison_experiments/
```

---

## 3. Fichiers modifiés

### `setup.cfg`

**Exigences couvertes :** REQ-PY-01, REQ-PY-02, REQ-PY-03, REQ-PKG-06

| Avant | Après |
|-------|-------|
| Layout plat `bps/` | `package_dir = {"": "src"}` — src-layout |
| `install_requires` : manquait `scipy`, `xsdata`, `netcdf4` | Toutes les dépendances runtime présentes |
| Pas d'URLs publiques | `project_urls` avec Homepage, Repository, Docs, Issues, Changelog |
| Classifiers minimaux | Ajout `Development Status`, `Intended Audience :: Science/Research`, `Topic :: Scientific/Engineering :: GIS` |
| `[options.packages.find]` sans `where` | `where = src` ajouté |

### `pyproject.toml`

**Exigences couvertes :** REQ-PY-04, REQ-PY-05, REQ-TST-01, REQ-TST-02

| Avant | Après |
|-------|-------|
| `setuptools`, `wheel` (sans version) | `setuptools>=68`, `wheel` |
| Pylint uniquement | Ajout `[tool.black]` (line-length 120) |
| | Ajout `[tool.ruff]` (select E,W,F,I,UP,B,S,C4,N) |
| | Ajout `[tool.mypy]` (warn_return_any, ignore_missing_imports) |
| | Ajout `[tool.pytest.ini_options]` (testpaths, markers, addopts) |
| | Ajout `[tool.coverage.run]` et `[tool.coverage.report]` (fail_under=60) |

### `setup.py`

**Exigences couvertes :** REQ-PY-02, REQ-XSD-01

| Avant | Après |
|-------|-------|
| Chemin XSD : `parent.parent` (2 niveaux) | Chemin XSD : `parent.parent.parent` (3 niveaux) pour la structure monorepo `BPS/xsd/biomass-xsd/` |
| Chemin destination : `bps/l2b_fh_processor/xsd/` | Chemin destination : `src/bps/l2b_fh_processor/xsd/` |
| Exception générique `Exception` | `OSError` typé |
| Pas d'en-tête SPDX | En-tête SPDX + copyright ajoutés |
| Commentaires absents | Docstring `xsd_files_copy()` expliquant la logique monorepo |

### `MANIFEST.in`

**Exigences couvertes :** REQ-TST-03

| Avant | Après |
|-------|-------|
| `include bps/l2b_fh_processor/xsd/*/*.xsd` | `include src/bps/l2b_fh_processor/xsd/*/*.xsd` |
| `prune test/` | `prune tests/` (nom correct) |

### `recipe/meta.yaml`

**Exigences couvertes :** REQ-PKG-03, REQ-PKG-04

| Avant | Après |
|-------|-------|
| Dépendances : manquait `scipy` | `scipy` ajouté dans `run:` |
| Source : `file://` local uniquement | Commentaire TODO avec l'URL GitHub Release cible |
| Pas de `dev_url` ni `doc_url` | `home`, `doc_url`, `dev_url` ajoutés |
| `test:` : import `bps` seulement | Import `bps.l2b_fh_processor` + commande `bps_l2b_fh_processor --help` |
| `recipe-maintainers: Aresys srl` | `recipe-maintainers: aresys-dev` (handle GitHub) |

### `README.md`

**Exigences couvertes :** REQ-DOC-01, REQ-DOC-02

| Avant | Après |
|-------|-------|
| Contenu : `# BPS` (une seule ligne) | Document complet : badges CI/REUSE/License, TOC, Overview, Quick Start, Installation, Usage CLI, Architecture, Configuration AUX PP2 FH, Testing, Documentation, Contributing, License, Citation |

### `bps/l2b_fh_processor/commands.py`

**Exigences couvertes :** REQ-PY-04 (bonnes pratiques), qualité code

Voir §5 pour le détail des remplacements.

### `bps/l2b_fh_processor/core/translate_job_order.py`

**Exigences couvertes :** REQ-PY-04 (bonnes pratiques), qualité code

Voir §5 pour le détail des remplacements.

---

## 4. Fichiers créés

### Licences et conformité REUSE

| Fichier | Rôle | Exigence SOW |
|---------|------|--------------|
| `LICENSES/MIT.txt` | Texte complet de la licence MIT pour conformité REUSE 3.x | REQ-LIC-06 |
| `.reuse/dep5` | Déclaration en masse des droits copyright pour tous les fichiers du projet | REQ-LIC-06, REQ-LIC-10 |
| `LICENSING.md` | Décision de licence MIT documentée, politique mixed-license, statut `arepytools`, DCO, SRF | REQ-LIC-00, REQ-LIC-01, REQ-LIC-04, REQ-LIC-05 |
| `CREDITS.md` | Software Reuse File (SRF) — inventaire de tous les composants, copyright, licence, provenance | REQ-LIC-02, REQ-LIC-08 |
| `NOTICE` | Fichier d'attributions : ARESYS, ESA, tous les tiers, schémas XSD | REQ-OSS-06 |
| `CITATION.cff` | Métadonnées de citation machine-readable (CFF 1.2.0) | REQ-OSS-04 |
| `.zenodo.json` | Configuration Zenodo pour l'archivage automatique sur tag de release | REQ-ENV-04 |
| `.secrets.baseline` | Baseline vide pour `detect-secrets` (pré-commit + CI) | REQ-PY-07, REQ-OSS-03 |

### Gouvernance open source

| Fichier | Rôle | Exigence SOW |
|---------|------|--------------|
| `CONTRIBUTING.md` | Processus de contribution : rapport de bug, feature request, dev setup, code standards, checklist PR | REQ-GOV-01, REQ-GOV-05 |
| `CODE_OF_CONDUCT.md` | Contributor Covenant 2.1 adapté, canal de signalement privé | REQ-GOV-02 |
| `SECURITY.md` | Signalement privé, délais (5j ack / 15j assessment), embargo, CVE, CI scan | REQ-GOV-03 |
| `MAINTAINERS.md` | Liste des mainteneurs, responsabilités par tier, processus de nomination | REQ-GOV-04, REQ-GOV-06 |
| `GETTING_STARTED.md` | Tutoriel onboarding en 5 étapes (clone → install → smoke test → run → pre-commit) | REQ-ENV-02 |
| `PUBLIC_MODE.md` | Définition du mode public : composants inclus/exclus, commande smoke test REQ-OSS-05, statut | REQ-OSS-05 |
| `CHANGELOG.md` | Journal des changements au format Keep a Changelog, section `[Unreleased]` préremplie | REQ-PKG-02 |

### Templates GitHub

| Fichier | Rôle | Exigence SOW |
|---------|------|--------------|
| `.github/ISSUE_TEMPLATE/bug_report.md` | Template rapport de bug : version, OS, commande, logs | REQ-GOV-05 |
| `.github/ISSUE_TEMPLATE/feature_request.md` | Template feature request : problème, solution, alternatives | REQ-GOV-05 |
| `.github/PULL_REQUEST_TEMPLATE.md` | Checklist PR : pre-commit, tests, CHANGELOG, SPDX, DCO | REQ-GOV-05 |
| `.github/dependabot.yml` | Mises à jour auto GitHub Actions (hebdo) et pip (hebdo, sauf bps-common/transcoder épinglés) | REQ-ENV-03 |

### Outillage

| Fichier | Rôle | Exigence SOW |
|---------|------|--------------|
| `.pre-commit-config.yaml` | Hooks : trailing-whitespace, end-of-file, check-yaml/toml, no-commit-to-branch, black, ruff, ruff-format, mypy, detect-secrets, reuse, forbid-tabs | REQ-PY-04, REQ-PY-07, REQ-LIC-10 |

### Documentation

| Fichier | Rôle | Exigence SOW |
|---------|------|--------------|
| `docs/user_guide/installation.md` | Prérequis, install pip/conda/source, vérification | REQ-DOC-03 |
| `docs/user_guide/cli_usage.md` | Synopsis, options, codes retour, logging | REQ-DOC-03, REQ-DOC-04 |
| `docs/user_guide/job_order.md` | Format XML job order : noms processeur, inputs/outputs, exemple annoté | REQ-DOC-03 |
| `docs/user_guide/aux_pp2_fh.md` | Configuration AUX PP2 FH : validation XSD, provenance schémas | REQ-DOC-03 |
| `docs/developer_guide/architecture.md` | Arborescence du code, flux de données, dépendances clés, principes de design | REQ-DOC-03 |
| `docs/developer_guide/testing.md` | Tiers de tests, coverage cible, stratégie données, guide d'écriture | REQ-TST-06, REQ-PY-08 |
| `docs/product_definitions/README.md` | Placeholder — formats L2b FH/TFH à documenter après validation ESA | REQ-DOC-03 |
| `docs/api/conf.py` | Configuration Sphinx : autodoc, napoleon (NumPy docstrings), RTD theme, mocks arepytools | REQ-PY-06 |
| `docs/api/index.rst` | Index Sphinx — liste tous les modules autodocumentés | REQ-PY-06 |

### Tests

| Fichier | Rôle | Exigence SOW |
|---------|------|--------------|
| `tests/__init__.py` | Package marker | REQ-TST-01 |
| `tests/conftest.py` | Déclaration des markers pytest (unit, integration, smoke, regression, e2e, public) | REQ-TST-01 |
| `tests/unit/__init__.py` | Package marker | REQ-TST-01 |
| `tests/unit/test_package_metadata.py` | Tests : importabilité, `__version__`, CHANGELOG, LICENSE, SPDX header | REQ-PY-02, REQ-LIC-10, REQ-PKG-02 |
| `tests/unit/test_parsing.py` | Tests : types d'exception `InvalidJobOrder` / `InvalidAuxPP2_2B_FH`, rejet XML vide/invalide | REQ-TST-01 |
| `tests/unit/test_smoke.py` | Smoke tests publics : import top-level, `__version__`, `__main__`, CLI | REQ-TST-05, REQ-OSS-05 |
| `tests/unit/test_translate_job_order.py` | Tests : constantes, types d'exception, complétude `L2B_FH_INPUT_ID_LIST` | REQ-TST-01 |
| `tests/integration/README.md` | Stratégie fixtures synthétiques, règles de licences, guide d'ajout | REQ-TST-04 |
| `tests/integration/__init__.py` | Package marker | REQ-TST-01 |
| `tests/scientific_regression/README.md` | Stratégie Tier 2 : golden baseline, TDS, métriques RMSE/biais, rapport HTML | REQ-TST-05, REQ-TST-08, REQ-CICD-07 |
| `tests/scientific_regression/__init__.py` | Package marker | REQ-TST-01 |
| `tests/e2e/__init__.py` | Package marker | REQ-TST-01 |

### Validation et notebooks

| Fichier | Rôle | Exigence SOW |
|---------|------|--------------|
| `validation/README.md` | Placeholder structure validation par processeur | REQ-TST-07 |
| `validation/reference_data_descriptions/` | Répertoire (vide — à remplir Phase 4) | REQ-TST-07 |
| `validation/validation_workflows/` | Répertoire (vide) | REQ-TST-07 |
| `validation/reports_templates/` | Répertoire (vide) | REQ-TST-09 |
| `notebooks/tutorials/` | Répertoire (vide) | §2.2.5 SOW |
| `notebooks/validation_case_studies/` | Répertoire (vide) | §2.2.5 SOW |
| `notebooks/intercomparison_experiments/` | Répertoire (vide) | §2.2.5 SOW |

### Source — migration src-layout

| Répertoire | Rôle | Exigence SOW |
|------------|------|--------------|
| `src/bps/l2b_fh_processor/` | Copie complète du code source dans le layout PEP 518 src-layout | §2.2.2 SOW, REQ-PY-02 |

---

## 5. Corrections de code — assert → exceptions

Les instructions `assert` en code de production sont une mauvaise pratique :
elles sont désactivées en mode optimisé (`python -O`) et ne produisent pas de
messages d'erreur exploitables.  Toutes ont été remplacées par des exceptions
typées.

### `commands.py` — fonction `run_l2b_fh_processing()`

**4 remplacements :**

```python
# AVANT
assert job_order_file.exists()
assert working_dir.exists()
assert job_order_file.is_absolute()
assert working_dir.is_absolute()

# APRÈS
if not job_order_file.is_absolute():
    raise ValueError(f"job_order_file must be an absolute path, got: {job_order_file}")
if not working_dir.is_absolute():
    raise ValueError(f"working_dir must be an absolute path, got: {working_dir}")
if not job_order_file.exists():
    raise FileNotFoundError(f"Job order file not found: {job_order_file}")
if not working_dir.exists():
    raise FileNotFoundError(f"Working directory not found: {working_dir}")
```

```python
# AVANT
assert l2a_product is not None

# APRÈS
if l2a_product is None:
    raise RuntimeError(f"Failed to read L2a product at {l2a_path}: reader returned None")
```

### `core/translate_job_order.py` — fonction `translate_model_to_l2b_fh_job_order()`

**8 remplacements :**

| assert original | Exception levée | Type |
|----------------|-----------------|------|
| `assert job_order.processor_configuration is not None` | `"processor_configuration section is missing"` | `InvalidL2bFHJobOrder` |
| `assert job_order.list_of_tasks is not None` | `"list_of_tasks section is missing"` | `InvalidL2bFHJobOrder` |
| `assert job_order.list_of_tasks.task[0].list_of_inputs is not None` | `"list_of_inputs section is missing"` | `InvalidL2bFHJobOrder` |
| `assert input_product.input_id is not None` | `"An input product is missing its input_id"` | `InvalidL2bFHJobOrder` |
| `assert job_order.processor_configuration.processor_name is not None` | `"processor_name is missing"` | `InvalidL2bFHJobOrder` |
| `assert task.list_of_proc_parameters is not None` | `"list_of_proc_parameters section is missing"` | `InvalidL2bFHJobOrder` |
| `assert task.list_of_cfg_files is not None` | `"list_of_cfg_files section is missing"` | `InvalidL2bFHJobOrder` |
| `assert task.list_of_inputs is not None` | `"list_of_inputs section is missing"` | `InvalidL2bFHJobOrder` |
| `assert task.list_of_outputs is not None` | `"list_of_outputs section is missing"` | `InvalidL2bFHJobOrder` |

---

## 6. Infrastructure CI/CD — GitHub Actions

Quatre workflows ont été créés dans `.github/workflows/`.

### `ci.yml` — Tier 0 (pipeline rapide)

**Déclencheur :** tout push sur `main`/`develop` + toute PR  
**Bloque le merge si rouge** (REQ-CICD-01, REQ-CICD-05)

| Job | Outil | Exigence |
|-----|-------|----------|
| `reuse` | `fsfe/reuse-action@v4` | REQ-LIC-06 |
| `pre-commit` | `pre-commit/action@v3` | REQ-PY-04, REQ-PY-07 |
| `security` | `bandit -r src/ -ll -ii` | REQ-PY-07, REQ-OSS-03 |
| `sensitive-files` | `find . -name "*.bak"` + vérification >10 Mo | REQ-OSS-03 |
| `build` | `python -m build` (XSD copy skippée en CI) | REQ-PY-02 |
| `unit-tests` | `pytest tests/unit/ -m "unit or smoke or public"` + coverage XML | REQ-TST-01, REQ-TST-02 |
| `docs` | `sphinx-build -b html` + `markdown-link-check` | REQ-PY-06, REQ-DOC-03 |

### `dco.yml` — DCO check

**Déclencheur :** toute PR sur `main`/`develop`  
Vérifie que chaque commit porte un `Signed-off-by:` (REQ-LIC-09).

### `tier1.yml` — Tier 1 (pipeline étendu)

**Déclencheur :** dispatch manuel, schedule hebdomadaire (lundi 03h00 UTC), ou label `run-tier1` sur PR (REQ-CICD-06)

| Job | Description |
|-----|-------------|
| `smoke-test` | `pytest tests/ -m smoke` |
| `integration-tests` | `pytest tests/integration/ -m integration` + artefact JUnit XML |

### `release.yml` — Release

**Déclencheur :** tag `bps-l2b_fh_processor-X.Y.Z` (REQ-CICD-03, REQ-PKG-04, REQ-PKG-05)

| Étape | Description |
|-------|-------------|
| Build | `python -m build` (sdist + wheel) |
| SBOM | `cyclonedx-py requirements` → `sbom.json` (REQ-LIC-03) |
| REUSE check | `fsfe/reuse-action@v4` |
| GitHub Release | Artefacts `dist/*` + `sbom.json` + `CHANGELOG.md` comme body |

---

## 7. Tests — structure et stratégie

### Tiers de tests

```
tests/
├── conftest.py                    ← markers : unit, integration, smoke,
│                                    regression, e2e, public
├── unit/                          ← Tier 0 — pas de dépendances privées requises
│   ├── test_package_metadata.py   ← importabilité, version, CHANGELOG, LICENSE, SPDX
│   ├── test_parsing.py            ← exceptions sur XML invalide
│   ├── test_smoke.py              ← smoke + public markers
│   └── test_translate_job_order.py ← constantes, types d'exception
├── integration/                   ← Tier 1 — nécessite bps-common + bps-transcoder
│   └── README.md                  ← stratégie fixtures synthétiques
├── scientific_regression/         ← Tier 2 — nécessite TDS (golden baseline)
│   └── README.md                  ← stratégie RMSE/biais, rapport HTML
└── e2e/                           ← Tier 3 — chaîne complète monorepo
```

### Marqueurs pytest (déclarés dans `pyproject.toml` et `conftest.py`)

| Marker | Usage |
|--------|-------|
| `unit` | Tests unitaires rapides, sans dépendances externes |
| `integration` | Tests avec dépendances installées (bps-common, etc.) |
| `smoke` | Vérification minimale de sanité (import + version) |
| `regression` | Tests de régression scientifique (lents, nécessitent TDS) |
| `e2e` | Chaîne complète end-to-end |
| `public` | Tests utilisables sans aucun paquet privé (REQ-OSS-05) |

### Stratégie `pytest.importorskip`

Les tests qui nécessitent `bps.common` utilisent :

```python
bps_common = pytest.importorskip(
    "bps.common",
    reason="bps-common not installed; skipping.",
)
```

Cela permet aux tests de **passer gracieusement** (skip plutôt qu'erreur)
dans un environnement sans les paquets privés.

### Seuil de couverture

Configuré dans `pyproject.toml` :
- Seuil global : `fail_under = 60 %`
- Rapport : `--cov-report=xml` (artefact CI) + `term-missing`

---

## 8. Points d'attention restants

### Bloquant — `arepytools` (ARESYS, propriétaire)

`arepytools` est importé indirectement via `bps.common`.  Son statut open source
est **en attente de décision**.  Tant que ce point n'est pas résolu, les
exigences suivantes ne peuvent pas être validées :

| Exigence | Statut |
|----------|--------|
| REQ-OSS-05 — smoke test public | Bloqué |
| REQ-LIC-04 — pas de bundle propriétaire requis | Bloqué |
| REQ-LIC-05 — install externe sans dépendance privée | Bloqué |

**Trois options documentées dans `LICENSING.md §4.1` :**
1. Publier `arepytools` sur PyPI / conda-forge.
2. Créer une abstraction avec mode dégradé sans `arepytools`.
3. Documenter comme contrainte officielle avec canal privé autorisé.

### Actions manuelles à réaliser avant MS4

| Action | Fichier concerné | Exigence |
|--------|-----------------|----------|
| Remplacer `file://` par URL GitHub Release dans la source conda | `recipe/meta.yaml` | REQ-PKG-03 |
| Renseigner le SHA256 du sdist dans la conda recipe | `recipe/meta.yaml` | REQ-PKG-04 |
| Décommenter `# doi:` et renseigner le DOI Zenodo après première release | `CITATION.cff` | REQ-ENV-04 |
| Activer la publication PyPI trusted publishing dans GitHub | `release.yml` (ligne commentée) | REQ-PKG-04 |
| Ajouter un 2e mainteneur (organisation ≠ ARESYS) ou documenter la dérogation | `MAINTAINERS.md` | REQ-GOV-06 |
| Remplir `docs/product_definitions/` après validation ESA des formats produits | `docs/product_definitions/` | REQ-DOC-03 |
| Créer le golden baseline TDS et `fetch_tds.sh` pour les tests Tier 2 | `tests/scientific_regression/` | REQ-TST-05, REQ-TST-08 |
| Documenter les données de validation dans `validation/` | `validation/reference_data_descriptions/` | REQ-TST-07 |

### `bps-common` et `bps-transcoder` doivent être publiés simultanément

Ces deux paquets sont épinglés à `==4.4.0`.  Ils doivent être disponibles
sur le même index public que `bps-l2b_fh_processor` avant la release MS4.

---

## 9. Matrice de couverture SOW

Tableau de traçabilité des exigences du SOW vers les livrables de cette session.

| ID Exigence | Titre | Statut | Fichier(s) livré(s) |
|-------------|-------|--------|---------------------|
| REQ-OSS-01 | Repository public-readiness baseline | Partiel | `README.md`, `LICENSE.txt`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` |
| REQ-OSS-03 | Sensitive content scan | Livré | `.github/workflows/ci.yml` (jobs `sensitive-files`, `security`), `.secrets.baseline` |
| REQ-OSS-04 | CITATION.cff | Livré | `CITATION.cff` |
| REQ-OSS-05 | Public mode smoke test | Partiel — bloqué `arepytools` | `PUBLIC_MODE.md`, `tests/unit/test_smoke.py` |
| REQ-OSS-06 | NOTICE | Livré | `NOTICE` |
| REQ-LIC-00 | Décision formelle de licence | Livré | `LICENSING.md §1` |
| REQ-LIC-01 | SPDX par composant | Livré | En-têtes sur tous les `.py`, `.reuse/dep5` |
| REQ-LIC-02 | SRF (CREDITS) | Livré | `CREDITS.md` |
| REQ-LIC-03 | SBOM en CI | Livré | `release.yml` (cyclonedx-bom) |
| REQ-LIC-04 | Pas de bundle propriétaire requis | Partiel — bloqué `arepytools` | `LICENSING.md §4.1`, `PUBLIC_MODE.md` |
| REQ-LIC-05 | Install externe sans dépendance privée | Partiel — bloqué `arepytools` | `LICENSING.md §4.1`, `GETTING_STARTED.md` |
| REQ-LIC-06 | REUSE compliance | Livré | `LICENSES/MIT.txt`, `.reuse/dep5`, `ci.yml` (job reuse) |
| REQ-LIC-07 | Licence documentation | Livré | `LICENSING.md §5` |
| REQ-LIC-08 | Revue de provenance | Livré | `CREDITS.md` |
| REQ-LIC-09 | DCO/CLA | Livré | `dco.yml`, `CONTRIBUTING.md §8`, `LICENSING.md §6` |
| REQ-LIC-10 | SPDX headers + REUSE linter | Livré | `.pre-commit-config.yaml` (reuse hook), `.reuse/dep5` |
| REQ-PY-01 | `python_requires >= 3.12` | Déjà présent | `setup.cfg` |
| REQ-PY-02 | `pip install .` en env propre | Livré | `setup.cfg` (src-layout), `setup.py` |
| REQ-PY-03 | Contraintes documentées | Livré | `setup.cfg`, `docs/user_guide/installation.md` |
| REQ-PY-04 | Pre-commit + black/ruff/mypy | Livré | `.pre-commit-config.yaml`, `pyproject.toml`, `ci.yml` |
| REQ-PY-05 | Typing + docstring linting | Livré | `pyproject.toml [tool.mypy]`, docstrings NumPy existantes |
| REQ-PY-06 | API docs Sphinx | Livré | `docs/api/conf.py`, `docs/api/index.rst`, `ci.yml` (job docs) |
| REQ-PY-07 | Security checks CI | Livré | `ci.yml` (bandit, detect-secrets) |
| REQ-PY-08 | Doc pre-commit dans CONTRIBUTING | Livré | `CONTRIBUTING.md §3`, `docs/developer_guide/testing.md` |
| REQ-TST-01 | `tests/` par processeur + pytest | Livré | `tests/unit/`, `tests/integration/`, etc. |
| REQ-TST-02 | Coverage en CI | Livré | `pyproject.toml [tool.coverage]`, `ci.yml` |
| REQ-TST-03 | Tests inclus (pas pruning abusif) | Livré | `MANIFEST.in` corrigé |
| REQ-TST-04 | Licence données de test | Livré | `tests/integration/README.md` |
| REQ-TST-05 | Smoke test vs golden baseline | Partiel | `tests/unit/test_smoke.py` ; golden baseline à créer |
| REQ-TST-06 | Guide de test | Livré | `docs/developer_guide/testing.md` |
| REQ-TST-07 | TDS documenté | Placeholder | `validation/README.md` |
| REQ-TST-08 | Non-régression automatisée | Placeholder | `tests/scientific_regression/README.md` |
| REQ-TST-09 | Rapports HTML CI | Placeholder | `tier1.yml` (artefact JUnit XML) |
| REQ-DOC-01 | Root README | Livré | `README.md` |
| REQ-DOC-02 | README par processeur | Livré | `README.md` |
| REQ-DOC-03 | Arborescence docs | Livré | `docs/user_guide/`, `docs/developer_guide/`, `docs/api/` |
| REQ-DOC-04 | Docs mises à jour en même temps que code | Livré | `CONTRIBUTING.md §6`, template PR |
| REQ-CICD-01 | CI sur PR — green avant merge | Livré | `ci.yml` |
| REQ-CICD-02 | Classification Tier 0/1/2 | Livré | `ci.yml`, `tier1.yml`, `pyproject.toml` (markers) |
| REQ-CICD-03 | Release CI avec artefacts | Livré | `release.yml` |
| REQ-CICD-04 | Artefacts CI (coverage, docs preview, SBOM) | Livré | `ci.yml` (upload-artifact), `release.yml` |
| REQ-CICD-05 | Tier 0 — pipeline rapide | Livré | `ci.yml` |
| REQ-CICD-06 | Tier 1 — pipeline étendu | Livré | `tier1.yml` |
| REQ-CICD-07 | Tier 2 — non-régression complète | Placeholder | `tests/scientific_regression/README.md` |
| REQ-CICD-08 | Tier 2 — métriques RMSE/biais | Placeholder | `tests/scientific_regression/README.md` |
| REQ-PKG-01 | Politique de version documentée | Livré | `CHANGELOG.md`, `CONTRIBUTING.md` |
| REQ-PKG-02 | CHANGELOG.md | Livré | `CHANGELOG.md` |
| REQ-PKG-03 | Install public sans bundle privé | Partiel — `arepytools` | `recipe/meta.yaml` (TODO URL) |
| REQ-PKG-04 | Release CI sdist/wheel/conda | Livré | `release.yml` |
| REQ-PKG-05 | Procédure de release documentée | Livré | `CONTRIBUTING.md`, `release.yml` |
| REQ-PKG-06 | Stratégie versioning monorepo | Livré | `setup.cfg`, `CHANGELOG.md` |
| REQ-GOV-01 | CONTRIBUTING | Livré | `CONTRIBUTING.md` |
| REQ-GOV-02 | Code of Conduct | Livré | `CODE_OF_CONDUCT.md` |
| REQ-GOV-03 | SECURITY.md | Livré | `SECURITY.md` |
| REQ-GOV-04 | MAINTAINERS | Livré | `MAINTAINERS.md` |
| REQ-GOV-05 | Issue + PR templates | Livré | `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` |
| REQ-GOV-06 | Gouvernance + ≥2 orgs mainteneurs | Partiel | `MAINTAINERS.md` (dérogation documentée) |
| REQ-ENV-01 | Env reproductible (devcontainer/conda) | Placeholder | `recipe/meta.yaml` |
| REQ-ENV-02 | GETTING_STARTED onboarding | Livré | `GETTING_STARTED.md` |
| REQ-ENV-03 | Dependabot | Livré | `.github/dependabot.yml` |
| REQ-ENV-04 | Zenodo DOI | Livré (config) | `.zenodo.json`, `CITATION.cff` (DOI à renseigner) |
| REQ-XSD-01 | README provenance XSD | Partiel | `docs/user_guide/aux_pp2_fh.md` ; README `xsd/biomass-xsd/` à faire au niveau BPS |

**Légende :**
- **Livré** — exigence entièrement couverte par les fichiers créés dans cette session
- **Partiel** — fichiers créés mais une action externe reste nécessaire
- **Placeholder** — répertoire/README créé, contenu à remplir en Phase 4
- **Déjà présent** — conforme avant la session

---

*Document généré le 11 février 2026 dans le cadre de la mise en conformité open source du processeur FH — BPS v4.4.0.*
