"""Static water sets and the reanalysis elevation guard (H01).

Implements the "Static water definition" source-support rows and membership
rule 2 of the H01 execution manifest (docs/GF4_DP_01_EXECUTION_MANIFEST.md,
section 3; recorded 2026-10-03): OISST water is any cell whose ``sst`` is
defined on at least one study-period day; ERA5 water is ``land_sea_mask`` <
0.5 and MERRA-2 water is ``FROCEAN`` >= 0.5, each also requiring surface
height (geopotential / g0) <= 1000 m. Missing or non-finite inputs are never
water. Masks keep the provider-native [lat, lon] order.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

from scripts._config import STANDARD_GRAVITY_M_S2
from scripts.h01 import config

FloatArray = NDArray[np.float64]
BoolArray = NDArray[np.bool_]


def _field(values: ArrayLike) -> FloatArray:
    """Float64 array with masked entries as NaN (plain arrays pass through, unmodified)."""
    return np.asarray(np.ma.filled(np.ma.asarray(values, dtype=np.float64), np.nan))


def _field_pair(
    first: ArrayLike, second: ArrayLike, names: tuple[str, str]
) -> tuple[FloatArray, FloatArray]:
    a = _field(first)
    b = _field(second)
    if a.ndim != 2 or a.shape != b.shape:
        raise ValueError(f"{names[0]} and {names[1]} must be 2-D arrays of the same shape")
    return a, b


def surface_height_m(geopotential_m2_s2: ArrayLike) -> FloatArray:
    """Surface height (m) = surface geopotential / g0 (rule 2)."""
    return _field(geopotential_m2_s2) / STANDARD_GRAVITY_M_S2


def oisst_water_mask(sst_defined_any_day: ArrayLike) -> BoolArray:
    """OISST static water set: ``sst`` finite on at least one study-period day.

    Takes the per-cell "defined on any day" flags (2-D boolean) and returns a
    copy; masked flags are not water. Build the flags while streaming days with
    :class:`OisstWaterAccumulator`.
    """
    defined = np.asarray(np.ma.filled(sst_defined_any_day, False))
    if defined.dtype != np.bool_ or defined.ndim != 2:
        raise ValueError("sst_defined_any_day must be a 2-D boolean array")
    return defined.copy()


class OisstWaterAccumulator:
    """Streams daily OISST ``sst`` fields into the static water set (logical OR).

    The caller feeds every day of 1982-01-01 -- 2024-12-31; ``n_days`` is kept
    so the support record can confirm the count.
    """

    def __init__(self, shape: tuple[int, int]) -> None:
        dims = tuple(int(n) for n in shape)
        if len(dims) != 2 or min(dims) < 1:
            raise ValueError(f"shape must be two positive dimensions, got {shape}")
        self._defined = np.zeros(dims, dtype=np.bool_)
        self._n_days = 0

    @property
    def n_days(self) -> int:
        """Number of daily fields added so far."""
        return self._n_days

    def add_day(self, sst: ArrayLike) -> None:
        """OR one day's finite-``sst`` flags into the mask; NaN/masked is undefined."""
        values = _field(sst)
        if values.shape != self._defined.shape:
            raise ValueError(f"sst shape {values.shape} != accumulator shape {self._defined.shape}")
        self._defined |= np.isfinite(values)
        self._n_days += 1

    def mask(self) -> BoolArray:
        """The water mask so far: True where ``sst`` was finite on any added day."""
        if self._n_days == 0:
            raise ValueError("no daily sst fields were added")
        return oisst_water_mask(self._defined)


def era5_water_mask(land_sea_mask: ArrayLike, geopotential_m2_s2: ArrayLike) -> BoolArray:
    """ERA5 static water set: ``land_sea_mask`` < 0.5 and height <= 1000 m (rule 2)."""
    lsm, z = _field_pair(land_sea_mask, geopotential_m2_s2, ("land_sea_mask", "geopotential"))
    height = surface_height_m(z)
    return np.asarray(
        np.isfinite(lsm)
        & np.isfinite(height)
        & (lsm < config.ERA5_WATER_LAND_SEA_MASK_BELOW)
        & (height <= config.ELEVATION_GUARD_M)
    )


def merra2_water_mask(frocean: ArrayLike, phis_m2_s2: ArrayLike) -> BoolArray:
    """MERRA-2 static water set: ``FROCEAN`` >= 0.5 and height <= 1000 m (rule 2)."""
    fro, phis = _field_pair(frocean, phis_m2_s2, ("frocean", "phis"))
    height = surface_height_m(phis)
    return np.asarray(
        np.isfinite(fro)
        & np.isfinite(height)
        & (fro >= config.MERRA2_WATER_FROCEAN_AT_LEAST)
        & (height <= config.ELEVATION_GUARD_M)
    )
