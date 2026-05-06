from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from gucm.config import REPO_ROOT
from gucm.exposure import ExposureValidationError
from gucm.hazard.tc import HazardSanityError
from gucm.outputs.run_dir import impact_result_from_run_dir
from gucm.pipeline_baseline import TcBaselinePipelineConfig, run_tc_baseline_pipeline


def _loss_at_rp(ep_oep, return_period: float) -> float:
    d = ep_oep.dropna(subset=["return_period_yr", "loss"]).sort_values("return_period_yr")
    if d.empty:
        return float("nan")
    return float(np.interp(return_period, d["return_period_yr"], d["loss"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run TC baseline scripts 01→02→03→04 in one process (CLIMADA required for hazard/impact).",
    )
    parser.add_argument("--exposure", required=True, help="Raw exposure CSV or Parquet (script 01 input).")
    parser.add_argument(
        "--peril",
        default="TC",
        help="Peril code (must match a registered hazard builder; default TC).",
    )
    parser.add_argument(
        "--processed-exposure",
        default=None,
        help="Output validated exposure Parquet (default: data/processed/exposure_validated.parquet).",
    )
    parser.add_argument(
        "--hazard-output",
        default=None,
        help="Output TC hazard HDF5 (default: data/cache/tc_hazard.hdf5).",
    )
    parser.add_argument("--basin", default="NA", help="TC basin filter (use NONE for no filter).")
    parser.add_argument("--years", nargs=2, type=int, metavar=("START", "END"), default=None, help="Track year range.")
    parser.add_argument(
        "--track-source",
        default=None,
        help="Optional IBTrACS provider argument for CLIMADA from_ibtracs_netcdf.",
    )
    parser.add_argument("--region", default="NA", help="TC impact-function region (script 03).")
    parser.add_argument("--run-id", default=None, help="Optional impact run directory name.")
    parser.add_argument("--force-reload", action="store_true", help="Bypass TC tracks HDF5 cache.")
    parser.add_argument("--skip-validate", action="store_true", help="Skip Phase-7 validation after impact.")
    parser.add_argument("--save-mat", action="store_true", help="Retain full impact matrix (memory intensive).")
    parser.add_argument("--aep-years", type=int, default=20_000, help="Simulated years for AEP (default 20000).")
    parser.add_argument(
        "--min-nonzero-pct",
        type=float,
        default=0.01,
        help="Minimum fraction of events with non-zero intensity (hazard sanity).",
    )
    parser.add_argument(
        "--metadata-extra",
        default=None,
        help="Optional JSON object merged into run metadata['extra'].",
    )
    args = parser.parse_args(argv)

    raw = Path(args.exposure)
    default_processed = REPO_ROOT / "data/processed/exposure_validated.parquet"
    default_hazard = REPO_ROOT / "data/cache/tc_hazard.hdf5"
    processed = Path(args.processed_exposure) if args.processed_exposure else default_processed
    hazard_out = Path(args.hazard_output) if args.hazard_output else default_hazard
    years = tuple(args.years) if args.years is not None else None

    extra: dict | None = None
    if args.metadata_extra:
        try:
            extra = json.loads(args.metadata_extra)
            if not isinstance(extra, dict):
                raise ValueError("--metadata-extra must be a JSON object.")
        except json.JSONDecodeError as e:
            print(f"Invalid --metadata-extra JSON: {e}", file=sys.stderr)
            return 1

    cfg = TcBaselinePipelineConfig(
        raw_exposure=raw,
        processed_exposure=processed,
        hazard_hdf5=hazard_out,
        peril=args.peril,
        basin=args.basin,
        years=years,
        track_source=args.track_source,
        force_reload_tracks=args.force_reload,
        min_nonzero_pct=float(args.min_nonzero_pct),
        region=args.region,
        run_id=args.run_id,
        save_mat=args.save_mat,
        aep_years=int(args.aep_years),
        skip_validate=args.skip_validate,
        metadata_extra=extra,
    )

    try:
        result = run_tc_baseline_pipeline(cfg)
        res_imp = impact_result_from_run_dir(result.run_dir)
        oep100 = _loss_at_rp(res_imp.ep_oep, 100.0)

        print("✓ Pipeline complete")
        print(f"  Processed exposure : {result.processed_exposure}")
        print(f"  Hazard HDF5        : {result.hazard_hdf5}")
        print(f"  Run directory        : {result.run_dir}/")
        print(f"  Events               : {len(res_imp.elt)}")
        print(f"  AAL                  : ${res_imp.aal:,.0f}")
        print(f"  100-yr OEP           : ${oep100:,.0f}")

        if not args.skip_validate:
            assert result.validation_ok is not None
            if not result.validation_ok:
                print("Validation failed (see Phase-7 checks).", file=sys.stderr)
                return 1
        return 0
    except (
        ValueError,
        FileNotFoundError,
        RuntimeError,
        OSError,
        ExposureValidationError,
        HazardSanityError,
        MemoryError,
        NotImplementedError,
    ) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
