"""Typed contract between the pipeline runner and each peril stage (Phase 2+).

Stage scripts must accept :class:`StageArgs` from their ``main`` entrypoint. Keeping this
type in ``gucm`` (not in the repository-root orchestrator) lets per-stage modules stay
importable and mypy-checkable without depending on CLI wiring details.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class StageArgs:
    """Arguments passed to each stage ``main`` function.

    Attributes:
        run_id: Logical run identifier; anchors output paths and seed derivation.
        peril_key: Registry key (e.g. ``"tc"``); must match :mod:`gucm.perils.registry`.
        stage: Stage index token (``"01"``..``"15"`` or ``"11b"``).
        stage_name: Stable directory suffix (e.g. ``"download_era5"``).
        n_years: Simulation/years length for the stochastic catalog (catalog-axis).
        dry_run: If true, stages must not download data or run heavy numerics; manifests
            and directory structure are still written where applicable.
        validate: Reserved for validation/QA modes (Stage 03 and calibration hooks).
        skip_ml: If true, Layer-4 training stages may emit a skipped manifest (hazard-only).
        seed: Per-stage deterministic RNG seed derived by the runner.
        stage_dir: Absolute or relative path to this stage's artifact directory.
        climate_state_stream_id: Non-empty only for stage ``"13"``: id of the shared
            per-year :class:`~gucm.climate_state.state.ClimateState` stream for this run.
        climate_state_year_entries: Non-empty only for stage ``"13"``: manifest-safe
            per-year subset of climate fields consumed by this peril for audit.
    """

    run_id: str
    peril_key: str
    stage: str
    stage_name: str
    n_years: int
    dry_run: bool
    validate: bool
    skip_ml: bool
    seed: int
    stage_dir: str
    climate_state_stream_id: str | None = None
    climate_state_year_entries: list[dict[str, Any]] | None = None
