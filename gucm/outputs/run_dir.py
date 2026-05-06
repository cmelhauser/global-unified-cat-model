from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from gucm.config import ELT_FILENAME, EP_FILENAME, METADATA_FILENAME
from gucm.impact.engine import ImpactResult
from gucm.outputs.validate import ValidationReport, run_validation


def load_baseline_run_parquet(run_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """Load ELT, EP curves (combined), and metadata JSON from a completed run directory."""
    elt_path = run_dir / ELT_FILENAME
    ep_path = run_dir / EP_FILENAME
    meta_path = run_dir / METADATA_FILENAME

    if not elt_path.exists():
        raise FileNotFoundError(f"Missing ELT: {elt_path}")
    if not ep_path.exists():
        raise FileNotFoundError(f"Missing EP curves: {ep_path}")
    if not meta_path.exists():
        raise FileNotFoundError(f"Missing metadata: {meta_path}")

    elt = pd.read_parquet(elt_path)
    ep = pd.read_parquet(ep_path)
    with meta_path.open("r", encoding="utf-8") as f:
        meta = json.load(f)
    return elt, ep, meta


def split_ep_curves(ep: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split combined EP parquet into OEP and AEP frames."""
    if "curve_type" not in ep.columns:
        raise ValueError("EP curves parquet must contain 'curve_type' column (expected 'OEP' and 'AEP').")
    oep = ep[ep["curve_type"] == "OEP"].drop(columns=["curve_type"], errors="ignore").reset_index(drop=True)
    aep = ep[ep["curve_type"] == "AEP"].drop(columns=["curve_type"], errors="ignore").reset_index(drop=True)
    return oep, aep


def impact_result_from_run_dir(run_dir: Path) -> ImpactResult:
    """Reconstruct a lightweight ``ImpactResult`` for validation (no CLIMADA objects)."""
    elt, ep, meta = load_baseline_run_parquet(run_dir)
    oep, aep = split_ep_curves(ep)
    aal = float(meta.get("aal", float("nan")))
    return ImpactResult(elt=elt, aal=aal, ep_oep=oep, ep_aep=aep, impact_obj=None)


def validate_baseline_run_directory(
    run_dir: Path,
    *,
    reference_run: Path | None = None,
    expected_aal_range: tuple[float, float] | None = None,
) -> tuple[bool, ValidationReport]:
    """
    Run Phase-7 checks on ``run_dir``.

    Returns ``(ok, report)``. Optional ``reference_run`` enforces AAL ratio within ``[0.5, 2.0]``.
    """
    result = impact_result_from_run_dir(run_dir)
    report = run_validation(result, expected_aal_range=expected_aal_range)
    ok = bool(report.passed)

    if reference_run is not None:
        ref = impact_result_from_run_dir(reference_run)
        ref_aal = float(ref.aal)
        ratio = float("nan") if not np.isfinite(ref_aal) or ref_aal == 0 else float(result.aal / ref_aal)
        ratio_ok = bool(np.isfinite(ratio) and (0.5 <= ratio <= 2.0))
        ok = ok and ratio_ok

    return ok, report
