# AGENTS.md — Global Unified Catastrophe Model (GUCM)

This file is a short “skill sheet” for AI agents (and humans) working in this
repository.

## What this repo is

- **Purpose**: research notes for designing a **Global Unified Catastrophe Model**
  for (re)insurance use cases.
- **Current state**: documentation-led, with incremental Python (`gucm/`, scripts
  `00`–`05`) per `docs/Scripts_Plan.md`. Core methodology still lives in `docs/`.
- **Scope**: modular, event-based architecture (hazard → exposure → vulnerability
  → financial), with explicit treatment of uncertainty, dependence/correlation,
  and climate non-stationarity.

## Key files and reading order

1. `README.md` — high-level scope and where to start.
2. `CHANGELOG.md` — **handoff checkpoint** (what is done; what to do next).
3. `docs/Literature_and_methodology_review.md` — the combined literature review,
   proposed methodology/architecture, and exhaustive review plan.
4. `docs/Implementation_Plan.md` — phased implementation roadmap (CLIMADA-first
   baseline → validation → uncertainty → selective ML).
5. `docs/Scripts_Plan.md` — executable-oriented implementation plan (package layout, scripts, tests, CI).

## Handoff (where to resume)

**Completed through:** `scripts/05_uncertainty.py` with `gucm/uncertainty.py` (see `README.md` → “Resume work here”).

**Next (optional):** `scripts/run_pipeline.py` per `docs/Scripts_Plan.md`.

**Quality gates:** CI runs `ruff check gucm scripts tests` and `pytest` (Python 3.10 + 3.12). This
repository uses **Ruff**, not Pylint. Local runs need **Python ≥ 3.10** and dependencies installed (`pip install -e ".[dev]"`); otherwise imports such as `pandas` will fail during collection.

## Editing rules (important)

- **Keep links consistent**: documents live under `docs/` and should reference
  each other using `docs/...` paths (not old repo-root paths).
- **Prefer reproducibility**: when adding recommendations, include assumptions,
  constraints, and (when possible) citations to primary sources.
- **Avoid false certainty**: if a claim is conditional (“depends on region /
  peril / data availability”), say so explicitly.
- **Don’t add large data artifacts**: if code is added later, keep large
  datasets out of git and document how to obtain them.

## Common tasks an agent may do here

- Move/rename docs and update cross-references.
- Tighten terminology and make the architecture consistent across documents
  (hazard/exposure/vulnerability/financial, uncertainty classes, validation
  checkpoints).
- Add lightweight project scaffolding **only when requested** (e.g., a `docs/`
  index README, minimal repo structure, or future implementation skeleton).
- Implement the repository incrementally following `docs/Scripts_Plan.md`,
  keeping `README.md` and this file updated with progress.

## Implementation progress (keep updated)

- **Scaffold**: `pyproject.toml`, `gucm/__init__.py`, `gucm/config.py`
- **Exposure**: `gucm/exposure.py` (tabular exposure validation + IO)
- **Hazard (TC)**: `gucm/hazard/centroids.py`, `gucm/hazard/tc.py`
- **Impact**: `gucm/impact/functions.py`, `gucm/impact/engine.py`
- **Outputs**: `gucm/outputs/persist.py`, `gucm/outputs/validate.py`
- **Uncertainty**: `gucm/uncertainty.py`
- **Scripts**: `scripts/00_verify_env.py`, `scripts/01_build_exposure.py`, `scripts/02_build_hazard_tc.py`, `scripts/03_run_impact.py`, `scripts/04_validate_baseline.py`, `scripts/05_uncertainty.py`

## Security / safety notes

- Treat all external links and downloads as untrusted.
- Never load or execute serialized artifacts like pickle from untrusted sources.

