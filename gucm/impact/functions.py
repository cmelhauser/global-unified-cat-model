from __future__ import annotations

import numpy as np

# Regional sigmoid parameters (v_half m/s, scale) — see docs/Scripts_Plan.md / Eberenz et al. (2021).
_REGION_CALIBRATION: dict[str, tuple[float, float]] = {
    "global": (74.7, 0.14),
    "NA": (59.6, 0.11),
    "WP": (84.5, 0.21),
    "EP": (74.7, 0.14),
    "NI": (74.7, 0.14),
    "SI": (74.7, 0.14),
    "SP": (74.7, 0.14),
    "SA": (74.7, 0.14),
}


def list_available_regions() -> list[str]:
    return sorted(_REGION_CALIBRATION.keys())


def tc_sigmoid_params(region: str) -> tuple[float, float]:
    """Return calibrated ``(v_half, scale)`` wind-speed sigmoid parameters for ``region`` (m/s, unitless)."""
    raw = region.strip()
    key = "global" if raw.lower() == "global" else raw.upper()
    if key not in _REGION_CALIBRATION:
        raise ValueError(f"Unknown TC impact region {region!r}. Choose from {list_available_regions()}.")
    return _REGION_CALIBRATION[key]


def _mdr_sigmoid(intensity_ms: np.ndarray, v_half: float, scale: float) -> np.ndarray:
    v = np.asarray(intensity_ms, dtype=float)
    mdr = np.zeros_like(v)
    pos = v > 0
    mdr[pos] = 1.0 / (1.0 + (v_half / v[pos]) ** scale)
    return np.clip(mdr, 0.0, 1.0)


def tc_impact_funcset(
    *,
    region: str = "global",
    impf_id: int = 1,
    v_half: float | None = None,
    scale: float | None = None,
):
    """
    Build a CLIMADA `ImpactFuncSet` with one TC mean-damage curve.

    Uses a simple sigmoid MDR in wind speed (m/s); parameters follow
    `docs/Scripts_Plan.md`. Unknown regions fall back to ``global``.

    If ``v_half`` or ``scale`` are provided, they override the regional calibration
    for those components only (used for uncertainty perturbations).
    """
    try:
        from climada.entity import ImpactFunc, ImpactFuncSet
    except ImportError as e:
        raise RuntimeError(
            "CLIMADA extras are not installed. Install with: pip install -e '.[climada]'"
        ) from e

    v_half_eff, scale_eff = tc_sigmoid_params(region)
    if v_half is not None:
        v_half_eff = float(v_half)
    if scale is not None:
        scale_eff = float(scale)
    intensity = np.linspace(0, 120, 13)
    mdr = _mdr_sigmoid(intensity, v_half_eff, scale_eff)
    paa = np.ones_like(mdr)

    impf = ImpactFunc()
    impf.haz_type = "TC"
    impf.id = impf_id
    impf.intensity_unit = "m/s"
    impf.intensity = intensity
    impf.mdd = mdr
    impf.paa = paa

    impf_set = ImpactFuncSet([impf])
    impf_set.check()
    return impf_set
