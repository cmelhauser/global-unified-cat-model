"""Shared helpers for peril stage skeletons (Phase 2).

Each stage script should accept :class:`gucm.stage_args.StageArgs` from the runner and
write a :class:`gucm._manifest.Manifest` under ``<stage_dir>/manifest.json``.

Scientific implementations replace placeholder bodies in later phases; the manifest
shape and ClimateState wiring for stage 13 are part of the public contract.
"""

from __future__ import annotations

import pathlib
from typing import Any

from gucm._io import write_manifest
from gucm._manifest import Manifest
from gucm.stage_args import StageArgs


def require_stage13_climate_state(args: StageArgs) -> None:
    """Validate that stage 13 received the shared ClimateState stream from the runner."""

    if args.stage != "13":
        raise ValueError(
            "require_stage13_climate_state applies only to stage 13; "
            f"got stage={args.stage!r} peril={args.peril_key!r}."
        )
    sid = args.climate_state_stream_id
    if sid is None or not str(sid).strip():
        raise ValueError(
            "Stage 13 requires a non-empty climate_state_stream_id from the runner "
            "(shared ClimateState contract)."
        )
    entries = args.climate_state_year_entries
    if entries is None:
        raise ValueError(
            "Stage 13 requires climate_state_year_entries from the runner "
            "(shared ClimateState contract)."
        )
    if len(entries) != args.n_years:
        raise ValueError(
            f"climate_state_year_entries has length {len(entries)} but n_years={args.n_years}."
        )


def write_stage_manifest(
    *,
    stage: str,
    peril_key: str,
    run_id: str,
    stage_dir: str,
    assumptions: dict[str, Any] | None = None,
    quality_flags: dict[str, Any] | None = None,
    schema_versions: dict[str, str] | None = None,
    extra_outputs: dict[str, Any] | None = None,
) -> None:
    """Write a minimal stage manifest to ``<stage_dir>/manifest.json``.

    Args:
        stage: Stage token (e.g. ``\"03\"``, ``\"11b\"``).
        peril_key: Peril registry key.
        run_id: Run identifier.
        stage_dir: Output directory for this stage.
        assumptions: Methodological assumptions (grow in later phases).
        quality_flags: QA / validation-only / skip markers.
        schema_versions: e.g. sparse-event schema for stages 08/13.
        extra_outputs: Paths or inline records merged into ``outputs``.
    """

    out_dir = pathlib.Path(stage_dir)
    manifest = Manifest(
        stage=stage,
        peril_key=peril_key,
        run_id=run_id,
        inputs={},
        outputs={"stage_dir": str(out_dir), **(extra_outputs or {})},
        assumptions=assumptions or {},
        quality_flags=quality_flags or {},
        schema_versions=schema_versions or {},
    )
    write_manifest(out_dir / "manifest.json", manifest)

