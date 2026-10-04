"""Tests for H01 static water sets and the elevation guard (synthetic)."""

from __future__ import annotations

import numpy as np
import pytest

from scripts._config import STANDARD_GRAVITY_M_S2
from scripts.h01 import config
from scripts.h01.support import (
    OisstWaterAccumulator,
    era5_water_mask,
    merra2_water_mask,
    oisst_water_mask,
    surface_height_m,
)

GUARD_Z = config.ELEVATION_GUARD_M * STANDARD_GRAVITY_M_S2  # geopotential at exactly 1000 m
ABOVE_GUARD_Z = float(np.nextafter(GUARD_Z, np.inf))
BELOW_HALF = float(np.nextafter(0.5, 0.0))


def test_thresholds_come_from_config() -> None:
    assert config.ERA5_WATER_LAND_SEA_MASK_BELOW == 0.5
    assert config.MERRA2_WATER_FROCEAN_AT_LEAST == 0.5
    assert config.ELEVATION_GUARD_M == 1000.0


def test_surface_height_divides_by_standard_gravity() -> None:
    assert surface_height_m(GUARD_Z) == config.ELEVATION_GUARD_M
    assert surface_height_m(ABOVE_GUARD_Z) > config.ELEVATION_GUARD_M
    np.testing.assert_array_equal(
        surface_height_m([[0.0, 2.0 * STANDARD_GRAVITY_M_S2]]), [[0.0, 2.0]]
    )


# --- OISST ---------------------------------------------------------------------------


def test_oisst_water_mask_returns_a_copy() -> None:
    defined = np.array([[True, False], [False, True]])
    mask = oisst_water_mask(defined)
    np.testing.assert_array_equal(mask, defined)
    mask[0, 0] = False
    assert defined[0, 0]


@pytest.mark.parametrize(
    "flags",
    [
        np.ones((2, 2)),
        np.ones((2, 2), dtype=np.int8),
        np.ones(4, dtype=bool),
        np.ones((1, 2, 2), dtype=bool),
    ],
)
def test_oisst_water_mask_rejects_non_boolean_or_non_2d(flags: np.ndarray) -> None:
    with pytest.raises(ValueError, match="2-D boolean"):
        oisst_water_mask(flags)


def test_oisst_water_mask_treats_masked_flags_as_not_water() -> None:
    flags = np.ma.masked_array(
        [[True, True], [False, True]], mask=np.array([[1, 0], [0, 0]], dtype=bool)
    )
    mask = oisst_water_mask(flags)
    np.testing.assert_array_equal(mask, [[False, True], [False, True]])
    assert type(mask) is np.ndarray and mask.dtype == np.bool_
    fully = np.ma.masked_array(np.ones((2, 2), dtype=bool), mask=np.ones((2, 2), dtype=bool))
    assert not oisst_water_mask(fully).any()
    with pytest.raises(ValueError, match="2-D boolean"):
        oisst_water_mask(
            np.ma.masked_array(np.ones((2, 2)), mask=np.array([[1, 0], [0, 0]], dtype=bool))
        )


def test_accumulator_ors_finite_days() -> None:
    acc = OisstWaterAccumulator((2, 3))
    assert acc.n_days == 0
    acc.add_day(np.array([[1.0, np.nan, np.nan], [np.nan, np.nan, np.inf]]))
    acc.add_day(np.array([[np.nan, -1.8, np.nan], [np.nan, np.nan, -np.inf]]))
    acc.add_day(
        np.ma.masked_array(
            [[0.0, 0.0, 9.0], [0.0, 0.0, 0.0]], mask=np.array([[1, 1, 0], [1, 1, 1]], dtype=bool)
        )
    )
    assert acc.n_days == 3
    expected = np.array([[True, True, True], [False, False, False]])
    mask = acc.mask()
    np.testing.assert_array_equal(mask, expected)
    assert mask.dtype == np.bool_
    mask[1, 1] = True  # the returned mask is a copy
    np.testing.assert_array_equal(acc.mask(), expected)


