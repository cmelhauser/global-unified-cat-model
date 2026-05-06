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

### Implementation checkpoint (resume here)

**Last completed:** `scripts/05_uncertainty.py` with `gucm/uncertainty.py` (Phase 8).

**Suggested next steps** (see `docs/Scripts_Plan.md`):

1. `scripts/run_pipeline.py` top-level orchestrator (optional).
2. Optional: expand tests (impact engine with mocks, integration gated on `CLIMADA_DATA`).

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
