"""Tests for the H01 Stage A transforms (synthetic fixtures only; no data access)."""

from __future__ import annotations

import dataclasses
import math
import random
from collections.abc import Callable
from datetime import date, datetime

import numpy as np
import numpy.typing as npt
import pytest

from scripts.h01 import config, temporal
from scripts.h01.temporal import Month
from scripts.h01.transforms import (
    OisstMonthAccumulator,
    SeriesTransform,
    apply_series_transform,
    basin_month_mean,
    fit_series_transform,
    shear,
)

SHAPE = (2, 3)
FEB_2023: Month = (2023, 2)
DayField = Callable[[int], npt.NDArray[np.float64]]


def _sst(day: int) -> npt.NDArray[np.float64]:
    # Dyadic values: every partial sum is exact, so results are order independent.
    return np.arange(6.0).reshape(SHAPE) + 20.0 + 0.25 * day


def _err(day: int) -> npt.NDArray[np.float64]:
    return np.full(SHAPE, 0.5) + 0.125 * (day % 4)


def _no_ice(day: int) -> npt.NDArray[np.float64]:
    return np.full(SHAPE, np.nan)


def _fill(
    acc: OisstMonthAccumulator,
    days: list[int] | None = None,
    sst: DayField = _sst,
    err: DayField = _err,
    ice: DayField = _no_ice,
) -> None:
    n_days = temporal.days_in_month(acc.month)
    for day in range(1, n_days + 1) if days is None else days:
        acc.add_day(date(acc.month[0], acc.month[1], day), sst(day), err(day), ice(day))


def _expected_mean(field: DayField, n_days: int) -> npt.NDArray[np.float64]:
    return np.mean(np.stack([field(d) for d in range(1, n_days + 1)]), axis=0)


# --- H01-T-OISST-D2M-v1 -------------------------------------------------------


def test_complete_month_is_the_arithmetic_daily_mean() -> None:
    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(acc)
    assert acc.days_added == 28
    sst_mean, err_mean = acc.finalize()
    assert sst_mean.dtype == np.float64
    assert err_mean.dtype == np.float64
    np.testing.assert_array_equal(sst_mean, _expected_mean(_sst, 28))
    np.testing.assert_array_equal(err_mean, _expected_mean(_err, 28))


def test_leap_february_needs_all_29_days() -> None:
    acc = OisstMonthAccumulator((2024, 2), SHAPE)
    _fill(acc, days=list(range(1, 29)))
    sst_mean, err_mean = acc.finalize()
    assert np.isnan(sst_mean).all()
    assert np.isnan(err_mean).all()
    acc.add_day(date(2024, 2, 29), _sst(29), _err(29), _no_ice(29))
    sst_mean, _ = acc.finalize()
    np.testing.assert_array_equal(sst_mean, _expected_mean(_sst, 29))


def test_missing_day_makes_the_whole_month_nan() -> None:
    acc = OisstMonthAccumulator((2000, 1), SHAPE)
    _fill(acc, days=[d for d in range(1, 32) if d != 17])
    assert acc.days_added == 30
    sst_mean, err_mean = acc.finalize()
    assert np.isnan(sst_mean).all()
    assert np.isnan(err_mean).all()


def test_month_with_no_days_is_nan() -> None:
    sst_mean, err_mean = OisstMonthAccumulator(FEB_2023, SHAPE).finalize()
    assert sst_mean.shape == SHAPE
    assert np.isnan(sst_mean).all()
    assert np.isnan(err_mean).all()


def test_non_finite_sst_on_any_day_invalidates_only_that_cell() -> None:
    def sst(day: int) -> npt.NDArray[np.float64]:
        field = _sst(day)
        if day == 15:
            field[0, 0] = np.nan
        if day == 3:
            field[1, 2] = np.inf
        return field

    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(acc, sst=sst)
    sst_mean, err_mean = acc.finalize()
    bad = np.zeros(SHAPE, dtype=bool)
    bad[0, 0] = bad[1, 2] = True
    assert np.isnan(sst_mean[bad]).all()
    assert np.isnan(err_mean[bad]).all()
    np.testing.assert_array_equal(sst_mean[~bad], _expected_mean(_sst, 28)[~bad])
    np.testing.assert_array_equal(err_mean[~bad], _expected_mean(_err, 28)[~bad])


