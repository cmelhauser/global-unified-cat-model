from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

import numpy as np
import pandas as pd

from gucm.config import GLOBAL_SEED


def _event_years(hazard) -> np.ndarray:
    """Best-effort calendar year per hazard event for ELT reporting."""
    raw = np.asarray(hazard.date).ravel()
    years = []
    for x in raw:
        try:
            dt = pd.to_datetime(x, errors="raise")
            years.append(int(dt.year))
        except Exception:
            try:
                years.append(datetime.fromordinal(int(x)).year)
            except (TypeError, ValueError):
                years.append(0)
    return np.array(years, dtype=int)


def _event_frequencies(hazard, n_events: int) -> np.ndarray:
    freq = np.asarray(hazard.frequency, dtype=float)
    if freq.size == n_events:
        return freq.ravel()
    if freq.ndim == 2 and freq.shape[0] == n_events:
        return np.nanmean(freq, axis=1)
    raise ValueError(
        "Could not align hazard.frequency with event losses; "
        f"got shape {getattr(freq, 'shape', None)} for {n_events} events."
    )


def _aep_quantile_curve(annual_losses: np.ndarray, return_periods: np.ndarray) -> pd.DataFrame:
    """Empirical AEP losses from a vector of simulated annual losses."""
    annual_losses = np.asarray(annual_losses, dtype=float)
    losses = []
    for rp in return_periods:
        if rp <= 1:
            losses.append(float(np.nanmax(annual_losses)))
        else:
            q = 1.0 - 1.0 / float(rp)
            losses.append(float(np.quantile(annual_losses, q)))
    return pd.DataFrame({"return_period_yr": return_periods, "loss": losses})


def _simulate_annual_losses(
    at_event: np.ndarray,
    frequency: np.ndarray,
    *,
    n_years: int,
    seed: int,
) -> np.ndarray:
    """Compound Poisson aggregate: each year, Poisson(total rate) events, iid event type ~ f/sum(f)."""
    loss = np.asarray(at_event, dtype=float).ravel()
    freq = np.asarray(frequency, dtype=float).ravel()
    if loss.shape != freq.shape:
        raise ValueError("at_event and frequency must have the same length.")
    total_rate = float(np.nansum(freq))
    rng = np.random.default_rng(seed)
    if total_rate <= 0 or not np.isfinite(total_rate):
        return np.zeros(n_years, dtype=float)
    p = freq / total_rate
    p = np.nan_to_num(p, nan=0.0)
    s = p.sum()
    if s <= 0:
        return np.zeros(n_years, dtype=float)
    p = p / s
    out = np.empty(n_years, dtype=float)
    n_ev = len(loss)
    for t in range(n_years):
        n = rng.poisson(total_rate)
        if n <= 0:
            out[t] = 0.0
        else:
            idx = rng.choice(n_ev, size=n, p=p)
            out[t] = float(loss[idx].sum())
    return out


@dataclass
class ImpactResult:
    elt: pd.DataFrame
    aal: float
    ep_oep: pd.DataFrame
    ep_aep: pd.DataFrame
    impact_obj: Any


def compute_impact(
    exposures,
    hazard,
    impf_set,
    *,
    save_mat: bool = False,
    aep_years: int = 20_000,
    aep_return_periods: np.ndarray | None = None,
    seed: int = GLOBAL_SEED,
) -> ImpactResult:
    """Run CLIMADA impact and package ELT + OEP + a simulation-based AEP curve."""
    try:
        from climada.engine.impact_calc import ImpactCalc
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    impact = ImpactCalc(exposures, impf_set, hazard).impact(save_mat=save_mat)

    at_event = np.asarray(impact.at_event).ravel()
    years = _event_years(hazard)
    eid = np.asarray(hazard.event_id).ravel()
    ename = np.asarray(hazard.event_name).ravel()
    n_ev = int(min(at_event.size, eid.size, ename.size, years.size))
    at_event = at_event[:n_ev]
    total_value = float(exposures.gdf["value"].sum())
    if total_value <= 0:
        raise ValueError("Portfolio exposure value sum must be > 0.")

    elt = pd.DataFrame(
        {
            "event_id": eid[:n_ev],
            "event_name": ename[:n_ev],
            "year": years[:n_ev],
            "loss": at_event,
            "loss_ratio": at_event / total_value,
        }
    )

    aal = float(impact.aai_agg)

    freq_curve = impact.calc_freq_curve()
    rp = getattr(freq_curve, "return_per", None)
    if rp is None:
        rp = getattr(freq_curve, "return_periods", None)
    im = getattr(freq_curve, "impact", None)
    if im is None:
        im = getattr(freq_curve, "impacts", None)
    if rp is None or im is None:
        raise RuntimeError("Unsupported calc_freq_curve() result; check CLIMADA version.")
    ep_oep = pd.DataFrame(
        {
            "return_period_yr": np.asarray(rp, dtype=float),
            "loss": np.asarray(im, dtype=float),
        }
    ).sort_values("return_period_yr", kind="mergesort")

    if aep_return_periods is None:
        aep_return_periods = np.array([2.0, 5.0, 10.0, 25.0, 50.0, 100.0, 250.0, 500.0, 1000.0])
    ann = _simulate_annual_losses(
        at_event,
        _event_frequencies(hazard, n_ev),
        n_years=aep_years,
        seed=seed,
    )
    ep_aep = _aep_quantile_curve(ann, np.asarray(aep_return_periods, dtype=float))

    return ImpactResult(
        elt=elt,
        aal=aal,
        ep_oep=ep_oep.reset_index(drop=True),
        ep_aep=ep_aep,
        impact_obj=impact,
    )
