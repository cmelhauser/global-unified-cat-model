from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import gucm.hazard.tc  # noqa: F401 — register ``TCHazardBuilder`` ("TC")
from gucm.config import CACHE_DIR
from gucm.exposure import climada_exposures_from_validated_df, load_exposure_df
from gucm.hazard.centroids import centroids_from_exposures
from gucm.hazard.registry import get_builder, list_perils
from gucm.impact.engine import compute_impact
from gucm.impact.functions import tc_impact_funcset
from gucm.outputs.persist import build_metadata, make_run_dir, write_outputs
from gucm.outputs.run_dir import validate_baseline_run_directory


@dataclass
class TcBaselinePipelineConfig:
    """Paths and options for the TC scripts 01→03→04 baseline chain."""

    raw_exposure: Path
    processed_exposure: Path
    hazard_hdf5: Path
    peril: str = "TC"
    basin: str = "NA"
    years: tuple[int, int] | None = None
    track_source: str | None = None
    force_reload_tracks: bool = False
    min_nonzero_pct: float = 0.01
    region: str = "NA"
    run_id: str | None = None
    save_mat: bool = False
    aep_years: int = 20_000
    skip_validate: bool = False
    metadata_extra: dict | None = None


@dataclass
class TcBaselinePipelineResult:
    processed_exposure: Path
    hazard_hdf5: Path
    run_dir: Path
    validation_ok: bool | None


def run_tc_baseline_pipeline(cfg: TcBaselinePipelineConfig) -> TcBaselinePipelineResult:
    """
    Execute exposure validation → TC hazard HDF5 → impact run → optional validation.

    Requires ``pip install -e '.[climada]'`` for CLIMADA-backed steps (2–3).
    """
    peril = cfg.peril.strip().upper()
    if peril not in list_perils():
        raise ValueError(f"Unknown peril {cfg.peril!r}. Registered builders: {list_perils()}")
    if peril != "TC":
        raise ValueError(f"This pipeline supports TC only for now; got {peril!r}.")

    df, _summary = load_exposure_df(cfg.raw_exposure, peril=peril)
    cfg.processed_exposure.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(cfg.processed_exposure)

    exposures = climada_exposures_from_validated_df(df, peril=peril)
    centroids = centroids_from_exposures(exposures)
    basin_filter = None if cfg.basin.upper() == "NONE" else cfg.basin

    builder_cls = get_builder(peril)
    builder = builder_cls()
    hazard = builder.build(
        centroids,
        track_source=cfg.track_source,
        basin=basin_filter,
        years=cfg.years,
        cache_dir=CACHE_DIR,
        force_reload=cfg.force_reload_tracks,
    )
    builder.sanity_check(hazard, min_nonzero_pct=cfg.min_nonzero_pct)
    cfg.hazard_hdf5.parent.mkdir(parents=True, exist_ok=True)
    hazard.write_hdf5(str(cfg.hazard_hdf5))

    try:
        from climada.hazard import TropCyclone
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    hazard_disk = TropCyclone.from_hdf5(str(cfg.hazard_hdf5))
    impf_set = tc_impact_funcset(region=cfg.region)
    result = compute_impact(
        exposures,
        hazard_disk,
        impf_set,
        save_mat=cfg.save_mat,
        aep_years=cfg.aep_years,
    )

    run_dir = make_run_dir(run_id=cfg.run_id)
    meta = build_metadata(
        run_id=run_dir.name,
        exposures=exposures,
        hazard=hazard_disk,
        impf_set=impf_set,
        region=cfg.region,
        aal=result.aal,
        extra=cfg.metadata_extra,
    )
    write_outputs(result, run_dir, metadata=meta)

    validation_ok: bool | None = None
    if not cfg.skip_validate:
        validation_ok, _report = validate_baseline_run_directory(run_dir)

    return TcBaselinePipelineResult(
        processed_exposure=cfg.processed_exposure,
        hazard_hdf5=cfg.hazard_hdf5,
        run_dir=run_dir,
        validation_ok=validation_ok,
    )
