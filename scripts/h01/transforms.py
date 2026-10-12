"""H01 Stage A transforms: OISST daily-to-monthly, shear, basin summary, series transforms.

Implements the owner-confirmed transform identifiers ``H01-T-OISST-D2M-v1``
(with `D1` and `D-e1`) and ``H01-T-SHEAR-v1``, the area-weighted basin-month
summary with its coverage denominator (membership rule 6), the R4 rule 3 month
abstention, and the development-only series transform family mapped by R4
(raw, season-adjusted, detrended). Missing values are ``NaN``; nothing is
filled, interpolated, or regridded. Masked-array inputs are read with their
masked cells as ``NaN``.
"""

from __future__ import annotations

import math
import numbers
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
from typing import TypeAlias

import numpy as np
import numpy.typing as npt

from scripts.h01 import config
from scripts.h01.temporal import (
    Month,
    Window,
    check_month,
    check_window,
    days_in_month,
    in_window,
    months_between,
)

FloatArray: TypeAlias = npt.NDArray[np.float64]
IntArray: TypeAlias = npt.NDArray[np.integer]
BoolArray: TypeAlias = npt.NDArray[np.bool_]

_RAW, _SEASON_ADJUSTED, _DETRENDED = config.SERIES_TRANSFORMS

# Excluded-support reasons of an invalid cell-month (membership rule 6; the ledger
# coverage-diagnostic row). They are not exclusive: one cell-month can carry several.
EXCLUDED_D1_ICE = "D1 ice"
EXCLUDED_SST_MISSING = "sst missing on a day"
EXCLUDED_INCOMPLETE_MONTH = "incomplete month"
EXCLUDED_WIND_MISSING = "wind missing or fill value"
OISST_EXCLUSION_REASONS: tuple[str, ...] = (
    EXCLUDED_D1_ICE,
    EXCLUDED_SST_MISSING,
    EXCLUDED_INCOMPLETE_MONTH,
)


def _float_array(values: npt.ArrayLike, name: str) -> FloatArray:
    """Return real-valued ``values`` as float64 with any masked cells as ``NaN``."""
    try:
        array = np.ma.asarray(values)
    except (TypeError, ValueError):
        raise ValueError(f"{name} is not a numeric array") from None
    # Strings, booleans, and objects are never parsed or coerced into numbers.
    if array.dtype.kind not in "iuf":
        raise ValueError(f"{name} must hold real numbers; got dtype {array.dtype}")
    return np.asarray(np.ma.filled(array.astype(np.float64, copy=False), np.nan), dtype=np.float64)


def _is_int(value: object) -> bool:
    return isinstance(value, numbers.Integral) and not isinstance(value, bool)


def _real(value: object, what: str) -> float:
    """Return a real number (NaN and infinities included) as a float; reject str and bool."""
    if isinstance(value, bool) or not isinstance(value, numbers.Real):
        raise ValueError(f"{what} is not a real number: {value!r}")
    return float(value)


def _value_or_nan(value: object, what: str) -> float:
    """Return a finite value or NaN, the only missing marker; reject infinities."""
    number = _real(value, what)
    if math.isinf(number):
        raise ValueError(f"{what} is infinite; a missing value must be NaN")
    return number


