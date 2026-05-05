from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from gucm.config import ELT_FILENAME, EP_FILENAME, METADATA_FILENAME
from gucm.impact.engine import ImpactResult
from gucm.outputs.validate import run_validation


def _load_run_dir(run_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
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


def _split_ep(ep: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    if "curve_type" not in ep.columns:
        raise ValueError("EP curves parquet must contain 'curve_type' column (expected 'OEP' and 'AEP').")
    oep = ep[ep["curve_type"] == "OEP"].drop(columns=["curve_type"], errors="ignore").reset_index(drop=True)
    aep = ep[ep["curve_type"] == "AEP"].drop(columns=["curve_type"], errors="ignore").reset_index(drop=True)
    return oep, aep


def _print_report(title: str, report) -> None:
    print(title)
    for c in report.checks:
        status = "PASS" if c["passed"] else "FAIL"
        print(f"  [{status}] {c['name']}: {c['detail']}")
    print(f"  => overall: {'PASS' if report.passed else 'FAIL'}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a completed run directory (Phase 7).")
    parser.add_argument("--run-dir", required=True, help="Run directory under data/outputs/<run_id>/")
    parser.add_argument("--reference-run", default=None, help="Optional reference run directory for AAL comparison.")
    parser.add_argument("--expected-aal-min", type=float, default=None, help="Optional expected minimum AAL.")
    parser.add_argument("--expected-aal-max", type=float, default=None, help="Optional expected maximum AAL.")
    args = parser.parse_args(argv)

    run_dir = Path(args.run_dir)
    ref_dir = Path(args.reference_run) if args.reference_run else None

    expected_range = None
    if (args.expected_aal_min is None) ^ (args.expected_aal_max is None):
        parser.error("Provide both --expected-aal-min and --expected-aal-max, or neither.")
    if args.expected_aal_min is not None and args.expected_aal_max is not None:
        expected_range = (float(args.expected_aal_min), float(args.expected_aal_max))

    try:
        elt, ep, meta = _load_run_dir(run_dir)
        oep, aep = _split_ep(ep)
        aal = float(meta.get("aal", float("nan")))
        result = ImpactResult(elt=elt, aal=aal, ep_oep=oep, ep_aep=aep, impact_obj=None)

        report = run_validation(result, expected_aal_range=expected_range)
        _print_report("Validation report", report)

        ok = bool(report.passed)

        if ref_dir is not None:
            _elt_ref, _ep_ref, meta_ref = _load_run_dir(ref_dir)
            ref_aal = float(meta_ref.get("aal", float("nan")))
            ratio = float("nan") if not np.isfinite(ref_aal) or ref_aal == 0 else float(aal / ref_aal)
            ratio_ok = bool(np.isfinite(ratio) and (0.5 <= ratio <= 2.0))
            print("Reference comparison")
            print(f"  current aal : {aal:.6g}")
            print(f"  ref aal     : {ref_aal:.6g}")
            print(f"  ratio       : {ratio:.6g} (expected within [0.5, 2.0])")
            print(f"  => {'PASS' if ratio_ok else 'FAIL'}")
            ok = ok and ratio_ok

        return 0 if ok else 1
    except (FileNotFoundError, ValueError, OSError) as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

