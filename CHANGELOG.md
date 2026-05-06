# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- GitHub Actions workflow (`.github/workflows/ci.yml`): Ruff + pytest on Python 3.10 and 3.12.
- Unit tests under `tests/unit/` for `gucm.config` and `gucm.exposure` (no CLIMADA required).
- `gucm/outputs/validate.py` and `scripts/04_validate_baseline.py`: directional checks on persisted run outputs; unit tests in `tests/unit/test_validate.py`.
- Phase 8 / UNSEQUA: `gucm/uncertainty.py`, `scripts/05_uncertainty.py`, `tests/unit/test_uncertainty.py`; TC impact curves accept optional `v_half` / `scale` overrides (`gucm/impact/functions.py`) plus `tc_sigmoid_params()` and `tests/unit/test_impact_functions.py`.
- Direct dependency `scipy>=1.13` for UNSEQUA parameter distributions.
- **`scripts/run_pipeline.py`** and **`gucm/pipeline_baseline.py`**: single-process TC baseline (01→02→03→04) with registry-backed hazard build.
- **`gucm/hazard/base.py`**, **`gucm/hazard/registry.py`**, **`TCHazardBuilder`** in `gucm/hazard/tc.py`; `scripts/02_build_hazard_tc.py` uses **`get_builder("TC")`**; `gucm/hazard/__init__.py` imports `tc` for registration side effects.
- **`gucm/outputs/run_dir.py`**: load persisted ELT/EP/metadata and **`validate_baseline_run_directory`**; `scripts/04_validate_baseline.py` refactored to use **`impact_result_from_run_dir`**.
- **`gucm/hazard/centroids.py`**: validate exposure rows / deferred modes before importing CLIMADA (cleaner errors without `.[climada]`).
- Tests: `tests/unit/test_centroids.py`, `test_hazard_*.py`, `test_impact_engine.py`, `test_persist.py`, `test_run_dir.py`; `tests/integration/test_pipeline_smoke.py`, `test_pipeline_e2e.py` (gated on **`CLIMADA_DATA`** + **`@pytest.mark.integration`**).
- **`.github/workflows/integration.yml`**: manual workflow with `CLIMADA_DATA=1` and `pytest -m integration`; **`pyproject.toml`** registers the **`integration`** pytest marker.

### Implementation checkpoint (resume here)

**Last completed:** full scripted baseline path including **`scripts/run_pipeline.py`**, hazard **registry**, shared **run_dir** validation helpers, expanded **unit + integration** tests, and **integration** GitHub Actions workflow (manual).

**Suggested next steps** (see `docs/Scripts_Plan.md`):

1. Peril stubs (`flood`, `scs`, …) raising `NotImplementedError`, registered when ready.
2. Richer integration smoke (synthetic `TropCyclone` fixtures in `conftest.py`) when CLIMADA is installed in CI or a cached hazard artifact is checked in for tests only.

### Notes

- **Linting:** this repository uses **[Ruff](https://docs.astral.sh/ruff/)** (`ruff check` in CI;
  `line-length = 120`, `target-version = py310` in `pyproject.toml`). Pylint is not configured.
- **Optional `[climada]` extra:** `pyproject.toml` targets CLIMADA 6.x per `docs/Scripts_Plan.md`. If your index does not publish that range yet, install CLIMADA from the channel or revision your environment uses, then align the pin.

## [0.1.0] — 2026-05

### Added

- Documentation set under `docs/` (literature review, implementation plan, scripts plan).
- Python package `gucm` with exposure validation, TC hazard helpers, impact engine, and run persistence.
- Scripts `00`–`03` per `docs/Scripts_Plan.md` (env check, exposure build, TC hazard build, impact run).
- Community files: `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `AGENTS.md`.

Repository: https://github.com/cmelhauser/global-unified-cat-model
