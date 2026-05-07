"""ERA5/ERA5-Land download entry point (Phase 1 scaffold).

This file intentionally provides only:
- a stable CLI shape,
- idempotent "already downloaded" behavior,
- and a placeholder artifact to exercise pipeline wiring.

Real CDS download logic should be implemented once a variable registry and credentials
handling are finalized.
"""

from __future__ import annotations

import argparse
import pathlib


def build_parser() -> argparse.ArgumentParser:
    """Build an argparse parser for the download CLI."""

    p = argparse.ArgumentParser()
    p.add_argument("--variables", nargs="+", required=True)
    p.add_argument("--year", type=int, required=True)
    p.add_argument("--month", type=int, required=True)
    p.add_argument("--out-dir", default="runs/_cache/era5_raw")
    p.add_argument("--dry-run", action="store_true")
    return p


def main(argv: list[str] | None = None) -> None:
    """CLI entry point for the download scaffold."""

    args = build_parser().parse_args(argv)
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    # Scaffold: write a tiny marker file to prove idempotency wiring.
    marker = out_dir / f"ERA5_{args.year:04d}{args.month:02d}__{'-'.join(args.variables)}.txt"
    if args.dry_run:
        return
    if not marker.exists():
        marker.write_text("placeholder\n", encoding="utf-8")


if __name__ == "__main__":
    main()