def test_accumulator_matches_one_shot_mask() -> None:
    rng = np.random.default_rng(20261004)
    days = rng.normal(size=(5, 4, 6))
    days[rng.random(days.shape) < 0.7] = np.nan
    acc = OisstWaterAccumulator((4, 6))
    for day in days:
        acc.add_day(day)
    np.testing.assert_array_equal(acc.mask(), oisst_water_mask(np.isfinite(days).any(axis=0)))


def test_accumulator_rejects_shape_mismatch() -> None:
    acc = OisstWaterAccumulator((2, 3))
    with pytest.raises(ValueError, match="sst shape"):
        acc.add_day(np.zeros((3, 2)))
    with pytest.raises(ValueError, match="sst shape"):
        acc.add_day(np.zeros(6))
    assert acc.n_days == 0


@pytest.mark.parametrize("shape", [(4,), (2, 3, 4), (0, 3), (3, 0), (-1, 2)])
def test_accumulator_rejects_bad_shape(shape: tuple[int, ...]) -> None:
    with pytest.raises(ValueError, match="two positive dimensions"):
        OisstWaterAccumulator(shape)  # type: ignore[arg-type]


def test_accumulator_without_days_has_no_mask() -> None:
    with pytest.raises(ValueError, match="no daily sst fields"):
        OisstWaterAccumulator((2, 2)).mask()


# --- ERA5 ------------------------------------------------------------------------------


def test_era5_boundaries_are_exact() -> None:
    lsm = np.array([[0.0, BELOW_HALF, 0.5, 1.0], [0.0, 0.0, 0.0, 0.0]])
    z = np.array([[0.0, 0.0, 0.0, 0.0], [-100.0, GUARD_Z, ABOVE_GUARD_Z, 1e6]])
    expected = np.array([[True, True, False, False], [True, True, False, False]])
    mask = era5_water_mask(lsm, z)
    np.testing.assert_array_equal(mask, expected)
    assert mask.dtype == np.bool_


def test_era5_missing_values_are_not_water() -> None:
    lsm = np.ma.masked_array(
        [[np.nan, 0.0, 0.0, -np.inf, 0.0]], mask=np.array([[0, 0, 0, 0, 1]], dtype=bool)
    )
    z = np.array([[0.0, np.nan, -np.inf, 0.0, 0.0]])
    np.testing.assert_array_equal(era5_water_mask(lsm, z), [[False] * 5])


# --- MERRA-2 ---------------------------------------------------------------------------


def test_merra2_boundaries_are_exact() -> None:
    frocean = np.array([[1.0, 0.5, BELOW_HALF, 0.0], [1.0, 1.0, 1.0, 1.0]])
    phis = np.array([[0.0, 0.0, 0.0, 0.0], [-100.0, GUARD_Z, ABOVE_GUARD_Z, 1e6]])
    expected = np.array([[True, True, False, False], [True, True, False, False]])
    mask = merra2_water_mask(frocean, phis)
    np.testing.assert_array_equal(mask, expected)
    assert mask.dtype == np.bool_


def test_merra2_missing_values_are_not_water() -> None:
    frocean = np.array([[np.nan, 1.0, 1.0, np.inf, 1.0]])
    phis = np.ma.masked_array(
        [[0.0, np.nan, np.inf, 0.0, 0.0]], mask=np.array([[0, 0, 0, 0, 1]], dtype=bool)
    )
    np.testing.assert_array_equal(merra2_water_mask(frocean, phis), [[False] * 5])


# --- shape validation ------------------------------------------------------------------


@pytest.mark.parametrize("func", [era5_water_mask, merra2_water_mask])
def test_reanalysis_masks_reject_mismatched_or_non_2d_fields(func: object) -> None:
    with pytest.raises(ValueError, match="2-D arrays of the same shape"):
        func(np.zeros((2, 3)), np.zeros((3, 2)))  # type: ignore[operator]
    with pytest.raises(ValueError, match="2-D arrays of the same shape"):
        func(np.zeros(3), np.zeros(3))  # type: ignore[operator]
