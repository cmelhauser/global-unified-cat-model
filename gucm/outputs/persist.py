from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

from gucm import __version__ as gucm_version
from gucm.config import ELT_FILENAME, EP_FILENAME, METADATA_FILENAME, OUTPUT_DIR
from gucm.impact.engine import ImpactResult


def make_run_dir(
    base: Path = OUTPUT_DIR,
    *,
    run_id: str | None = None,
) -> Path:
    rid = run_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    p = base / rid
    p.mkdir(parents=True, exist_ok=False)
    return p


def build_metadata(
    *,
    run_id: str,
    exposures: Any,
    hazard: Any,
    impf_set: Any,
    region: str,
    aal: float,
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    try:
        import climada

        climada_version = getattr(climada, "__version__", "unknown")
    except ImportError:
        climada_version = "not_installed"

    inten = getattr(hazard, "intensity", None)
    if inten is not None and hasattr(inten, "shape") and len(inten.shape) >= 2:
        n_centroids = int(inten.shape[1])
    else:
        c = getattr(hazard, "centroids", None)
        lat = getattr(c, "lat", None) if c is not None else None
        n_centroids = int(len(lat)) if lat is not None else 0

    meta: dict[str, Any] = {
        "run_id": run_id,
        "climada_version": str(climada_version),
        "gucm_version": gucm_version,
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "n_exposure_pts": int(len(exposures.gdf)),
        "n_events": int(len(getattr(hazard, "event_id", []))),
        "n_centroids": n_centroids,
        "peril": "TC",
        "region": region,
        "aal": float(aal),
        "extra": dict(extra) if extra else {},
    }
    return meta


def write_outputs(result: ImpactResult, run_dir: Path, *, metadata: dict[str, Any]) -> None:
    run_dir.mkdir(parents=True, exist_ok=True)
    result.elt.to_parquet(run_dir / ELT_FILENAME, index=False)
    ep = pd.concat(
        [
            result.ep_oep.assign(curve_type="OEP"),
            result.ep_aep.assign(curve_type="AEP"),
        ],
        ignore_index=True,
    )
    ep.to_parquet(run_dir / EP_FILENAME, index=False)
    with (run_dir / METADATA_FILENAME).open("w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