def test_any_ice_on_any_day_invalidates_the_cell_month() -> None:
    def ice(day: int) -> npt.NDArray[np.float64]:
        field = np.array([[np.nan, 0.0, np.nan], [-0.1, np.nan, np.nan]])
        if day == 10:
            field[0, 0] = 0.3  # ice on one day only
        if day == 28:
            field[1, 1] = 1e-6  # any positive concentration counts
        return field

    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(acc, ice=ice)
    sst_mean, err_mean = acc.finalize()
    iced = np.array([[True, False, False], [False, True, False]])
    assert np.isnan(sst_mean[iced]).all()
    assert np.isnan(err_mean[iced]).all()
    # Zero, negative, and missing (NaN) ice values are "no ice".
    np.testing.assert_array_equal(sst_mean[~iced], _expected_mean(_sst, 28)[~iced])


def test_non_finite_err_only_affects_the_error_diagnostic() -> None:
    def err(day: int) -> npt.NDArray[np.float64]:
        field = _err(day)
        if day == 20:
            field[1, 0] = np.nan
        return field

    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(acc, err=err)
    sst_mean, err_mean = acc.finalize()
    np.testing.assert_array_equal(sst_mean, _expected_mean(_sst, 28))
    assert np.isnan(err_mean[1, 0])
    assert np.isfinite(np.delete(err_mean.ravel(), 3)).all()


def test_masked_inputs_count_as_missing_not_as_their_fill_data() -> None:
    def sst(day: int) -> np.ma.MaskedArray:
        mask = np.zeros(SHAPE, dtype=bool)
        mask[0, 1] = day == 5
        return np.ma.masked_array(_sst(day), mask=mask)

    def ice(day: int) -> np.ma.MaskedArray:
        return np.ma.masked_array(np.full(SHAPE, 0.9), mask=np.ones(SHAPE, dtype=bool))

    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(acc, sst=sst, ice=ice)  # type: ignore[arg-type]
    sst_mean, _ = acc.finalize()
    assert np.isnan(sst_mean[0, 1])
    assert np.isfinite(np.delete(sst_mean.ravel(), 1)).all()


def test_result_does_not_depend_on_day_order() -> None:
    days = list(range(1, 29))
    random.Random(20261004).shuffle(days)
    ordered = OisstMonthAccumulator(FEB_2023, SHAPE)
    shuffled = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(ordered)
    _fill(shuffled, days=days)
    for left, right in zip(ordered.finalize(), shuffled.finalize()):
        np.testing.assert_array_equal(left, right)


def test_finalize_is_repeatable_and_returns_fresh_arrays() -> None:
    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(acc)
    first_sst, first_err = acc.finalize()
    first_sst[:] = -1.0
    first_err[:] = -1.0
    second_sst, second_err = acc.finalize()
    np.testing.assert_array_equal(second_sst, _expected_mean(_sst, 28))
    np.testing.assert_array_equal(second_err, _expected_mean(_err, 28))


def test_accumulator_keeps_no_per_day_fields() -> None:
    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    _fill(acc)
    assert not hasattr(acc, "__dict__")
    arrays = [getattr(acc, name) for name in acc.__slots__]
    arrays = [value for value in arrays if isinstance(value, np.ndarray)]
    assert len(arrays) == 5
    assert all(value.shape == SHAPE for value in arrays)


def test_datetime_days_are_accepted_as_dates() -> None:
    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    acc.add_day(datetime(2023, 2, 1, 12, 0), _sst(1), _err(1), _no_ice(1))
    assert acc.days_added == 1


@pytest.mark.parametrize(
    ("day", "message"),
    [
        (date(2023, 3, 1), "lies outside month"),
        (date(2022, 2, 1), "lies outside month"),
        ("2023-02-01", "must be a datetime.date"),
        (20230201, "must be a datetime.date"),
    ],
)
def test_add_day_rejects_days_outside_the_month(day: object, message: str) -> None:
    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    with pytest.raises(ValueError, match=message):
        acc.add_day(day, _sst(1), _err(1), _no_ice(1))  # type: ignore[arg-type]
    assert acc.days_added == 0


def test_add_day_rejects_a_duplicate_day() -> None:
    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    acc.add_day(date(2023, 2, 7), _sst(7), _err(7), _no_ice(7))
    with pytest.raises(ValueError, match="duplicate day 2023-02-07"):
        acc.add_day(date(2023, 2, 7), _sst(7), _err(7), _no_ice(7))
    assert acc.days_added == 1


