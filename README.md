# Global Unified Catastrophe Model (GUCM)

A research repository for designing a **Global Unified Catastrophe Model** for
(re)insurance use cases, with an emphasis on a **modular, efficient hybrid
modeling architecture** (physics + statistical/parametric + selectively
constrained ML), explicit uncertainty treatment, dependence/correlation, and
climate non-stationarity.

## What’s in this repo

- `docs/Literature_and_methodology_review.md`
  - Combined literature review + proposed methodology/architecture + exhaustive review plan (hazard → exposure → vulnerability → financial; dependence/correlation; uncertainty quantification; climate integration).
- `docs/Implementation_Plan.md`
  - A phased implementation plan for building a CLIMADA-first baseline and iterating toward a hybrid modular architecture.

## Intended scope (conceptual)

This work targets a unified, event-based catastrophe modeling platform that:

- **Separates concerns**: hazard, exposure, vulnerability, and financial terms as distinct (auditable) modules.
- **Supports multi-peril**: meteorological, geophysical, and climate-driven/emerging perils under a consistent interface.
- **Treats uncertainty as first-class**: aleatory vs epistemic, plus surrogate-model uncertainty and scenario uncertainty.
- **Addresses non-stationarity**: conditioning/perturbation to represent changing extremes under climate change.

## How to use these documents

- **Start here**: `docs/Literature_and_methodology_review.md`
  - Use the first half to align on the proposed architecture and the justification for a hybrid approach.
  - Use the second half as a checklist for deep dives, coverage validation, and an annotated reading sequence.
- **Then**: `docs/Implementation_Plan.md`
  - A phased roadmap plus a step-by-step CLIMADA-oriented execution guide (TC baseline → validation → uncertainty → selective ML).

## Repository status

This repository is **still primarily documentation**, but an incremental Python
scaffold + runnable scripts are being added under `docs/Scripts_Plan.md`.

### Developer setup

Requires **Python 3.10+** for project metadata/tooling consistency.

```bash
pip install -e ".[dev]"
pip install -e ".[climada]"  # optional; needed for IBTrACS / `TropCyclone` scripts
```

Checks (same as CI): `ruff check gucm scripts tests` and `pytest` (Python **3.10+**). Some unit tests skip
when the optional **`climada`** extra is not installed; install **`.[climada]`** locally to run them.
Optional integration workflow: `.github/workflows/integration.yml` (manual; sets `CLIMADA_DATA=1`).

## Outputs (target)

The intended v0 baseline outputs include:

- **Event loss table**: loss per event for a chosen exposure portfolio.
- **EP curves**: OEP/AEP curves derived from the event loss set and event rates.
- **Run metadata**: inputs, versions, assumptions, and reproducibility details.

## Project files

- `AGENTS.md`: quick guide for AI-assisted work in this repo.
- `CHANGELOG.md`: notable changes and the **implementation handoff** checkpoint.
- `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`: project policies and contribution guidance.

## Resume work here (handoff)

Baseline scripts **`00`–`05`**, **`scripts/run_pipeline.py`** (orchestrates 01→04 via **`gucm/pipeline_baseline.py`**), and **Phase 8** **`scripts/05_uncertainty.py`** / **`gucm/uncertainty.py`** are in place. Shared validation I/O lives in **`gucm/outputs/run_dir.py`**. See `CHANGELOG.md` (Unreleased) and `docs/Scripts_Plan.md` for the next optional milestones (multi-peril hazard stubs, richer integration smoke with CLIMADA fixtures).

CI runs **Ruff** and **pytest** on push/PR (see `.github/workflows/ci.yml`).
This repo does **not** configure Pylint; use Ruff for lint.

## Implementation progress

This section is kept current so you can resume work quickly.

- **Scaffolding added**
  - `pyproject.toml` (minimal Python package scaffold)
  - `gucm/` package with `__version__` and `gucm/config.py`
  - `.gitignore` updated; `data/{raw,processed,cache,outputs}/.gitkeep` added
- **Scripts**
  - `scripts/00_verify_env.py`: environment verification (writes `data/outputs/env_check.json`)
  - `scripts/01_build_exposure.py`: load + validate exposure and write `data/processed/exposure_validated.parquet`
  - `scripts/02_build_hazard_tc.py`: IBTrACS tracks → `TropCyclone` hazard HDF5 (requires `.[climada]`)
  - `scripts/03_run_impact.py`: exposure + hazard → ELT + OEP/AEP parquet + run metadata under `data/outputs/<run_id>/` (requires `.[climada]`)
  - `scripts/04_validate_baseline.py`: load a run directory and run directional validation checks (uses Parquet + metadata only)
  - `scripts/05_uncertainty.py`: TC uncertainty/sensitivity via CLIMADA UNSEQUA (`CalcImpact`; requires `.[climada]`)
  - `scripts/run_pipeline.py`: one-process TC baseline (exposure → hazard → impact → validation; requires `.[climada]`)
- **Libraries**
  - `gucm/hazard/` — centroids, TC tracks/hazard, **`HazardBuilder`** protocol + **`registry`** + **`TCHazardBuilder`**
  - `gucm/impact/` — TC impact functions + `compute_impact` engine
  - `gucm/outputs/persist.py` — versioned run directory + Parquet/JSON outputs
  - `gucm/outputs/run_dir.py` — load persisted runs + **`validate_baseline_run_directory`**
  - `gucm/pipeline_baseline.py` — programmatic TC baseline chain used by `run_pipeline.py`
  - `gucm/uncertainty.py` — portfolio × `v_half` UNSEQUA helpers + artifact writers
- **Tests**
  - `tests/unit/` — config, exposure, hazard (registry, TC mocks, centroids), impact engine (mocked when climada absent), persist, validate, uncertainty, run_dir
  - `tests/integration/` — smoke + optional **`@pytest.mark.integration`** e2e placeholder (`CLIMADA_DATA`)

## Citation

If you reference this work, cite the repository as:

> Global Unified Catastrophe Model (GUCM) — literature review and methodology notes, May 2026.

## License

This repository is licensed under the MIT License. See `LICENSE`.