class OisstMonthAccumulator:
    """Streaming ``H01-T-OISST-D2M-v1`` aggregation of one UTC calendar month.

    Keeps only per-cell running sums, finite-day counts, and an any-day ice
    flag, plus the number of days added and the last day number; no daily
    field is stored. Days must be added once each in ascending calendar order,
    so the float64 summation order, and with it every output bit, is fixed by
    the calendar rather than by the caller (hard rule 6).
    """

    __slots__ = (
        "_days_added",
        "_err_count",
        "_err_sum",
        "_ice",
        "_last_day",
        "_sst_count",
        "_sst_sum",
        "month",
        "shape",
    )

    def __init__(self, month: Month, shape: tuple[int, int]) -> None:
        self.month = check_month(month)
        try:
            nlat, nlon = shape
        except (TypeError, ValueError):
            raise ValueError(f"shape must be a (nlat, nlon) pair: {shape!r}") from None
        if not (_is_int(nlat) and _is_int(nlon)) or nlat < 1 or nlon < 1:
            raise ValueError(f"invalid grid shape: {shape!r}")
        self.shape = (int(nlat), int(nlon))
        self._days_added = 0
        self._last_day = 0  # day of month of the last day added; 0 before any
        self._sst_sum = np.zeros(self.shape)
        self._err_sum = np.zeros(self.shape)
        self._sst_count = np.zeros(self.shape, dtype=np.int16)
        self._err_count = np.zeros(self.shape, dtype=np.int16)
        self._ice = np.zeros(self.shape, dtype=bool)

    @property
    def days_added(self) -> int:
        """Number of distinct days added so far."""
        return self._days_added

    def add_day(
        self, day: date, sst: npt.ArrayLike, err: npt.ArrayLike, ice: npt.ArrayLike
    ) -> None:
        """Add the next daily analysis; reject a day outside the month, repeated, or early."""
        if not isinstance(day, date):
            raise ValueError(f"day must be a datetime.date: {day!r}")
        if (day.year, day.month) != self.month:
            raise ValueError(f"{day.isoformat()} lies outside month {self.month}")
        if day.day == self._last_day:
            raise ValueError(f"duplicate day {day.isoformat()}")
        if day.day < self._last_day:
            raise ValueError(
                f"{day.isoformat()} comes before day {self._last_day}, already added; "
                "days must be added in ascending calendar order"
            )
        named = (("sst", sst), ("err", err), ("ice", ice))
        fields = [_float_array(values, name) for name, values in named]
        for (name, _), field in zip(named, fields):
            if field.shape != self.shape:
                raise ValueError(f"{name} has shape {field.shape}; expected {self.shape}")
        sst_day, err_day, ice_day = fields
        sst_ok = np.isfinite(sst_day)
        err_ok = np.isfinite(err_day)
        # Non-finite days add nothing to the sums; the counts gate validity, so a
        # cell with any non-finite day is NaN at finalize and never zero-filled.
        self._sst_sum += np.where(sst_ok, sst_day, 0.0)
        self._err_sum += np.where(err_ok, err_day, 0.0)
        self._sst_count += sst_ok
        self._err_count += err_ok
        self._ice |= np.isfinite(ice_day) & (ice_day > 0)  # D1: any ice on any day
        self._days_added += 1
        self._last_day = day.day

    def finalize(self) -> tuple[FloatArray, FloatArray]:
        """Return ``(sst_mean, err_mean)`` for the month (``H01-T-OISST-D2M-v1``).

        A cell-month is valid only if every calendar day was added, ``sst`` is
        finite on every day, and no day shows ice (`D1`); otherwise it is NaN.
        ``err_mean`` (`D-e1`, diagnostic only) is also NaN wherever any daily
        ``err`` is non-finite. An incomplete month is NaN everywhere.
        """
        n_days = days_in_month(self.month)
        if self._days_added < n_days:
            return np.full(self.shape, np.nan), np.full(self.shape, np.nan)
        valid = (self._sst_count == n_days) & ~self._ice
        sst_mean = np.where(valid, self._sst_sum / n_days, np.nan)
        err_valid = valid & (self._err_count == n_days)
        err_mean = np.where(err_valid, self._err_sum / n_days, np.nan)
        return sst_mean, err_mean

    def exclusions(self) -> tuple[tuple[str, BoolArray], ...]:
        """Return why each cell-month is invalid, per :data:`OISST_EXCLUSION_REASONS`.

        One mask per reason (membership rule 6): any ice on any added day
        (`D1`), ``sst`` non-finite on an added day, and an incomplete month
        (every cell, when fewer days than the month has were added). The
        reasons are not exclusive; their union is exactly the set of cells that
        :meth:`finalize` leaves NaN in ``sst_mean``.
        """
        incomplete = self._days_added < days_in_month(self.month)
        return (
            (EXCLUDED_D1_ICE, self._ice.copy()),
            (EXCLUDED_SST_MISSING, self._sst_count < self._days_added),
            (EXCLUDED_INCOMPLETE_MONTH, np.full(self.shape, incomplete)),
        )


def shear(
    u200: npt.ArrayLike, u850: npt.ArrayLike, v200: npt.ArrayLike, v850: npt.ArrayLike
) -> tuple[FloatArray, FloatArray, FloatArray]:
    """Return ``(du, dv, magnitude)`` per native cell-month (``H01-T-SHEAR-v1``).

    ΔU = U200 − U850, ΔV = V200 − V850, and |Δ| = √(ΔU² + ΔV²). A cell-month
    is invalid, and all three outputs NaN, if either level of either component
    is missing or non-finite (:data:`EXCLUDED_WIND_MISSING`; the readers give a
    fill value as NaN). No interpolation or level substitution.
    """
    named = (("u200", u200), ("u850", u850), ("v200", v200), ("v850", v850))
    fields = [_float_array(values, name) for name, values in named]
    shape = fields[0].shape
    if any(field.shape != shape for field in fields):
        raise ValueError(f"wind fields differ in shape: {[f.shape for f in fields]}")
    u_top, u_low, v_top, v_low = fields
    valid = np.isfinite(u_top) & np.isfinite(u_low) & np.isfinite(v_top) & np.isfinite(v_low)
    du = np.full(shape, np.nan)
    dv = np.full(shape, np.nan)
    magnitude = np.full(shape, np.nan)
    np.subtract(u_top, u_low, out=du, where=valid)
    np.subtract(v_top, v_low, out=dv, where=valid)
    np.hypot(du, dv, out=magnitude, where=valid)
    return du, dv, magnitude


