from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt

import gucm.hazard.tc  # noqa: F401 — register TC builder
from gucm.config import CACHE_DIR
from gucm.exposure import ExposureValidationError, climada_exposures_from_validated_df, load_exposure_df
from gucm.hazard.centroids import centroids_from_exposures
from gucm.hazard.registry import get_builder
from gucm.hazard.tc import HazardSanityError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build TC hazard from validated exposure + IBTrACS.")
    parser.add_argument("--exposure", required=True, help="Validated exposure (.parquet or .csv).")
    parser.add_argument(
        "--basin",
        default="NA",
        help="TC basin filter (e.g. NA, EP). Use NONE for no basin filter.",
    )
    parser.add_argument(
        "--years",
        nargs=2,
        type=int,
        metavar=("START", "END"),
        default=None,
        help="Year range inclusive (optional).",
    )
    parser.add_argument(
        "--track-source",
        default=None,
        help="Optional IBTrACS provider argument passed to CLIMADA from_ibtracs_netcdf.",
    )
    parser.add_argument(
        "--output",
        default=str(Path("data/cache/tc_hazard.hdf5")),
        help="Output hazard HDF5 path.",
    )
    parser.add_argument("--force-reload", action="store_true", help="Bypass tracks cache.")
    parser.add_argument("--plot", action="store_true", help="Save max-intensity map PNG next to output.")
    parser.add_argument("--peril", default="TC", help="Peril code for exposure validation (default TC).")
    parser.add_argument(
        "--min-nonzero-pct",
        type=float,
        default=0.01,
        help="Minimum fraction of events with any non-zero intensity (default 0.01).",
    )
    args = parser.parse_args(argv)

    exp_path = Path(args.exposure)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    years = tuple(args.years) if args.years is not None else None

    try:
        df, _summary = load_exposure_df(exp_path, peril=args.peril)
        exposures = climada_exposures_from_validated_df(df, peril=args.peril)

        centroids = centroids_from_exposures(exposures)
        print(f"Centroids: {len(centroids.lat)}")

        basin_filter = None if args.basin.upper() == "NONE" else args.basin

        builder_cls = get_builder("TC")
        builder = builder_cls()
        hazard = builder.build(
            centroids,
            track_source=args.track_source,
            basin=basin_filter,
            years=years,
            cache_dir=CACHE_DIR,
            force_reload=args.force_reload,
        )
        print(f"Hazard footprint: {len(hazard.event_id)} events, {len(centroids.lat)} centroids")

        diag = builder.sanity_check(hazard, min_nonzero_pct=args.min_nonzero_pct)
        print(f"Sanity: max_wind_ms={diag['max_wind_ms']:.2f}, events_nonzero_pct={diag['events_nonzero_pct']:.3f}")

        hazard.write_hdf5(str(out_path))

        if args.plot:
            import numpy as np

            mx_per_c = np.asarray(hazard.intensity.max(axis=0)).ravel()
            fig, ax = plt.subplots(figsize=(8, 5))
            sc = ax.scatter(hazard.centroids.lon, hazard.centroids.lat, c=mx_per_c, s=6, cmap="viridis")
            ax.set_xlabel("longitude")
            ax.set_ylabel("latitude")
            ax.set_title("TC hazard — max intensity per centroid")
            fig.colorbar(sc, ax=ax, label="intensity (CLIMADA units)")
            fig.tight_layout()
            plot_path = out_path.with_suffix(".max_intensity.png")
            fig.savefig(plot_path, dpi=200)
            plt.close(fig)
            print(f"Plot: {plot_path}")

        print(f"✓ TC hazard written: {out_path}")
        return 0
    except (ExposureValidationError, FileNotFoundError, HazardSanityError, RuntimeError, NotImplementedError) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
