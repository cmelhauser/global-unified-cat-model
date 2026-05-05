from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt

from gucm.exposure import ExposureValidationError, load_exposure_df


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Load, validate, and persist exposure data.")
    parser.add_argument("--input", required=True, help="Input exposure file (.csv or .parquet).")
    parser.add_argument(
        "--output",
        default=str(Path("data/processed/exposure_validated.parquet")),
        help="Output parquet path (default: data/processed/exposure_validated.parquet).",
    )
    parser.add_argument("--peril", default="TC", help="Peril code (default: TC).")
    parser.add_argument("--plot", action="store_true", help="Save a scatter plot to data/processed.")
    args = parser.parse_args(argv)

    in_path = Path(args.input)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        df, summary = load_exposure_df(in_path, peril=args.peril)

        print("Exposure validation summary")
        print(f"- rows: {summary.n_rows}")
        print(f"- lat:  [{summary.lat_min:.4f}, {summary.lat_max:.4f}]")
        print(f"- lon:  [{summary.lon_min:.4f}, {summary.lon_max:.4f}]")
        print(f"- value:[{summary.value_min:.2f}, {summary.value_max:.2f}]")
        print(f"- {summary.impf_col} unique: {summary.impf_unique}")

        df.to_parquet(out_path, index=False)

        if args.plot:
            plot_path = out_path.parent / "exposure_map.png"
            fig, ax = plt.subplots(figsize=(8, 5))
            sc = ax.scatter(df["longitude"], df["latitude"], c=df["value"], s=6, cmap="viridis")
            ax.set_xlabel("longitude")
            ax.set_ylabel("latitude")
            ax.set_title(f"Exposure locations (peril={args.peril.upper()})")
            fig.colorbar(sc, ax=ax, label="value")
            fig.tight_layout()
            fig.savefig(plot_path, dpi=200)
            plt.close(fig)
            print(f"- plot: {plot_path}")

        print(f"✓ {summary.n_rows} exposure points loaded; no validation errors.")
        return 0
    except (ExposureValidationError, FileNotFoundError) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