def _check_weights(
    weights: tuple[npt.ArrayLike, npt.ArrayLike, npt.ArrayLike], shape: tuple[int, ...]
) -> tuple[IntArray, IntArray, FloatArray]:
    try:
        rows_in, cols_in, weights_in = weights
    except (TypeError, ValueError):
        raise ValueError("weights must be a (rows, cols, weights_m2) triple") from None
    rows, cols = np.asarray(rows_in), np.asarray(cols_in)
    area = _float_array(weights_in, "weights_m2")
    if rows.ndim != 1 or rows.shape != cols.shape or rows.shape != area.shape or not rows.size:
        raise ValueError("rows, cols, and weights_m2 must be non-empty 1-D arrays of one length")
    if not (np.issubdtype(rows.dtype, np.integer) and np.issubdtype(cols.dtype, np.integer)):
        raise ValueError("rows and cols must be integer arrays")
    nlat, nlon = shape
    if rows.min() < 0 or rows.max() >= nlat or cols.min() < 0 or cols.max() >= nlon:
        raise ValueError(f"weight indices fall outside the field of shape {shape}")
    flat = rows.astype(np.int64) * nlon + cols.astype(np.int64)
    if np.unique(flat).size != flat.size:
        raise ValueError("weights list a cell more than once")
    if not np.all(np.isfinite(area) & (area > 0)):
        raise ValueError("weights_m2 must be finite and positive")
    return rows, cols, area


def basin_month_mean(
    field: npt.ArrayLike, weights: tuple[npt.ArrayLike, npt.ArrayLike, npt.ArrayLike]
) -> tuple[float, float]:
    """Return the area-weighted basin-month ``(mean, coverage)`` (membership rule 6).

    ``weights`` is the sparse static water set ``(rows, cols, weights_m2)``.
    ``coverage`` is the summed weight of finite cells over the summed weight of
    all listed cells; invalid cells stay in the denominator and leave the
    numerator, never zero-filled. ``mean`` is the weighted mean over finite
    cells, NaN if there are none.
    """
    values = _float_array(field, "field")
    if values.ndim != 2:
        raise ValueError(f"field must be 2-D [lat, lon]; got shape {values.shape}")
    rows, cols, area = _check_weights(weights, values.shape)
    sample = values[rows, cols]
    finite = np.isfinite(sample)
    coverage = float(area[finite].sum() / area.sum())
    if not finite.any():
        return math.nan, coverage
    mean = float(np.sum(area[finite] * sample[finite]) / area[finite].sum())
    return mean, coverage


def coverage_supported(coverage: float) -> bool:
    """Return whether a basin-month ``coverage`` meets ``COVERAGE_THRESHOLD`` (R4 rule 3).

    A month below the threshold is abstained.
    """
    value = _real(coverage, "coverage")
    if not 0.0 <= value <= 1.0:  # NaN fails this too
        raise ValueError(f"coverage must lie in [0, 1]: {coverage!r}")
    return value >= config.COVERAGE_THRESHOLD


def abstain_below_coverage(mean: float, coverage: float) -> float:
    """Return the basin-month ``mean``, or NaN when the month is abstained (R4 rule 3).

    Build the series given to `fit_series_transform` with this, so an
    abstained month never enters a development fit (the design lock fits on
    eligible development records only).
    """
    value = _value_or_nan(mean, "mean")
    return value if coverage_supported(coverage) else math.nan


@dataclass(frozen=True)
class SeriesTransform:
    """A development-fitted series transform (R4 mapping of the transform family).

    ``climatology`` holds the 12 calendar-month means (index 0 = January) for
    ``season-adjusted`` and ``detrended``; ``slope`` and ``intercept`` are the
    ``detrended`` OLS trend per month against months since ``STUDY_START``
    (1982-01). Fields a kind does not fit are ``None``. Construction validates
    every field and stores normalized copies (a tuple of floats, Python-int
    months), so the record stays hashable and equals its refit.
    """

    kind: str
    dev_window: Window
    climatology: tuple[float, ...] | None
    slope: float | None
    intercept: float | None

    def __post_init__(self) -> None:
        if not isinstance(self.kind, str) or self.kind not in config.SERIES_TRANSFORMS:
            raise ValueError(f"unknown series transform: {self.kind!r}")
        # object.__setattr__ is the frozen-dataclass idiom for storing a normalized field.
        object.__setattr__(self, "dev_window", check_window(self.dev_window))
        fitted = (self.climatology is not None, self.slope is not None, self.intercept is not None)
        expected = (self.kind != _RAW, self.kind == _DETRENDED, self.kind == _DETRENDED)
        if fitted != expected:
            raise ValueError(f"fitted fields do not match the {self.kind!r} transform")
        if self.climatology is not None:
            object.__setattr__(self, "climatology", _check_climatology(self.climatology))
        if self.slope is not None and self.intercept is not None:
            for name, value in (("slope", self.slope), ("intercept", self.intercept)):
                number = _real(value, name)
                if not math.isfinite(number):
                    raise ValueError(f"{name} must be finite: {value!r}")
                object.__setattr__(self, name, number)


