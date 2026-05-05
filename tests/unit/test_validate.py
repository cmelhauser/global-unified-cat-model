from __future__ import annotations

import pandas as pd

from gucm.impact.engine import ImpactResult
from gucm.outputs.validate import run_validation


def _valid_result(*, aal: float = 10.0) -> ImpactResult:
    elt = pd.DataFrame(
        {
            "event_id": [1, 2, 3],
            "event_name": ["a", "b", "c"],
            "year": [2000, 2001, 2002],
            "loss": [1.0, 2.0, 3.0],
            "loss_ratio": [0.01, 0.02, 0.03],
        }
    )
    ep_oep = pd.DataFrame({"return_period_yr": [2.0, 10.0, 100.0], "loss": [12.0, 25.0, 80.0]})
    ep_aep = pd.DataFrame({"return_period_yr": [2.0, 10.0, 100.0], "loss": [8.0, 18.0, 60.0]})
    return ImpactResult(elt=elt, aal=aal, ep_oep=ep_oep, ep_aep=ep_aep, impact_obj=None)


def _check(report, name: str) -> dict:
    matches = [c for c in report.checks if c["name"] == name]
    assert len(matches) == 1
    return matches[0]


def test_all_pass_for_valid_result() -> None:
    report = run_validation(_valid_result())
    assert report.passed is True


def test_fails_on_empty_elt() -> None:
    r = _valid_result()
    r = ImpactResult(elt=r.elt.iloc[:0], aal=r.aal, ep_oep=r.ep_oep, ep_aep=r.ep_aep, impact_obj=None)
    report = run_validation(r)
    assert report.passed is False
    assert _check(report, "elt_nonempty")["passed"] is False


def test_fails_on_negative_loss() -> None:
    r = _valid_result()
    elt = r.elt.copy()
    elt.loc[0, "loss"] = -1.0
    report = run_validation(ImpactResult(elt=elt, aal=r.aal, ep_oep=r.ep_oep, ep_aep=r.ep_aep, impact_obj=None))
    assert report.passed is False
    assert _check(report, "losses_nonnegative")["passed"] is False


def test_fails_on_zero_aal() -> None:
    report = run_validation(_valid_result(aal=0.0))
    assert report.passed is False
    assert _check(report, "aal_positive")["passed"] is False


def test_fails_if_p100_less_than_aal() -> None:
    r = _valid_result(aal=100.0)
    report = run_validation(r)
    assert report.passed is False
    assert _check(report, "p100_gt_aal")["passed"] is False


def test_fails_if_oep_not_monotone() -> None:
    r = _valid_result()
    ep_oep = pd.DataFrame({"return_period_yr": [2.0, 10.0, 100.0], "loss": [12.0, 25.0, 20.0]})
    report = run_validation(ImpactResult(elt=r.elt, aal=r.aal, ep_oep=ep_oep, ep_aep=r.ep_aep, impact_obj=None))
    assert report.passed is False
    assert _check(report, "oep_monotone")["passed"] is False


def test_fails_if_aal_out_of_range() -> None:
    report = run_validation(_valid_result(aal=1e9), expected_aal_range=(0.0, 1e6))
    assert report.passed is False
    assert _check(report, "aal_in_range")["passed"] is False


def test_range_not_given_skips_check() -> None:
    report = run_validation(_valid_result(), expected_aal_range=None)
    assert all(c["name"] != "aal_in_range" for c in report.checks)


def test_report_structure() -> None:
    report = run_validation(_valid_result())
    for c in report.checks:
        assert set(c.keys()) == {"name", "passed", "detail"}


def test_report_passed_is_conjunction() -> None:
    ok = run_validation(_valid_result())
    assert ok.passed is True
    bad = run_validation(_valid_result(aal=0.0))
    assert bad.passed is False