@pytest.mark.parametrize("position", [0, 1, 2])
def test_add_day_rejects_a_shape_mismatch_without_changing_state(position: int) -> None:
    acc = OisstMonthAccumulator(FEB_2023, SHAPE)
    fields: list[npt.NDArray[np.float64]] = [_sst(1), _err(1), _no_ice(1)]
    fields[position] = np.zeros((3, 2))
    name = ("sst", "err", "ice")[position]
    with pytest.raises(ValueError, match=f"{name} has shape"):
        acc.add_day(date(2023, 2, 1), *fields)
    assert acc.days_added == 0
    _fill(acc)  # day 1 is still accepted, and the sums were left untouched
    sst_mean, _ = acc.finalize()
    np.testing.assert_array_equal(sst_mean, _expected_mean(_sst, 28))


@pytest.mark.parametrize(
    ("month", "shape", "message"),
    [
        ((2023, 13), SHAPE, "invalid month"),
        (FEB_2023, 6, "shape must be"),
        (FEB_2023, (1, 2, 3), "shape must be"),
        (FEB_2023, None, "shape must be"),
        (FEB_2023, (0, 3), "invalid grid shape"),
        (FEB_2023, (2, -1), "invalid grid shape"),
        (FEB_2023, (2.0, 3), "invalid grid shape"),
        (FEB_2023, (True, 3), "invalid grid shape"),
    ],
)
def test_accumulator_rejects_invalid_construction(
    month: Month, shape: object, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        OisstMonthAccumulator(month, shape)  # type: ignore[arg-type]


def test_accumulator_normalizes_month_and_shape() -> None:
    acc = OisstMonthAccumulator((np.int64(2023), 2), (np.int64(2), 3))
    assert acc.month == FEB_2023
    assert acc.shape == SHAPE


# --- H01-T-SHEAR-v1 -----------------------------------------------------------


def test_shear_components_and_magnitude() -> None:
    du, dv, magnitude = shear([[10.0, -5.0]], [[2.0, 1.0]], [[3.0, 0.0]], [[-1.0, 4.0]])
    np.testing.assert_array_equal(du, [[8.0, -6.0]])
    np.testing.assert_array_equal(dv, [[4.0, -4.0]])
    np.testing.assert_allclose(magnitude, [[math.sqrt(80.0), math.sqrt(52.0)]], rtol=1e-15)
    assert du.dtype == dv.dtype == magnitude.dtype == np.float64


def test_shear_matches_the_definition_on_random_fields() -> None:
    rng = np.random.default_rng(7)
    u200, u850, v200, v850 = (rng.normal(0.0, 15.0, (5, 8)) for _ in range(4))
    originals = [a.copy() for a in (u200, u850, v200, v850)]
    du, dv, magnitude = shear(u200, u850, v200, v850)
    np.testing.assert_array_equal(du, u200 - u850)
    np.testing.assert_array_equal(dv, v200 - v850)
    np.testing.assert_allclose(magnitude, np.sqrt(du**2 + dv**2), rtol=1e-14)
    for before, after in zip(originals, (u200, u850, v200, v850)):
        np.testing.assert_array_equal(before, after)


@pytest.mark.parametrize("position", [0, 1, 2, 3])
@pytest.mark.parametrize("bad", [np.nan, np.inf, -np.inf])
def test_any_missing_level_invalidates_the_whole_cell_month(position: int, bad: float) -> None:
    fields = [np.full((2, 2), value) for value in (12.0, 3.0, -4.0, 1.0)]
    fields[position][1, 0] = bad
    du, dv, magnitude = shear(*fields)
    for output in (du, dv, magnitude):
        assert np.isnan(output[1, 0])
        assert np.isfinite(np.delete(output.ravel(), 2)).all()


def test_shear_reads_masked_levels_as_missing() -> None:
    u850 = np.ma.masked_array([[1.0, 1e15]], mask=[[False, True]])
    du, dv, magnitude = shear([[5.0, 5.0]], u850, [[0.0, 0.0]], [[0.0, 0.0]])
    assert du[0, 0] == 4.0
    assert magnitude[0, 0] == 4.0
    assert np.isnan([du[0, 1], dv[0, 1], magnitude[0, 1]]).all()


def test_shear_rejects_shape_mismatch() -> None:
    with pytest.raises(ValueError, match="differ in shape"):
        shear(np.zeros((2, 2)), np.zeros((2, 2)), np.zeros((2, 2)), np.zeros((2, 3)))


# --- basin-month summary (membership rule 6) ---------------------------------


def _weights() -> tuple[npt.NDArray[np.int64], npt.NDArray[np.int64], npt.NDArray[np.float64]]:
    rows = np.array([0, 0, 1, 2], dtype=np.int64)
    cols = np.array([1, 3, 0, 2], dtype=np.int64)
    return rows, cols, np.array([1.0, 2.0, 3.0, 4.0])


def _field() -> npt.NDArray[np.float64]:
    field = np.full((3, 4), np.nan)  # cells outside the weights never matter
    field[0, 1], field[0, 3], field[1, 0], field[2, 2] = 10.0, 20.0, np.nan, 40.0
    return field


def test_basin_month_mean_hand_computed() -> None:
    mean, coverage = basin_month_mean(_field(), _weights())
    assert coverage == pytest.approx(7.0 / 10.0, rel=1e-15)
    assert mean == pytest.approx((10.0 + 40.0 + 160.0) / 7.0, rel=1e-15)


def test_invalid_cells_stay_in_the_denominator_and_are_never_zero_filled() -> None:
    mean, coverage = basin_month_mean(_field(), _weights())
    zero_filled = np.nan_to_num(_field())
    rows, cols, area = _weights()
    assert mean != pytest.approx(np.sum(area * zero_filled[rows, cols]) / area.sum())
    assert coverage < 1.0


def test_fully_valid_and_fully_invalid_months() -> None:
    field = _field()
    field[1, 0] = 30.0
    mean, coverage = basin_month_mean(field, _weights())
    assert coverage == 1.0
    assert mean == pytest.approx(30.0, rel=1e-15)
    mean, coverage = basin_month_mean(np.full((3, 4), np.nan), _weights())
    assert math.isnan(mean)
    assert coverage == 0.0


def test_basin_month_mean_accepts_lists_and_masked_fields() -> None:
    field = np.ma.masked_array(np.nan_to_num(_field(), nan=99.0), mask=np.isnan(_field()))
    rows, cols, area = _weights()
    mean, coverage = basin_month_mean(field, (rows.tolist(), cols.tolist(), area.tolist()))
    assert coverage == pytest.approx(0.7, rel=1e-15)
    assert mean == pytest.approx(30.0, rel=1e-15)
    mean, _ = basin_month_mean(_field(), (rows.astype(np.int32), cols.astype(np.uint16), area))
    assert mean == pytest.approx(30.0, rel=1e-15)


@pytest.mark.parametrize("shape", [(12,), (1, 3, 4)])
def test_basin_month_mean_requires_a_2d_field(shape: tuple[int, ...]) -> None:
    with pytest.raises(ValueError, match="must be 2-D"):
        basin_month_mean(np.zeros(shape), _weights())


@pytest.mark.parametrize("bad", [None, ([0], [0]), ([0], [0], [1.0], [1.0])])
def test_weights_must_be_a_triple(bad: object) -> None:
    with pytest.raises(ValueError, match="triple"):
        basin_month_mean(_field(), bad)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("weights", "message"),
    [
        (([0, 1], [0], [1.0, 1.0]), "1-D arrays of one length"),
        (([0, 1], [0, 1], [1.0]), "1-D arrays of one length"),
        (([[0]], [[0]], [[1.0]]), "1-D arrays of one length"),
        ((np.array([], dtype=int), np.array([], dtype=int), []), "non-empty"),
        (([0.0], [1], [1.0]), "integer arrays"),
        (([0], [True], [1.0]), "integer arrays"),
        (([3], [0], [1.0]), "outside the field"),
        (([-1], [0], [1.0]), "outside the field"),
        (([0], [4], [1.0]), "outside the field"),
        (([0], [-2], [1.0]), "outside the field"),
        (([0, 2, 0], [1, 2, 1], [1.0, 2.0, 3.0]), "more than once"),
        (([0], [1], [0.0]), "finite and positive"),
        (([0], [1], [-1.0]), "finite and positive"),
        (([0], [1], [np.nan]), "finite and positive"),
        (([0], [1], [np.inf]), "finite and positive"),
    ],
)
def test_invalid_weights_are_rejected(weights: object, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        basin_month_mean(_field(), weights)  # type: ignore[arg-type]


# --- series transforms (R4 mapping) ---------------------------------------------

STUDY = temporal.month_range(config.STUDY_START, config.STUDY_END)
DEV_T1 = temporal.development_window("T1")
SEASONAL = {number: 25.0 + 2.0 * math.sin(number) for number in range(1, 13)}


def _series(slope: float = 0.004) -> dict[Month, float]:
    rng = np.random.default_rng(11)
    return {
        m: SEASONAL[m[1]] + slope * temporal.months_between(config.STUDY_START, m) + noise
        for m, noise in zip(STUDY, rng.normal(0.0, 0.3, len(STUDY)))
    }


def _dev_items(series: dict[Month, float], window: temporal.Window) -> list[tuple[Month, float]]:
    return [(m, v) for m, v in sorted(series.items()) if temporal.in_window(m, window)]


def test_raw_is_the_identity() -> None:
    series = _series()
    series[(2001, 5)] = math.nan
    transform = fit_series_transform(series, DEV_T1, "raw")
    assert transform == SeriesTransform("raw", DEV_T1, None, None, None)
    applied = apply_series_transform(transform, series)
    assert list(applied) == sorted(series)
    assert math.isnan(applied.pop((2001, 5)))
    assert applied == {m: v for m, v in series.items() if m != (2001, 5)}


def test_season_adjusted_climatology_is_the_development_calendar_month_mean() -> None:
    series = _series()
    series[(1990, 3)] = math.nan  # a missing development value is skipped, never zero
    transform = fit_series_transform(series, DEV_T1, "season-adjusted")
    assert transform.kind == "season-adjusted"
    assert transform.dev_window == DEV_T1
    assert transform.slope is None
    assert transform.intercept is None
    assert transform.climatology is not None
    dev = _dev_items(series, DEV_T1)
    for number in range(1, 13):
        expected = np.nanmean([v for m, v in dev if m[1] == number])
        assert transform.climatology[number - 1] == pytest.approx(expected, rel=1e-14)
    applied = apply_series_transform(transform, series)
    for month in [(1985, 7), (2015, 1), (2024, 12)]:  # development and holdout alike
        expected = series[month] - transform.climatology[month[1] - 1]
        assert applied[month] == expected
    assert math.isnan(applied[(1990, 3)])


def test_calendar_month_without_finite_development_values_gives_nan() -> None:
    series = _series()
    for month in temporal.month_range(*DEV_T1):
        if month[1] == 8:
            series[month] = math.nan
    transform = fit_series_transform(series, DEV_T1, "season-adjusted")
    assert transform.climatology is not None
    assert math.isnan(transform.climatology[7])
    assert all(math.isfinite(c) for i, c in enumerate(transform.climatology) if i != 7)
    applied = apply_series_transform(transform, series)
    assert all(math.isnan(v) for m, v in applied.items() if m[1] == 8)
    assert all(math.isfinite(v) for m, v in applied.items() if m[1] != 8)


def test_purely_seasonal_series_adjusts_to_zero() -> None:
    series = {m: SEASONAL[m[1]] for m in STUDY}
    for kind in ("season-adjusted", "detrended"):
        transform = fit_series_transform(series, DEV_T1, kind)
        applied = apply_series_transform(transform, series)
        assert max(abs(v) for v in applied.values()) < 1e-12
    detrended = fit_series_transform(series, DEV_T1, "detrended")
    assert detrended.slope == pytest.approx(0.0, abs=1e-15)
    assert detrended.intercept == pytest.approx(0.0, abs=1e-12)


def test_detrended_is_ols_on_finite_season_adjusted_development_values() -> None:
    series = _series()
    series[(1988, 2)] = math.nan
    seasonal = fit_series_transform(series, DEV_T1, "season-adjusted")
    transform = fit_series_transform(series, DEV_T1, "detrended")
    assert transform.climatology == seasonal.climatology
    assert seasonal.climatology is not None
    dev = [(m, v) for m, v in _dev_items(series, DEV_T1) if math.isfinite(v)]
    t = np.array([temporal.months_between((1982, 1), m) for m, _ in dev], dtype=float)
    a = np.array([v - seasonal.climatology[m[1] - 1] for m, v in dev])
    slope, intercept = np.polyfit(t, a, 1)
    assert transform.slope == pytest.approx(slope, rel=1e-10)
    assert transform.intercept == pytest.approx(intercept, rel=1e-10)
    assert transform.slope == pytest.approx(0.004, abs=0.001)  # recovers the planted trend
    applied = apply_series_transform(transform, series)
    adjusted = apply_series_transform(seasonal, series)
    assert transform.intercept is not None
    assert transform.slope is not None
    for month in [(1982, 1), (1996, 9), (2010, 12), (2024, 12)]:
        trend = transform.intercept + transform.slope * temporal.months_between((1982, 1), month)
        assert applied[month] == adjusted[month] - trend
    assert math.isnan(applied[(1988, 2)])


@pytest.mark.parametrize("kind", config.SERIES_TRANSFORMS)
@pytest.mark.parametrize("fold_id", ["T1", "T2"])
def test_values_outside_the_development_window_never_influence_the_fit(
    kind: str, fold_id: str
) -> None:
    window = temporal.development_window(fold_id)
    series = _series()
    contaminated = dict(series)
    # Outliers in the purge months, the embargo, the scored holdout, and pre-study.
    _, boundary_last = window
    for month in [
        temporal.add_months(boundary_last, 1),
        temporal.add_months(boundary_last, 4),
        (2024, 6),
        (1981, 12),
    ]:
        contaminated[month] = 1e6
    clean = fit_series_transform(series, window, kind)
    assert fit_series_transform(contaminated, window, kind) == clean
    # Sanity: the same outlier inside development does change a fitted transform.
    contaminated[(1990, 6)] = 1e6
    if kind != "raw":
        assert fit_series_transform(contaminated, window, kind) != clean


def test_detrending_needs_two_finite_development_values() -> None:
    series = {m: math.nan for m in STUDY}
    with pytest.raises(ValueError, match="got 0"):
        fit_series_transform(series, DEV_T1, "detrended")
    series[(1990, 1)] = 1.0
    series[(2015, 1)] = 2.0  # outside development; does not count
    with pytest.raises(ValueError, match="got 1"):
        fit_series_transform(series, DEV_T1, "detrended")
    series[(1991, 1)] = 3.0
    transform = fit_series_transform(series, DEV_T1, "detrended")
    assert transform.climatology is not None
    assert transform.climatology[0] == 2.0
    # Season-adjusted points (96, -1) and (108, +1) in months since 1982-01.
    assert transform.slope == pytest.approx(1.0 / 6.0, rel=1e-15)
    assert transform.intercept == pytest.approx(-17.0, rel=1e-15)


def test_fit_rejects_invalid_arguments() -> None:
    series = _series()
    with pytest.raises(ValueError, match="unknown series transform"):
        fit_series_transform(series, DEV_T1, "anomaly")
    with pytest.raises(ValueError, match="ends before it starts"):
        fit_series_transform(series, ((1996, 9), (1982, 1)), "raw")
    with pytest.raises(ValueError, match="invalid month"):
        fit_series_transform({(1990, 13): 1.0}, DEV_T1, "raw")
    with pytest.raises(ValueError, match="not a number"):
        fit_series_transform({(1990, 1): "warm"}, DEV_T1, "raw")  # type: ignore[dict-item]
    with pytest.raises(ValueError, match="not a number"):
        fit_series_transform({(1990, 1): None}, DEV_T1, "raw")  # type: ignore[dict-item]


def test_apply_validates_the_series() -> None:
    transform = fit_series_transform(_series(), DEV_T1, "season-adjusted")
    with pytest.raises(ValueError, match="not a number"):
        apply_series_transform(transform, {(2015, 1): "n/a"})  # type: ignore[dict-item]
    applied = apply_series_transform(transform, {(np.int64(2015), np.int64(1)): np.float32(25.5)})
    assert list(applied) == [(2015, 1)]


@pytest.mark.parametrize(
    ("fields", "message"),
    [
        (("anomaly", DEV_T1, None, None, None), "unknown series transform"),
        (("raw", ((1990, 1), (1989, 1)), None, None, None), "ends before it starts"),
        (("raw", DEV_T1, (0.0,) * 12, None, None), "do not match"),
        (("season-adjusted", DEV_T1, None, None, None), "do not match"),
        (("season-adjusted", DEV_T1, (0.0,) * 12, 0.0, 0.0), "do not match"),
        (("detrended", DEV_T1, (0.0,) * 12, 0.1, None), "do not match"),
        (("detrended", DEV_T1, (0.0,) * 12, None, 0.1), "do not match"),
        (("season-adjusted", DEV_T1, (0.0,) * 11, None, None), "exactly 12"),
    ],
)
def test_series_transform_record_is_validated(fields: tuple[object, ...], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        SeriesTransform(*fields)  # type: ignore[arg-type]


def test_series_transform_record_is_frozen() -> None:
    transform = fit_series_transform(_series(), DEV_T1, "detrended")
    with pytest.raises(dataclasses.FrozenInstanceError):
        transform.slope = 0.0  # type: ignore[misc]
    assert dataclasses.asdict(transform)["kind"] == "detrended"
