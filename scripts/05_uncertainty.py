from __future__ import annotations

import argparse
import sys
from pathlib import Path

from gucm.config import GLOBAL_SEED
from gucm.exposure import ExposureValidationError, climada_exposures_from_validated_df, load_exposure_df
from gucm.uncertainty import run_tc_uncertainty_unsequa, top_uncertainty_drivers, write_uncertainty_bundle


def _load_tc_hazard(path: Path):
    try:
        from climada.hazard import TropCyclone
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    return TropCyclone.from_hdf5(str(path))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Phase 8: TC uncertainty and sensitivity via CLIMADA UNSEQUA (CalcImpact)."
    )
    parser.add_argument("--exposure", required=True, help="Validated exposure (.parquet or .csv).")
    parser.add_argument("--hazard", required=True, help="TC hazard HDF5 (e.g. from 02_build_hazard_tc.py).")
    parser.add_argument("--region", default="NA", help="Regional TC calibration for baseline vulnerability.")
    parser.add_argument("--n-samples", type=int, default=100, help="Number of UNSEQUA samples (default 100).")
    parser.add_argument("--output", required=True, help="Output directory (e.g. data/outputs/uncertainty/).")
    parser.add_argument("--portfolio-scale-min", type=float, default=0.9, help="Uniform lower bound on value scale.")
    parser.add_argument("--portfolio-scale-max", type=float, default=1.1, help="Uniform upper bound on value scale.")
    parser.add_argument(
        "--v-half-relative-std",
        type=float,
        default=0.1,
        help="Gaussian std for v_half as a fraction of nominal regional v_half (default 0.1).",
    )
    parser.add_argument(
        "--return-periods",
        type=float,
        nargs="+",
        default=[100.0],
        help="OEP return periods (years) passed through to UNSEQUA freq_curve (default: 100).",
    )
    parser.add_argument("--seed", type=int, default=GLOBAL_SEED, help="RNG seed for reproducible sampling.")
    parser.add_argument("--peril", default="TC", help="Peril code for exposure validation (default TC).")
    args = parser.parse_args(argv)

    exp_path = Path(args.exposure)
    haz_path = Path(args.hazard)
    out_dir = Path(args.output)
    bounds = (float(args.portfolio_scale_min), float(args.portfolio_scale_max))
    return_periods = tuple(float(x) for x in args.return_periods)

    try:
        df, _summary = load_exposure_df(exp_path, peril=args.peril)
        exposures = climada_exposures_from_validated_df(df, peril=args.peril)
        hazard = _load_tc_hazard(haz_path)

        result = run_tc_uncertainty_unsequa(
            exposures,
            hazard,
            region=args.region,
            n_samples=int(args.n_samples),
            seed=int(args.seed),
            portfolio_scale_bounds=bounds,
            v_half_relative_std=float(args.v_half_relative_std),
            return_periods=return_periods,
        )

        write_uncertainty_bundle(result, out_dir)

        drivers = top_uncertainty_drivers(result.sensitivity_ranking)
        print("✓ Uncertainty analysis complete")
        print(f"  Output directory : {out_dir.resolve()}/")
        print(f"  Sampling         : {result.sampling_method}")
        print(f"  Sensitivity      : {result.sensitivity_method}")
        if result.summary.get("aal_mean") is not None:
            std = float(result.summary.get("aal_std") or 0.0)
            print(f"  AAL mean ± std   : {float(result.summary['aal_mean']):.6g} ± {std:.6g}")
        if result.sensitivity_error:
            print(f"  Sensitivity note : {result.sensitivity_error}")
        print("  Top drivers (aai_agg)")
        if not drivers:
            print("    (none)")
        else:
            for row in drivers:
                param = row.get("param", "?")
                si = row.get("si", float("nan"))
                print(f"    - {param}: {si}")

        return 0
    except (ExposureValidationError, FileNotFoundError, ValueError, RuntimeError, OSError) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