def _check_climatology(climatology: tuple[float, ...]) -> tuple[float, ...]:
    """Return the 12 calendar-month means as floats; NaN marks a month with no fit."""
    try:
        values = tuple(climatology)
    except TypeError:
        raise ValueError(f"climatology must be a sequence: {climatology!r}") from None
    if len(values) != 12:
        raise ValueError("climatology must hold exactly 12 calendar-month values")
    return tuple(_value_or_nan(v, f"climatology[{i}]") for i, v in enumerate(values))


def _check_series(series: Mapping[Month, float]) -> dict[Month, float]:
    if not isinstance(series, Mapping):
        raise ValueError(f"series must be a mapping of month to value: {type(series).__name__}")
    checked: dict[Month, float] = {}
    for month, value in series.items():
        key = check_month(month)
        checked[key] = _value_or_nan(value, f"series value for {key}")
    return checked


def _mean(values: list[float]) -> float:
    if not values:
        return math.nan
    return math.fsum(values) / len(values)


def _time_index(month: Month) -> int:
    return months_between(config.STUDY_START, month)


def fit_series_transform(
    series: Mapping[Month, float], dev_window: Window, kind: str
) -> SeriesTransform:
    """Fit a series transform on the development window only (R4; design lock section 4).

    ``season-adjusted``: per calendar month, the mean of the finite development
    values (NaN if none). ``detrended``: that same climatology, then an OLS
    line through the finite season-adjusted development values against months
    since 1982-01 (at least two points); R4 maps it as "season-adjusted plus a
    development-fitted linear detrend". Its development residuals have zero
    mean and zero OLS slope. The month means, fitted first, absorb part of any
    trend: a planted slope ``b`` is recovered as ``b·W/(W+B)`` (``W``, ``B``:
    within- and between-calendar-month sums of squares of the time index), and
    a noise-free seasonal-plus-trend series keeps a small within-year sawtooth.
    ``raw``: identity. Values outside ``dev_window`` never enter the fit.
    ``series`` must hold NaN for every abstained month (R4 rule 3; see
    `abstain_below_coverage`); a value present is treated as eligible.
    """
    if not isinstance(kind, str) or kind not in config.SERIES_TRANSFORMS:
        raise ValueError(f"unknown series transform: {kind!r}")
    window = check_window(dev_window)
    values = _check_series(series)
    if kind == _RAW:
        return SeriesTransform(kind, window, None, None, None)
    development = sorted((m, v) for m, v in values.items() if in_window(m, window))
    climatology = tuple(
        _mean([v for m, v in development if m[1] == number and math.isfinite(v)])
        for number in range(1, 13)
    )
    if kind == _SEASON_ADJUSTED:
        return SeriesTransform(kind, window, climatology, None, None)
    adjusted = [(_time_index(m), v - climatology[m[1] - 1]) for m, v in development]
    points = [(t, a) for t, a in adjusted if math.isfinite(a)]
    if len(points) < 2:
        raise ValueError(f"detrending needs >= 2 finite development values; got {len(points)}")
    t_mean = math.fsum(t for t, _ in points) / len(points)
    a_mean = math.fsum(a for _, a in points) / len(points)
    sxx = math.fsum((t - t_mean) ** 2 for t, _ in points)
    sxy = math.fsum((t - t_mean) * (a - a_mean) for t, a in points)
    slope = sxy / sxx
    return SeriesTransform(kind, window, climatology, slope, a_mean - slope * t_mean)


def apply_series_transform(
    transform: SeriesTransform, series: Mapping[Month, float]
) -> dict[Month, float]:
    """Apply a frozen transform to every month (development and holdout); NaN stays NaN."""
    if not isinstance(transform, SeriesTransform):
        raise ValueError(f"transform must be a SeriesTransform: {transform!r}")
    values = _check_series(series)
    transformed: dict[Month, float] = {}
    for month in sorted(values):
        value = values[month]
        if transform.climatology is not None:
            value = value - transform.climatology[month[1] - 1]
        if transform.slope is not None and transform.intercept is not None:
            value = value - (transform.intercept + transform.slope * _time_index(month))
        transformed[month] = value
    return transformed
