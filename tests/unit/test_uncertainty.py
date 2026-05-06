from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from gucm.uncertainty import (
    UnsequaDeps,
    build_uncertainty_samples_table,
    run_tc_uncertainty_unsequa,
    sampling_and_sensitivity_methods,
    summarize_uncertainty_table,
    top_uncertainty_drivers,
    write_uncertainty_bundle,
)


class _FakeUncOut:
    def __init__(self) -> None:
        self.ranking: pd.DataFrame | None = None

    def get_samples_df(self) -> pd.DataFrame:
        return pd.DataFrame(
            {
                "portfolio_value_scale": [0.95, 1.0, 1.05],
                "v_half": [55.0, 59.6, 65.0],
            }
        )

    def get_uncertainty(self) -> pd.DataFrame:
        return pd.DataFrame(
            {
                "aai_agg": [1e6, 1.5e6, 2e6],
                "rp100": [4e6, 5e6, 6e6],
            }
        )

    def get_largest_si(self) -> pd.DataFrame | None:
        return self.ranking


class _FakeCalcImpact:
    instances: list[Any] = []

    def __init__(self, exp_iv: object, impf_iv: object, hazard: object) -> None:
        self.exp_iv = exp_iv
        self.impf_iv = impf_iv
        self.hazard = hazard
        self.last: dict[str, Any] = {}
        _FakeCalcImpact.instances.append(self)

    def make_sample(self, N: int, sampling_method: str, sampling_kwargs: dict | None = None) -> _FakeUncOut:
        self.last.update(
            {"N": N, "sampling_method": sampling_method, "sampling_kwargs": sampling_kwargs},
        )
        return _FakeUncOut()

    def uncertainty(self, unc_out: _FakeUncOut, rp: list[int] | None = None) -> _FakeUncOut:
        self.last["rp"] = rp
        return unc_out

    def sensitivity(self, unc_out: _FakeUncOut, sensitivity_method: str | None = None) -> _FakeUncOut:
        self.last["sensitivity_method"] = sensitivity_method
        unc_out.ranking = pd.DataFrame(
            [
                {"metric": "aai_agg", "param": "v_half", "param2": None, "si": 0.8},
                {"metric": "aai_agg", "param": "portfolio_value_scale", "param2": None, "si": 0.15},
            ]
        )
        return unc_out


class _FakeInputVar:
    instances: list[tuple[object, dict]] = []

    def __init__(self, func: object, distr: dict) -> None:
        _FakeInputVar.instances.append((func, distr))


def test_sampling_and_sensitivity_methods_threshold() -> None:
    assert sampling_and_sensitivity_methods(199) == ("morris", "morris")
    assert sampling_and_sensitivity_methods(200) == ("saltelli", "sobol")


def test_build_uncertainty_samples_table_merges_columns() -> None:
    out = _FakeUncOut()
    merged = build_uncertainty_samples_table(out)
    assert list(merged.columns) == ["portfolio_value_scale", "v_half", "aai_agg", "rp100"]
    assert len(merged) == 3


def test_build_uncertainty_samples_table_length_mismatch() -> None:
    class Bad:
        def get_samples_df(self) -> pd.DataFrame:
            return pd.DataFrame({"a": [1]})

        def get_uncertainty(self) -> pd.DataFrame:
            return pd.DataFrame({"aai_agg": [1, 2]})

    with pytest.raises(ValueError, match="Sample count mismatch"):
        build_uncertainty_samples_table(Bad())


def test_summarize_uncertainty_table() -> None:
    df = pd.DataFrame({"aai_agg": [1.0, 2.0, 3.0, 4.0, 5.0], "rp100": [10.0, 11.0, 12.0, 13.0, 14.0]})
    s = summarize_uncertainty_table(df, return_periods=(100.0,))
    assert s["aal_mean"] == 3.0
    assert s["aal_p05"] == pytest.approx(1.2)
    assert s["aal_p95"] == pytest.approx(4.8)
    assert s["oep_loss_rp100_mean"] == 12.0


def test_top_uncertainty_drivers_orders_by_si() -> None:
    df = pd.DataFrame(
        [
            {"metric": "aai_agg", "param": "a", "si": 0.1},
            {"metric": "aai_agg", "param": "b", "si": 0.9},
            {"metric": "freq_curve", "param": "c", "si": 1.0},
        ]
    )
    top = top_uncertainty_drivers(df)
    assert top[0]["param"] == "b"


def test_run_tc_uncertainty_unsequa_with_injected_deps() -> None:
    _FakeInputVar.instances.clear()
    _FakeCalcImpact.instances.clear()
    deps = UnsequaDeps(calc_impact_cls=_FakeCalcImpact, input_var_cls=_FakeInputVar)

    class _Exp:
        def __init__(self) -> None:
            self.gdf = pd.DataFrame({"value": [100.0]})

        def copy(self) -> _Exp:
            out = _Exp()
            out.gdf = self.gdf.copy()
            return out

    class _Haz:
        pass

    result = run_tc_uncertainty_unsequa(
        _Exp(),
        _Haz(),
        region="NA",
        n_samples=50,
        seed=7,
        portfolio_scale_bounds=(0.9, 1.1),
        v_half_relative_std=0.05,
        return_periods=(100.0,),
        deps=deps,
    )

    calc = _FakeCalcImpact.instances[-1]
    assert calc.last["N"] == 50
    assert calc.last["sampling_method"] == "morris"
    assert calc.last["rp"] == [100]
    assert calc.last["sensitivity_method"] == "morris"
    assert len(result.samples_table) == 3
    assert result.summary["aal_mean"] == 1.5e6
    assert result.sensitivity_ranking is not None
    assert len(_FakeInputVar.instances) == 2


def test_write_uncertainty_bundle_writes_files(tmp_path: Path) -> None:
    _FakeInputVar.instances.clear()
    _FakeCalcImpact.instances.clear()

    class _Exp:
        def __init__(self) -> None:
            self.gdf = pd.DataFrame({"value": [1.0]})

        def copy(self) -> _Exp:
            out = _Exp()
            out.gdf = self.gdf.copy()
            return out

    result = run_tc_uncertainty_unsequa(
        _Exp(),
        object(),
        region="NA",
        n_samples=10,
        return_periods=(100.0,),
        deps=UnsequaDeps(calc_impact_cls=_FakeCalcImpact, input_var_cls=_FakeInputVar),
    )
    out = tmp_path / "unc"
    write_uncertainty_bundle(result, out)
    assert (out / "uncertainty_samples.parquet").exists()
    assert (out / "sensitivity_indices.json").exists()
    assert (out / "uncertainty_report.md").exists()


def test_portfolio_bounds_validation() -> None:
    class _E:
        def __init__(self) -> None:
            self.gdf = pd.DataFrame({"value": [1.0]})

        def copy(self) -> _E:
            out = _E()
            out.gdf = self.gdf.copy()
            return out

    _FakeInputVar.instances.clear()
    _FakeCalcImpact.instances.clear()
    deps = UnsequaDeps(calc_impact_cls=_FakeCalcImpact, input_var_cls=_FakeInputVar)
    with pytest.raises(ValueError, match="portfolio_scale_bounds"):
        run_tc_uncertainty_unsequa(
            _E(),
            object(),
            region="NA",
            n_samples=10,
            portfolio_scale_bounds=(1.1, 0.9),
            deps=deps,
        )
