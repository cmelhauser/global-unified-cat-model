from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from gucm.impact.engine import ImpactResult


@dataclass(frozen=True)
class ValidationCheck:
    name: str
    passed: bool
    detail: str


@dataclass(frozen=True)
class ValidationReport:
    passed: bool
    checks: list[dict]


def _interp_loss_at_return_period(ep_oep: pd.DataFrame, return_period: float) -> float:
    d = ep_oep.dropna(subset=["return_period_yr", "loss"]).sort_values("return_period_yr")
    if d.empty:
        return float("nan")
    rp = d["return_period_yr"].to_numpy(dtype=float)
    loss = d["loss"].to_numpy(dtype=float)
    return float(np.interp(float(return_period), rp, loss))


def _is_nondecreasing(x: np.ndarray) -> bool:
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    if x.size <= 1:
        return True
    return bool(np.all(np.diff(x) >= -1e-12))


def run_validation(
    result: ImpactResult,
    *,
    expected_aal_range: tuple[float, float] | None = None,
) -> ValidationReport:
    checks: list[ValidationCheck] = []

    # 1) ELT non-empty
    elt_len = int(len(result.elt))
    checks.append(
        ValidationCheck(
            name="elt_nonempty",
            passed=elt_len > 0,
            detail=f"elt rows = {elt_len}",
        )
    )

    # 2) Losses non-negative
    if elt_len == 0 or "loss" not in result.elt.columns:
        checks.append(
            ValidationCheck(
                name="losses_nonnegative",
                passed=False,
                detail="missing ELT 'loss' column or empty ELT",
            )
        )
    else:
        min_loss = float(pd.to_numeric(result.elt["loss"], errors="coerce").min())
        checks.append(
            ValidationCheck(
                name="losses_nonnegative",
                passed=bool(np.isfinite(min_loss) and min_loss >= 0.0),
                detail=f"min loss = {min_loss:.6g}",
            )
        )

    # 3) AAL positive
    aal = float(result.aal)
    checks.append(
        ValidationCheck(
            name="aal_positive",
            passed=bool(np.isfinite(aal) and aal > 0.0),
            detail=f"aal = {aal:.6g}",
        )
    )

    # 4) OEP monotone
    if result.ep_oep is None or len(result.ep_oep) == 0:
        checks.append(
            ValidationCheck(
                name="oep_monotone",
                passed=False,
                detail="missing/empty OEP curve",
            )
        )
    else:
        d = result.ep_oep.dropna(subset=["return_period_yr", "loss"]).sort_values("return_period_yr")
        ok = _is_nondecreasing(d["loss"].to_numpy(dtype=float))
        checks.append(
            ValidationCheck(
                name="oep_monotone",
                passed=ok,
                detail=f"points = {len(d)}",
            )
        )

    # 5) 100-yr OEP > AAL
    if result.ep_oep is None or len(result.ep_oep) == 0:
        checks.append(
            ValidationCheck(
                name="p100_gt_aal",
                passed=False,
                detail="missing/empty OEP curve",
            )
        )
    else:
        p100 = _interp_loss_at_return_period(result.ep_oep, 100.0)
        checks.append(
            ValidationCheck(
                name="p100_gt_aal",
                passed=bool(np.isfinite(p100) and np.isfinite(aal) and p100 > aal),
                detail=f"p100 = {p100:.6g}, aal = {aal:.6g}",
            )
        )

    # 6) Optional AAL range check
    if expected_aal_range is not None:
        lo, hi = expected_aal_range
        ok = bool(np.isfinite(aal) and float(lo) <= aal <= float(hi))
        checks.append(
            ValidationCheck(
                name="aal_in_range",
                passed=ok,
                detail=f"aal = {aal:.6g}, expected ∈ [{float(lo):.6g}, {float(hi):.6g}]",
            )
        )

    passed = all(c.passed for c in checks)
    return ValidationReport(
        passed=passed,
        checks=[{"name": c.name, "passed": c.passed, "detail": c.detail} for c in checks],
    )

