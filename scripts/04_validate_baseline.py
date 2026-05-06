from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

from gucm.outputs.run_dir import impact_result_from_run_dir
from gucm.outputs.validate import run_validation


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
        result = impact_result_from_run_dir(run_dir)
        report = run_validation(result, expected_aal_range=expected_range)
        _print_report("Validation report", report)

        ok = bool(report.passed)

        if ref_dir is not None:
            ref_result = impact_result_from_run_dir(ref_dir)
            ref_aal = float(ref_result.aal)
            aal = float(result.aal)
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
