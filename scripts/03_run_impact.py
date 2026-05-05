from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from gucm.exposure import ExposureValidationError, climada_exposures_from_validated_df, load_exposure_df
from gucm.impact.engine import compute_impact
from gucm.impact.functions import tc_impact_funcset
from gucm.outputs.persist import build_metadata, make_run_dir, write_outputs


def _load_tc_hazard(path: Path):
    try:
        from climada.hazard import TropCyclone
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    return TropCyclone.from_hdf5(str(path))


def _loss_at_rp(ep_oep, return_period: float) -> float:
    d = ep_oep.dropna(subset=["return_period_yr", "loss"]).sort_values("return_period_yr")
    if d.empty:
        return float("nan")
    return float(np.interp(return_period, d["return_period_yr"], d["loss"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run TC impact (exposure + hazard HDF5 → ELT + EP curves).")
    parser.add_argument("--exposure", required=True, help="Validated exposure (.parquet or .csv).")
    parser.add_argument("--hazard", required=True, help="TC hazard HDF5 (e.g. from 02_build_hazard_tc.py).")
    parser.add_argument("--region", default="NA", help="TC impact-function region (see gucm.impact.functions).")
    parser.add_argument("--run-id", default=None, help="Optional run directory name (default UTC timestamp).")
    parser.add_argument("--save-mat", action="store_true", help="Keep full impact matrix (memory intensive).")
    parser.add_argument("--aep-years", type=int, default=20_000, help="Simulated years for AEP curve (default 20000).")
    parser.add_argument(
        "--metadata-extra",
        default=None,
        help="Optional JSON object merged into metadata['extra'] (e.g. track provenance).",
    )
    parser.add_argument("--peril", default="TC", help="Peril code for exposure validation (default TC).")
    args = parser.parse_args(argv)

    exp_path = Path(args.exposure)
    haz_path = Path(args.hazard)

    extra: dict | None = None
    if args.metadata_extra:
        try:
            extra = json.loads(args.metadata_extra)
            if not isinstance(extra, dict):
                raise ValueError("--metadata-extra must be a JSON object.")
        except json.JSONDecodeError as e:
            print(f"Invalid --metadata-extra JSON: {e}", file=sys.stderr)
            return 1

    try:
        df, _summary = load_exposure_df(exp_path, peril=args.peril)
        exposures = climada_exposures_from_validated_df(df, peril=args.peril)
        hazard = _load_tc_hazard(haz_path)
        impf_set = tc_impact_funcset(region=args.region)

        try:
            result = compute_impact(
                exposures,
                hazard,
                impf_set,
                save_mat=args.save_mat,
                aep_years=args.aep_years,
            )
        except MemoryError as e:
            print(
                "MemoryError during impact calculation. Retry without --save-mat (default is off).",
                file=sys.stderr,
            )
            print(f"{type(e).__name__}: {e}", file=sys.stderr)
            return 1

        run_dir = make_run_dir(run_id=args.run_id)
        meta = build_metadata(
            run_id=run_dir.name,
            exposures=exposures,
            hazard=hazard,
            impf_set=impf_set,
            region=args.region,
            aal=result.aal,
            extra=extra,
        )
        write_outputs(result, run_dir, metadata=meta)

        oep100 = _loss_at_rp(result.ep_oep, 100.0)
        print("✓ Impact run complete")
        print(f"  Run directory : {run_dir}/")
        print(f"  Events        : {len(result.elt)}")
        print(f"  AAL           : ${result.aal:,.0f}")
        print(f"  100-yr OEP    : ${oep100:,.0f}")
        return 0
    except (ExposureValidationError, FileNotFoundError, ValueError, RuntimeError, MemoryError) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
