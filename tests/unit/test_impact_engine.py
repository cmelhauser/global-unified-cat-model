from __future__ import annotations

import importlib.util
from unittest.mock import MagicMock, patch

import numpy as np
import pandas as pd
import pytest

from gucm.impact.engine import compute_impact

_SKIP_CLIMADA = importlib.util.find_spec("climada") is None


def _fake_hazard(n_events: int = 3) -> MagicMock:
    h = MagicMock()
    h.event_id = np.arange(1, n_events + 1)
    h.event_name = np.array([f"e{i}" for i in range(n_events)])
    h.date = np.array([700000 + i for i in range(n_events)])
    h.frequency = np.full(n_events, 1.0 / n_events)
    return h


def _fake_exposures(total_value: float = 100.0) -> MagicMock:
    exp = MagicMock()
    exp.gdf = pd.DataFrame({"value": [total_value]})
    return exp


@pytest.mark.skipif(_SKIP_CLIMADA, reason="climada optional extra not installed")
def test_compute_impact_calls_impact_calc() -> None:
    h = _fake_hazard()
    exp = _fake_exposures()
    impf = MagicMock()

    mock_impact = MagicMock()
    mock_impact.at_event = np.array([1.0, 2.0, 3.0])
    mock_impact.aai_agg = 6.0
    fc = MagicMock()
    fc.return_per = np.array([2.0, 10.0, 100.0])
    fc.impact = np.array([5.0, 15.0, 40.0])
    mock_impact.calc_freq_curve.return_value = fc

    mock_calc_instance = MagicMock()
    mock_calc_instance.impact.return_value = mock_impact

    with patch("climada.engine.impact_calc.ImpactCalc") as mock_ic:
        mock_ic.return_value = mock_calc_instance
        r = compute_impact(exp, h, impf, save_mat=False, aep_years=100, seed=42)

        mock_ic.assert_called_once_with(exp, impf, h)
        mock_calc_instance.impact.assert_called_once_with(save_mat=False)

    assert list(r.elt.columns) == ["event_id", "event_name", "year", "loss", "loss_ratio"]
    assert (r.elt["loss"] >= 0).all()
    assert (r.elt["loss_ratio"] >= 0).all() and (r.elt["loss_ratio"] <= 1).all()
    assert isinstance(r.aal, float) and r.aal >= 0
    assert r.ep_oep["return_period_yr"].is_monotonic_increasing
    assert r.ep_aep["return_period_yr"].is_monotonic_increasing
    assert (r.ep_oep["loss"].diff().dropna() >= -1e-9).all()
    assert r.impact_obj.imp_mat is None


@pytest.mark.skipif(_SKIP_CLIMADA, reason="climada optional extra not installed")
def test_compute_impact_save_mat_true() -> None:
    h = _fake_hazard()
    exp = _fake_exposures()
    impf = MagicMock()

    mock_impact = MagicMock()
    mock_impact.at_event = np.array([1.0, 2.0, 3.0])
    mock_impact.aai_agg = 6.0
    mock_impact.imp_mat = np.ones((3, 1))
    fc = MagicMock()
    fc.return_per = np.array([10.0])
    fc.impact = np.array([10.0])
    mock_impact.calc_freq_curve.return_value = fc

    with patch("climada.engine.impact_calc.ImpactCalc") as mock_ic:
        mock_ic.return_value.impact.return_value = mock_impact
        r = compute_impact(exp, h, impf, save_mat=True, aep_years=50, seed=1)
        assert r.impact_obj.imp_mat is not None


@pytest.mark.skipif(_SKIP_CLIMADA, reason="climada optional extra not installed")
def test_compute_impact_zero_portfolio_raises() -> None:
    h = _fake_hazard()
    exp = _fake_exposures(total_value=0.0)
    impf = MagicMock()
    mock_impact = MagicMock()
    mock_impact.at_event = np.array([1.0])
    mock_impact.aai_agg = 0.0
    fc = MagicMock()
    fc.return_per = np.array([10.0])
    fc.impact = np.array([1.0])
    mock_impact.calc_freq_curve.return_value = fc
    with patch("climada.engine.impact_calc.ImpactCalc") as mock_ic:
        mock_ic.return_value.impact.return_value = mock_impact
        with pytest.raises(ValueError, match="Portfolio exposure value sum"):
            compute_impact(exp, h, impf, aep_years=10, seed=1)
