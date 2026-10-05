"""Tests for the H01 Stage A readers (synthetic NetCDF/GRIB in tmp_path; no data access)."""

from __future__ import annotations

import ast
import re
import tracemalloc
from collections.abc import Callable, Sequence
from datetime import date
from pathlib import Path
from typing import Any

import eccodes
import netCDF4
import numpy as np
import pytest

from scripts.h01 import config, readers, regime
from scripts.h01.readers import ERA5TError, WindMonth

# The configured levels; WindMonth's u200/v200 hold UPPER and u850/v850 LOWER.
UPPER, LOWER = sorted(config.PRESSURE_LEVELS_HPA)
LATS = np.array([-0.125, 0.125])
LONS = np.array([359.625, 359.875, 0.125])
OISST_UNITS = "days since 1978-01-01 12:00:00"
VarSpec = tuple[str, str, tuple[str, ...], Any, dict[str, Any]]


# --- NetCDF fixture builders -------------------------------------------------


def _write_nc(
    path: Path,
    dims: dict[str, int],
    variables: Sequence[VarSpec],
) -> Path:
    """Write a NetCDF4 file; each variable is (name, dtype, dims, data, attrs).

    ``attrs`` may hold ``_FillValue`` (passed to createVariable) and ordinary
    attributes. Masked input data is written as the variable's fill.
    """
    with netCDF4.Dataset(path, "w") as ds:
        for name, size in dims.items():
            ds.createDimension(name, size)
        for name, dtype, var_dims, data, attrs in variables:
            attrs = dict(attrs)
            fill = attrs.pop("_FillValue", None)
            var = ds.createVariable(name, dtype, var_dims, fill_value=fill)
            for key, value in attrs.items():
                var.setncattr(key, value)
            var[...] = data
    return path


def _oisst_variables(
    *,
    sst_dims: tuple[str, ...] = ("time", "zlev", "lat", "lon"),
    time_value: Any = 1461.0,
    time_attrs: dict[str, Any] | None = None,
) -> list[VarSpec]:
    lead = (1,) * (len(sst_dims) - 2)
    land = np.array([[0, 0, 0], [1, 0, 0]], dtype=bool)
    sst = np.ma.masked_array([[21.5, 22.25, -1.8], [25.0, 26.75, 27.01]], mask=land).reshape(
        (*lead, 2, 3)
    )
    err = np.ma.masked_array([[0.3, 0.25, 0.5], [0.0, 0.11, 0.2]], mask=land).reshape((*lead, 2, 3))
    ice = np.ma.masked_array(
        [[0.0, 0.0, 0.6], [0.0, 0.0, 0.0]], mask=np.array([[1, 0, 0], [1, 1, 1]], dtype=bool)
    ).reshape((*lead, 2, 3))
    packed = {"_FillValue": np.int16(-999), "scale_factor": 0.01, "add_offset": 0.0}
    return [
        ("time", "f4", ("time",), [time_value], time_attrs or {"units": OISST_UNITS}),
        ("lat", "f4", ("lat",), LATS, {}),
        ("lon", "f4", ("lon",), LONS, {}),
        ("zlev", "f4", ("zlev",), [0.0], {}),
        ("sst", "i2", sst_dims, sst, packed),
        ("err", "i2", sst_dims, err, packed),
        ("ice", "i2", sst_dims, ice, packed),
    ]


def _write_oisst(path: Path, **kwargs: Any) -> Path:
    return _write_nc(path, {"time": 1, "zlev": 1, "lat": 2, "lon": 3}, _oisst_variables(**kwargs))


MERRA2_LEVELS = np.array([1000.0, LOWER, 500.0, UPPER, 100.0])
MERRA2_LATS = np.array([-0.5, 0.0, 0.5])
MERRA2_LONS = np.array([-180.0, -179.375])
MERRA2_FILL = {"_FillValue": np.float32(1e15), "missing_value": np.float32(1e15)}


def _merra2_wind(offset: float) -> np.ndarray:
    """(1, 5, 3, 2) field whose value encodes level index and position."""
    base = np.arange(6, dtype=np.float32).reshape(3, 2)
    stack = np.stack([base + offset + 100.0 * k for k in range(MERRA2_LEVELS.size)])
    stack[1, 0, 0] = np.float32(1e15)  # below-ground fill at 850 hPa
    return stack[np.newaxis]


def _merra2_variables(
    *,
    levels: np.ndarray = MERRA2_LEVELS,
    u_dims: tuple[str, ...] = ("time", "lev", "lat", "lon"),
    u_attrs: dict[str, Any] | None = None,
    include_v: bool = True,
) -> list[VarSpec]:
    u = _merra2_wind(0.0)
    if u_dims != ("time", "lev", "lat", "lon"):
        u = u[:, 0]
    variables = [
        ("time", "i4", ("time",), [0], {"units": "minutes since 1982-03-01 00:00:00"}),
        ("lat", "f8", ("lat",), MERRA2_LATS, {}),
        ("lon", "f8", ("lon",), MERRA2_LONS, {}),
        ("lev", "f8", ("lev",), levels, {"units": "hPa"}),
        ("U", "f4", u_dims, u, MERRA2_FILL if u_attrs is None else u_attrs),
    ]
    if include_v:
        variables.append(
            ("V", "f4", ("time", "lev", "lat", "lon"), _merra2_wind(50.0), MERRA2_FILL)
        )
    return variables


def _write_merra2(path: Path, nlev: int = 5, **kwargs: Any) -> Path:
    dims = {"time": 1, "lev": nlev, "lat": 3, "lon": 2}
    return _write_nc(path, dims, _merra2_variables(**kwargs))


# --- GRIB fixture builders ---------------------------------------------------

GRID = {
    "Ni": 4,
    "Nj": 3,
    "latitudeOfFirstGridPointInDegrees": 1.0,
    "latitudeOfLastGridPointInDegrees": -1.0,
    "longitudeOfFirstGridPointInDegrees": 0.0,
    "longitudeOfLastGridPointInDegrees": 0.75,
    "iDirectionIncrementInDegrees": 0.25,
    "jDirectionIncrementInDegrees": 1.0,
}
WIND_FIELDS = (("u", UPPER, 0), ("u", LOWER, 10), ("v", UPPER, 20), ("v", LOWER, 30))


def _mars_label(gid: Any, expver: str | None, mars_class: str, stream: str) -> None:
    """Give a message ECMWF's MARS local section (class, stream, expver), or none."""
    if expver is None:
        eccodes.codes_set(gid, "centre", "kwbc")  # no MARS local section
        return
    eccodes.codes_set(gid, "centre", "ecmf")
    eccodes.codes_set(gid, "setLocalDefinition", 1)
    eccodes.codes_set(gid, "class", mars_class)
    eccodes.codes_set(gid, "stream", stream)
    eccodes.codes_set(gid, "expver", expver)


def _grib(
    *,
    short_name: str = "u",
    level: int = UPPER,
    type_of_level: str = "isobaricInhPa",
    data_date: int = 19820101,
    expver: str | None = "0001",
    mars_class: str = "ea",
    stream: str = "moda",
    sample: str = "regular_ll_pl_grib1",
    values: np.ndarray | None = None,
    missing: Sequence[int] = (),
    grid: dict[str, float] | None = None,
    flags: dict[str, int] | None = None,
) -> bytes:
    """Return one encoded GRIB message built from an installed ecCodes sample."""
    gid = eccodes.codes_grib_new_from_samples(sample)
    try:
        _mars_label(gid, expver, mars_class, stream)
        eccodes.codes_set(gid, "shortName", short_name)
        eccodes.codes_set(gid, "typeOfLevel", type_of_level)
        eccodes.codes_set(gid, "level", level)
        eccodes.codes_set(gid, "dataDate", data_date)
        for key, value in {**GRID, **(grid or {})}.items():
            eccodes.codes_set(gid, key, value)
        for key, value in (flags or {}).items():
            eccodes.codes_set(gid, key, value)
        eccodes.codes_set(gid, "bitsPerValue", 24)
        size = int(eccodes.codes_get(gid, "Ni")) * int(eccodes.codes_get(gid, "Nj"))
        data = np.arange(size, dtype=np.float64) + 0.5 if values is None else values.copy()
        if missing:
            eccodes.codes_set(gid, "bitmapPresent", 1)
            data[list(missing)] = eccodes.codes_get(gid, "missingValue")
        eccodes.codes_set_values(gid, data)
        return bytes(eccodes.codes_get_message(gid))
    finally:
        eccodes.codes_release(gid)


def _gaussian(expver: str = "0001") -> bytes:
    """A final-labelled message on a regular Gaussian grid, which H01 never accepts."""
    gid = eccodes.codes_grib_new_from_samples("regular_gg_pl_grib1")
    try:
        _mars_label(gid, expver, "ea", "moda")
        return bytes(eccodes.codes_get_message(gid))
    finally:
        eccodes.codes_release(gid)


def _wind_month(
    data_date: int, offset: float = 0.0, skip: Sequence[str] = (), **kwargs: Any
) -> list[bytes]:
    messages = []
    for name, level, delta in WIND_FIELDS:
        if f"{name}{level}" in skip:
            continue
        values = np.arange(12, dtype=np.float64) + offset + delta
        messages.append(
            _grib(short_name=name, level=level, data_date=data_date, values=values, **kwargs)
        )
    return messages


def _write_grib(path: Path, messages: Sequence[bytes]) -> Path:
    path.write_bytes(b"".join(messages))
    return path


def _read_winds(path: Path) -> list[WindMonth]:
    return list(readers.iter_era5_winds(path))


def _invariants(**overrides: Any) -> list[bytes]:
    common: dict[str, Any] = {
        "type_of_level": "surface",
        "level": 0,
        "sample": "regular_ll_sfc_grib1",
    }
    lsm = np.linspace(0.0, 1.0, 12)
    z = np.linspace(-100.0, 12000.0, 12)
    return [
        _grib(short_name="lsm", values=lsm, **{**common, **overrides}),
        _grib(short_name="z", values=z, **common),
    ]


# --- OISST -------------------------------------------------------------------


def test_read_oisst_day_masks_fill_and_scales(tmp_path: Path) -> None:
    day = readers.read_oisst_day(_write_oisst(tmp_path / "oisst.nc"))

    assert day.day == date(1982, 1, 1)
    np.testing.assert_array_equal(day.lats, LATS)
    np.testing.assert_allclose(day.lons, LONS)  # native 0--360 order, not reordered
    for field in (day.lats, day.lons, day.sst, day.err, day.ice):
        assert field.dtype == np.float64
    assert day.sst.shape == day.err.shape == day.ice.shape == (2, 3)
    np.testing.assert_allclose(
        day.sst, [[21.5, 22.25, -1.8], [np.nan, 26.75, 27.01]], rtol=0, atol=1e-9
    )
    np.testing.assert_allclose(day.err, [[0.3, 0.25, 0.5], [np.nan, 0.11, 0.2]], atol=1e-9)
    np.testing.assert_allclose(
        day.ice, [[np.nan, 0.0, 0.6], [np.nan, np.nan, np.nan]], rtol=0, atol=1e-9
    )


def test_read_oisst_day_arrays_are_read_only(tmp_path: Path) -> None:
    day = readers.read_oisst_day(_write_oisst(tmp_path / "oisst.nc"))
    with pytest.raises(ValueError, match="read-only"):
        day.sst[0, 0] = 0.0


@pytest.mark.parametrize("dims", [("lat", "lon"), ("time", "lat", "lon"), ("zlev", "lat", "lon")])
def test_read_oisst_day_accepts_singleton_dimension_layouts(
    tmp_path: Path, dims: tuple[str, ...]
) -> None:
    day = readers.read_oisst_day(_write_oisst(tmp_path / "oisst.nc", sst_dims=dims))
    assert day.sst.shape == (2, 3)
    assert np.isnan(day.sst[1, 0])


def test_read_oisst_day_uses_time_units_and_calendar(tmp_path: Path) -> None:
    attrs = {"units": "hours since 2024-02-28 00:00:00", "calendar": "proleptic_gregorian"}
    path = _write_oisst(tmp_path / "oisst.nc", time_value=36.0, time_attrs=attrs)
    assert readers.read_oisst_day(path).day == date(2024, 2, 29)


@pytest.mark.parametrize("missing", ["sst", "err", "ice", "lat", "lon", "time"])
def test_read_oisst_day_names_a_missing_variable(tmp_path: Path, missing: str) -> None:
    variables = [v for v in _oisst_variables() if v[0] != missing]
    path = _write_nc(tmp_path / "o.nc", {"time": 1, "zlev": 1, "lat": 2, "lon": 3}, variables)
    with pytest.raises(ValueError, match=f"missing variable '{missing}'"):
        readers.read_oisst_day(path)


@pytest.mark.parametrize(
    "dims",
    [
        ("time", "lat"),
        ("lon", "lat"),
        ("lat",),
        ("depth", "lat", "lon"),
        ("zlev", "time", "lat", "lon"),
    ],
)
def test_read_oisst_day_rejects_wrong_rank_or_dimensions(
    tmp_path: Path, dims: tuple[str, ...]
) -> None:
    variables = _oisst_variables()
    shape = {"time": 1, "zlev": 1, "depth": 1, "lat": 2, "lon": 3}
    bad = np.zeros(tuple(shape[d] for d in dims))
    variables[4] = ("sst", "f4", dims, bad, {})
    path = _write_nc(tmp_path / "o.nc", {**shape}, variables)
    with pytest.raises(ValueError, match="variable 'sst' has dimensions"):
        readers.read_oisst_day(path)


def test_read_oisst_day_rejects_a_non_singleton_zlev(tmp_path: Path) -> None:
    variables = _oisst_variables()
    variables[3] = ("zlev", "f4", ("zlev",), [0.0, 5.0], {})
    variables[4] = ("sst", "f4", ("time", "zlev", "lat", "lon"), np.zeros((1, 2, 2, 3)), {})
    path = _write_nc(tmp_path / "o.nc", {"time": 1, "zlev": 2, "lat": 2, "lon": 3}, variables)
    with pytest.raises(ValueError, match="non-singleton time/zlev"):
        readers.read_oisst_day(path)


def test_read_oisst_day_requires_exactly_one_time_step(tmp_path: Path) -> None:
    variables = _oisst_variables(sst_dims=("lat", "lon"))
    variables[0] = ("time", "f4", ("time",), [1461.0, 1462.0], {"units": OISST_UNITS})
    path = _write_nc(tmp_path / "o.nc", {"time": 2, "zlev": 1, "lat": 2, "lon": 3}, variables)
    with pytest.raises(ValueError, match="exactly one time step, found 2"):
        readers.read_oisst_day(path)


def test_read_oisst_day_rejects_a_missing_time_value(tmp_path: Path) -> None:
    attrs = {"units": OISST_UNITS, "_FillValue": np.float32(-1.0)}
    path = _write_oisst(tmp_path / "o.nc", time_value=-1.0, time_attrs=attrs)
    with pytest.raises(ValueError, match="time value is missing"):
        readers.read_oisst_day(path)


def test_read_oisst_day_requires_time_units(tmp_path: Path) -> None:
    path = _write_oisst(tmp_path / "o.nc", time_attrs={"long_name": "time"})
    with pytest.raises(ValueError, match="'time' has no units"):
        readers.read_oisst_day(path)


def test_read_oisst_day_rejects_a_coordinate_off_its_own_dimension(tmp_path: Path) -> None:
    variables = _oisst_variables()
    variables[1] = ("lat", "f4", ("lat", "lon"), np.zeros((2, 3)), {})
    path = _write_nc(tmp_path / "o.nc", {"time": 1, "zlev": 1, "lat": 2, "lon": 3}, variables)
    with pytest.raises(ValueError, match="coordinate 'lat' must be 1-D"):
        readers.read_oisst_day(path)


# --- MERRA-2 -----------------------------------------------------------------


def test_read_merra2_month_selects_levels_by_value_and_masks_fill(tmp_path: Path) -> None:
    wind = readers.read_merra2_month(_write_merra2(tmp_path / "m2.nc"))

    assert wind.month == (1982, 3)
    np.testing.assert_array_equal(wind.lats, MERRA2_LATS)
    np.testing.assert_array_equal(wind.lons, MERRA2_LONS)
    base = np.arange(6, dtype=np.float64).reshape(3, 2)
    np.testing.assert_array_equal(wind.u200, base + 300.0)  # lev index 3 is 200 hPa
    np.testing.assert_array_equal(wind.v200, base + 350.0)
    expected_850 = base + 100.0
    expected_850[0, 0] = np.nan  # 1e15 below-ground fill
    np.testing.assert_array_equal(wind.u850, expected_850)
    np.testing.assert_array_equal(wind.v850, expected_850 + 50.0)
    for field in (wind.u200, wind.u850, wind.v200, wind.v850):
        assert field.dtype == np.float64
        assert not field.flags.writeable


def test_read_merra2_month_treats_1e15_as_fill_without_fill_attributes(tmp_path: Path) -> None:
    path = _write_merra2(tmp_path / "m2.nc", u_attrs={"_FillValue": False})
    wind = readers.read_merra2_month(path)
    assert np.isnan(wind.u850[0, 0])
    assert np.isfinite(wind.u850[0, 1])


def test_the_merra2_below_ground_fill_is_the_configured_value(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # H01-T-SHEAR-v1: "MERRA-2 marks below-ground points as fill 1e15". The value is
    # frozen in config, so the configuration digest binds it; the reader uses only it.
    assert config.MERRA2_BELOW_GROUND_FILL == 1.0e15
    support = config.as_dict()["support"]
    assert isinstance(support, dict) and support["merra2_below_ground_fill"] == 1.0e15
    assert not hasattr(readers, "MERRA2_FILL_VALUE")
    path = _write_merra2(tmp_path / "m2.nc", u_attrs={"_FillValue": False})
    monkeypatch.setattr(config, "MERRA2_BELOW_GROUND_FILL", 300.0)  # U at 200 hPa, (0, 0)
    wind = readers.read_merra2_month(path)
    assert np.isnan(wind.u200[0, 0]) and np.isfinite(wind.u200[0, 1])
    assert wind.u850[0, 0] == pytest.approx(1.0e15, rel=1e-6)  # no longer the fill


def test_the_roni_columns_are_the_season_order_of_the_phase_rule() -> None:
    # One tuple of CPC's 12 overlapping seasons serves the parser and the R2(b) phase
    # rule, so a parsed key can never name a season the rule orders differently.
    assert readers.RONI_SEASONS is regime.CPC_SEASONS


def test_read_merra2_month_applies_scale_and_offset(tmp_path: Path) -> None:
    attrs = {"_FillValue": np.int16(-32767), "scale_factor": 0.5, "add_offset": 10.0}
    variables = _merra2_variables()
    packed = np.ma.masked_array(np.full((1, 5, 3, 2), 12.5), mask=False)
    packed[0, 3, 2, 1] = np.ma.masked
    variables[4] = ("U", "i2", ("time", "lev", "lat", "lon"), packed, attrs)
    path = _write_nc(tmp_path / "m2.nc", {"time": 1, "lev": 5, "lat": 3, "lon": 2}, variables)
    wind = readers.read_merra2_month(path)
    assert wind.u200[0, 0] == 12.5
    assert np.isnan(wind.u200[2, 1])


def test_read_merra2_month_tolerates_float_level_values(tmp_path: Path) -> None:
    levels = MERRA2_LEVELS.copy()
    levels[3] = 200.0000001
    wind = readers.read_merra2_month(_write_merra2(tmp_path / "m2.nc", levels=levels))
    assert wind.u200[0, 0] == 300.0


@pytest.mark.parametrize(
    ("levels", "message"),
    [
        (np.array([1000.0, 900.0, 500.0, UPPER, 100.0]), f"one {LOWER} hPa level, found 0"),
        (np.array([1000.0, LOWER, UPPER, UPPER, 100.0]), f"one {UPPER} hPa level, found 2"),
    ],
)
def test_read_merra2_month_rejects_missing_or_duplicate_levels(
    tmp_path: Path, levels: np.ndarray, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        readers.read_merra2_month(_write_merra2(tmp_path / "m2.nc", levels=levels))


def test_read_merra2_month_rejects_wrong_rank(tmp_path: Path) -> None:
    path = _write_merra2(tmp_path / "m2.nc", u_dims=("time", "lat", "lon"))
    with pytest.raises(ValueError, match="variable 'U' has dimensions"):
        readers.read_merra2_month(path)


def test_read_merra2_month_names_a_missing_variable(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="missing variable 'V'"):
        readers.read_merra2_month(_write_merra2(tmp_path / "m2.nc", include_v=False))


def test_read_merra2_month_rejects_two_time_steps_behind_a_scalar_time(tmp_path: Path) -> None:
    # A scalar 'time' holds one value while U/V carry two steps; never take step 0 silently.
    variables = _merra2_variables()
    variables[0] = ("time", "i4", (), 0, {"units": "minutes since 1982-03-01 00:00:00"})
    dims = ("time", "lev", "lat", "lon")
    variables[4] = ("U", "f4", dims, np.concatenate([_merra2_wind(1.0), _merra2_wind(2.0)]), {})
    variables[5] = ("V", "f4", dims, np.concatenate([_merra2_wind(1.0), _merra2_wind(2.0)]), {})
    path = _write_nc(tmp_path / "m2.nc", {"time": 2, "lev": 5, "lat": 3, "lon": 2}, variables)
    with pytest.raises(ValueError, match="coordinate 'time' must be 1-D on dimension 'time'"):
        readers.read_merra2_month(path)


def _merra2_constants(
    *, frocean_dims: tuple[str, ...] = ("time", "lat", "lon"), ntime: int = 1, phis: bool = True
) -> list[VarSpec]:
    frocean = np.ma.masked_array(
        np.linspace(0.0, 1.0, 6).reshape(3, 2), mask=np.array([[0, 0], [1, 0], [0, 0]], dtype=bool)
    )
    variables: list[VarSpec] = [
        ("time", "i4", ("time",), list(range(ntime)), {"units": "minutes since 1980-01-01"}),
        ("lat", "f8", ("lat",), MERRA2_LATS, {}),
        ("lon", "f8", ("lon",), MERRA2_LONS, {}),
        (
            "FROCEAN",
            "f4",
            frocean_dims,
            np.ma.stack([frocean] * ntime) if frocean_dims[0] == "time" else frocean,
            MERRA2_FILL,
        ),
    ]
    if phis:
        geo = np.full((ntime, 3, 2), 9806.65, dtype=np.float32)
        geo[:, 2, 1] = np.float32(1e15)
        variables.append(("PHIS", "f4", ("time", "lat", "lon"), geo, MERRA2_FILL))
    return variables


def test_read_merra2_constants_returns_masked_fields(tmp_path: Path) -> None:
    path = _write_nc(tmp_path / "c.nc", {"time": 1, "lat": 3, "lon": 2}, _merra2_constants())
    lats, lons, frocean, phis = readers.read_merra2_constants(path)
    np.testing.assert_array_equal(lats, MERRA2_LATS)
    np.testing.assert_array_equal(lons, MERRA2_LONS)
    expected = np.linspace(0.0, 1.0, 6).reshape(3, 2)
    expected[1, 0] = np.nan
    np.testing.assert_allclose(frocean, expected, rtol=1e-6)
    assert np.isnan(phis[2, 1])
    np.testing.assert_allclose(phis[0, 0], 9806.65, rtol=1e-6)


def test_read_merra2_constants_rejects_wrong_rank(tmp_path: Path) -> None:
    variables = _merra2_constants(frocean_dims=("lat", "lon"))
    path = _write_nc(tmp_path / "c.nc", {"time": 1, "lat": 3, "lon": 2}, variables)
    with pytest.raises(ValueError, match="variable 'FROCEAN' has dimensions"):
        readers.read_merra2_constants(path)


def test_read_merra2_constants_requires_a_singleton_time(tmp_path: Path) -> None:
    path = _write_nc(tmp_path / "c.nc", {"time": 2, "lat": 3, "lon": 2}, _merra2_constants(ntime=2))
    with pytest.raises(ValueError, match="non-singleton time"):
        readers.read_merra2_constants(path)


def test_read_merra2_constants_names_a_missing_variable(tmp_path: Path) -> None:
    variables = _merra2_constants(phis=False)
    path = _write_nc(tmp_path / "c.nc", {"time": 1, "lat": 3, "lon": 2}, variables)
    with pytest.raises(ValueError, match="missing variable 'PHIS'"):
        readers.read_merra2_constants(path)


# --- ERA5 GRIB ---------------------------------------------------------------


def test_iter_era5_winds_groups_and_sorts_months(tmp_path: Path) -> None:
    messages = _wind_month(19820201, offset=1000.0) + _wind_month(19820101)
    months = _read_winds(_write_grib(tmp_path / "e.grib", messages))

    assert [m.month for m in months] == [(1982, 1), (1982, 2)]
    np.testing.assert_array_equal(months[0].lats, [1.0, 0.0, -1.0])
    np.testing.assert_array_equal(months[0].lons, [0.0, 0.25, 0.5, 0.75])
    grid = np.arange(12, dtype=np.float64).reshape(3, 4)
    np.testing.assert_allclose(months[0].u200, grid, atol=1e-6)
    np.testing.assert_allclose(months[0].u850, grid + 10, atol=1e-6)
    np.testing.assert_allclose(months[0].v200, grid + 20, atol=1e-6)
    np.testing.assert_allclose(months[0].v850, grid + 30, atol=1e-6)
    np.testing.assert_allclose(months[1].u200, grid + 1000, atol=1e-6)
    for field in (months[1].lats, months[1].lons, months[1].v850):
        assert field.dtype == np.float64
        assert not field.flags.writeable


def _count_decodes(monkeypatch: pytest.MonkeyPatch) -> list[int]:
    """Record every call of ecCodes' value decoder; header checks never call it."""
    calls: list[int] = []
    decode = eccodes.codes_get_values

    def counting(gid: Any) -> Any:
        calls.append(1)
        return decode(gid)

    monkeypatch.setattr(eccodes, "codes_get_values", counting)
    return calls


def test_iter_era5_winds_checks_every_header_before_decoding_any_month(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    good = _write_grib(tmp_path / "good.grib", _wind_month(19820101) + _wind_month(19820201))
    bad = _write_grib(
        tmp_path / "bad.grib", _wind_month(19820101) + _wind_month(19820201, skip=(f"v{LOWER}",))
    )
    calls = _count_decodes(monkeypatch)

    months = readers.iter_era5_winds(good)
    with pytest.raises(ValueError, match=r"month \(1982, 2\) is missing"):
        readers.iter_era5_winds(bad)
    assert calls == []  # both files were fully checked, and nothing was decoded
    assert next(months).month == (1982, 1)


def test_iter_era5_winds_decodes_one_month_per_step(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = _write_grib(tmp_path / "e.grib", _wind_month(19820101) + _wind_month(19820201))
    calls = _count_decodes(monkeypatch)
    months = readers.iter_era5_winds(path)

    assert next(months).month == (1982, 1)
    assert len(calls) == 4  # month 1 is yielded before month 2 is decoded
    assert next(months).month == (1982, 2)
    assert len(calls) == 8
    with pytest.raises(StopIteration):
        next(months)


def test_iter_era5_winds_holds_about_one_month_in_memory(tmp_path: Path) -> None:
    # Manifest section 4: ERA5 is read one month at a time under a 2 GiB ceiling.
    ni, nj, n_months = 360, 181, 12
    grid = {
        "Ni": ni,
        "Nj": nj,
        "latitudeOfFirstGridPointInDegrees": 90.0,
        "latitudeOfLastGridPointInDegrees": -90.0,
        "longitudeOfLastGridPointInDegrees": 359.0,
        "iDirectionIncrementInDegrees": 1.0,
        "jDirectionIncrementInDegrees": 1.0,
    }
    values = np.linspace(-40.0, 40.0, ni * nj)
    messages = [
        _grib(short_name=name, level=level, data_date=19820101 + 100 * k, grid=grid, values=values)
        for k in range(n_months)
        for name, level, _ in WIND_FIELDS
    ]
    path = _write_grib(tmp_path / "big.grib", messages)
    month_bytes = len(WIND_FIELDS) * ni * nj * 8

    seen = []
    tracemalloc.start()
    try:
        for wind in readers.iter_era5_winds(path):
            seen.append(wind.month)
            del wind
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert len(seen) == n_months
    assert peak < 2 * month_bytes  # decoding the whole file at once needs 12 months' worth


def test_iter_era5_winds_maps_bitmap_points_to_nan(tmp_path: Path) -> None:
    messages = _wind_month(19820101)
    messages[0] = _grib(short_name="u", level=UPPER, missing=(1, 6))
    (month,) = _read_winds(_write_grib(tmp_path / "e.grib", messages))
    assert np.isnan(month.u200[0, 1])
    assert np.isnan(month.u200[1, 2])
    assert np.count_nonzero(np.isnan(month.u200)) == 2
    assert np.all(np.isfinite(month.u850))


def test_iter_era5_winds_accepts_grib2_final_messages(tmp_path: Path) -> None:
    messages = _wind_month(19820101, sample="regular_ll_pl_grib2")
    (month,) = _read_winds(_write_grib(tmp_path / "e.grib", messages))
    np.testing.assert_allclose(month.v850, np.arange(12).reshape(3, 4) + 30, atol=1e-6)


@pytest.mark.parametrize("sample", ["regular_ll_pl_grib1", "regular_ll_pl_grib2"])
def test_iter_era5_winds_rejects_era5t(tmp_path: Path, sample: str) -> None:
    messages = _wind_month(19820101)
    messages[2] = _grib(short_name="v", level=UPPER, expver="0005", sample=sample)
    with pytest.raises(ERA5TError, match="GRIB message 3 has expver '0005'"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_iter_era5_winds_rejects_a_message_without_expver(tmp_path: Path) -> None:
    messages = _wind_month(19820101)
    messages[0] = _grib(expver=None)
    with pytest.raises(ERA5TError, match="has no expver"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", messages))


WIDE_GRID = {
    "Ni": 7,
    "iDirectionIncrementInDegrees": 60.0,
    "longitudeOfLastGridPointInDegrees": 0.0,
}
# Messages that each fail exactly one check other than the expver check.
MALFORMED: dict[str, Callable[[str], bytes]] = {
    "gaussian grid": _gaussian,
    "inconsistent last latitude": lambda expver: _grib(
        expver=expver, grid={"latitudeOfLastGridPointInDegrees": -2.0}
    ),
    "alternative row scanning": lambda expver: _grib(
        expver=expver, sample="regular_ll_pl_grib2", flags={"alternativeRowScanning": 1}
    ),
    "row wider than 360 degrees": lambda expver: _grib(expver=expver, grid=WIDE_GRID),
    "not ERA5": lambda expver: _grib(expver=expver, mars_class="od"),
    "not monthly means": lambda expver: _grib(expver=expver, stream="mnth"),
    "unexpected field": lambda expver: _grib(expver=expver, short_name="t", level=500),
}


@pytest.mark.parametrize("build", MALFORMED.values(), ids=list(MALFORMED))
def test_malformed_fixtures_fail_a_check_other_than_expver(
    tmp_path: Path, build: Callable[[str], bytes]
) -> None:
    with pytest.raises(ValueError):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", [build("0001")]))


@pytest.mark.parametrize("build", MALFORMED.values(), ids=list(MALFORMED))
def test_era5t_is_reported_before_any_other_check_on_its_message(
    tmp_path: Path, build: Callable[[str], bytes]
) -> None:
    path = _write_grib(tmp_path / "e.grib", [build("0005")])
    with pytest.raises(ERA5TError, match="GRIB message 1 has expver '0005'"):
        readers.iter_era5_winds(path)


@pytest.mark.parametrize("build", MALFORMED.values(), ids=list(MALFORMED))
def test_era5t_is_reported_before_an_earlier_malformed_message(
    tmp_path: Path, build: Callable[[str], bytes]
) -> None:
    # A vintage stop is re-requested, so it must never hide behind a malformed-file error.
    path = _write_grib(tmp_path / "e.grib", [build("0001"), _grib(expver="0005")])
    with pytest.raises(ERA5TError, match="GRIB message 2 has expver '0005'"):
        readers.iter_era5_winds(path)
    with pytest.raises(ERA5TError, match="GRIB message 2 has expver '0005'"):
        readers.read_era5_invariants(path)


def test_era5t_error_is_not_a_value_error() -> None:
    assert not issubclass(ERA5TError, ValueError)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [("0001", "0001"), ("1", "0001"), (1, "0001"), (" 5 ", "0005"), ("0005", "0005")],
)
def test_normalize_expver(raw: object, expected: str) -> None:
    assert readers.normalize_expver(raw) == expected


def test_final_expver_comes_from_config() -> None:
    assert readers.normalize_expver(1) == config.ERA5_FINAL_EXPVER == "0001"


@pytest.mark.parametrize(
    ("override", "labels"),
    [
        ({"mars_class": "od"}, "'od'/'moda'"),
        ({"stream": "mnth"}, "'ea'/'mnth'"),
        ({"stream": "oper"}, "'ea'/'oper'"),
    ],
)
def test_iter_era5_winds_requires_era5_monthly_means(
    tmp_path: Path, override: dict[str, Any], labels: str
) -> None:
    messages = [*_wind_month(19820101), _grib(data_date=19820201, **override)]
    with pytest.raises(ValueError, match=f"GRIB message 5: class/stream {labels} is not ERA5"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", messages))


@pytest.mark.parametrize(
    ("override", "message"),
    [
        ({"short_name": "t"}, "unexpected shortName 't'"),
        ({"type_of_level": "surface", "level": 0}, "unexpected typeOfLevel 'surface'"),
        ({"level": 500}, "unexpected level 500 hPa"),
        (
            {
                "grid": {
                    "latitudeOfFirstGridPointInDegrees": 2.0,
                    "latitudeOfLastGridPointInDegrees": 0.0,
                }
            },
            "grid differs",
        ),
        (
            {
                "grid": {
                    "longitudeOfFirstGridPointInDegrees": 1.0,
                    "longitudeOfLastGridPointInDegrees": 1.75,
                }
            },
            "grid differs",
        ),
    ],
)
def test_iter_era5_winds_rejects_unexpected_messages(
    tmp_path: Path, override: dict[str, Any], message: str
) -> None:
    messages = [*_wind_month(19820101), _grib(**{"data_date": 19820201, **override})]
    with pytest.raises(ValueError, match=message):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_iter_era5_winds_rejects_duplicates(tmp_path: Path) -> None:
    messages = [*_wind_month(19820101), _grib(short_name="v", level=LOWER)]
    with pytest.raises(ValueError, match=rf"duplicate v{LOWER} for month \(1982, 1\)"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_iter_era5_winds_rejects_a_month_missing_fields(tmp_path: Path) -> None:
    skip = (f"u{LOWER}", f"v{UPPER}")
    messages = _wind_month(19820101) + _wind_month(19820201, skip=skip)
    with pytest.raises(ValueError, match=rf"month \(1982, 2\) is missing {', '.join(skip)}"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_iter_era5_winds_rejects_a_month_gap(tmp_path: Path) -> None:
    messages = _wind_month(19821201) + _wind_month(19830101) + _wind_month(19830301)
    with pytest.raises(ValueError, match=r"not contiguous between \(1983, 1\) and \(1983, 3\)"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_iter_era5_winds_accepts_a_year_boundary(tmp_path: Path) -> None:
    messages = _wind_month(19821201) + _wind_month(19830101)
    months = _read_winds(_write_grib(tmp_path / "e.grib", messages))
    assert [m.month for m in months] == [(1982, 12), (1983, 1)]


def test_iter_era5_winds_stops_if_the_file_shrinks_after_checking(tmp_path: Path) -> None:
    path = _write_grib(tmp_path / "e.grib", _wind_month(19820101))
    months = readers.iter_era5_winds(path)
    path.write_bytes(b"")
    with pytest.raises(ValueError, match="GRIB message 1 is truncated"):
        next(months)


def test_iter_era5_winds_rechecks_expver_when_decoding(tmp_path: Path) -> None:
    path = _write_grib(tmp_path / "e.grib", _wind_month(19820101))
    months = readers.iter_era5_winds(path)
    _write_grib(path, _wind_month(19820101, expver="0005"))  # same layout, now ERA5T
    with pytest.raises(ERA5TError, match="GRIB message 1 has expver '0005'"):
        next(months)


def test_iter_era5_winds_rechecks_each_header_when_decoding(tmp_path: Path) -> None:
    path = _write_grib(tmp_path / "e.grib", _wind_month(19820101))
    months = readers.iter_era5_winds(path)
    _write_grib(path, _wind_month(19820301))  # same layout, another month
    with pytest.raises(ValueError, match="GRIB message 1 changed after its header was checked"):
        next(months)


def test_iter_era5_winds_reports_a_decoding_failure(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def fail(gid: Any) -> Any:
        raise eccodes.DecodingError("bad packing")

    path = _write_grib(tmp_path / "e.grib", _wind_month(19820101))
    monkeypatch.setattr(eccodes, "codes_get_values", fail)
    months = readers.iter_era5_winds(path)
    with pytest.raises(ValueError, match="GRIB message 1 cannot be decoded: bad packing"):
        next(months)


def test_grib_scanning_flags_keep_native_order(tmp_path: Path) -> None:
    grid = {
        "latitudeOfFirstGridPointInDegrees": -1.0,
        "latitudeOfLastGridPointInDegrees": 1.0,
        "longitudeOfFirstGridPointInDegrees": 0.75,
        "longitudeOfLastGridPointInDegrees": 0.0,
    }
    flags = {"jScansPositively": 1, "iScansNegatively": 1}
    messages = [
        _grib(short_name=name, level=level, grid=grid, flags=flags)
        for name, level, _ in WIND_FIELDS
    ]
    (month,) = _read_winds(_write_grib(tmp_path / "e.grib", messages))
    np.testing.assert_array_equal(month.lats, [-1.0, 0.0, 1.0])
    np.testing.assert_array_equal(month.lons, [0.75, 0.5, 0.25, 0.0])
    np.testing.assert_allclose(month.u200, np.arange(12).reshape(3, 4) + 0.5, atol=1e-6)


def test_grib_j_consecutive_points_are_laid_out_lat_by_lon(tmp_path: Path) -> None:
    messages = [
        _grib(short_name=name, level=level, flags={"jPointsAreConsecutive": 1})
        for name, level, _ in WIND_FIELDS
    ]
    (month,) = _read_winds(_write_grib(tmp_path / "e.grib", messages))
    expected = (np.arange(12).reshape(4, 3) + 0.5).T  # columns are stored first
    assert month.u200.shape == (3, 4)
    np.testing.assert_allclose(month.u200, expected, atol=1e-6)
    assert month.u200.flags.c_contiguous


def test_grib_longitudes_may_wrap_past_360(tmp_path: Path) -> None:
    grid = {"longitudeOfFirstGridPointInDegrees": 359.5, "longitudeOfLastGridPointInDegrees": 0.25}
    lats, lons, _, _ = readers.read_era5_invariants(
        _write_grib(
            tmp_path / "i.grib",
            [
                _grib(short_name="lsm", type_of_level="surface", level=0, grid=grid),
                _grib(short_name="z", type_of_level="surface", level=0, grid=grid),
            ],
        )
    )
    np.testing.assert_array_equal(lons, [359.5, 359.75, 360.0, 360.25])
    np.testing.assert_array_equal(lats, [1.0, 0.0, -1.0])
    assert not lons.flags.writeable


def test_grib_rejects_a_row_wider_than_360_degrees(tmp_path: Path) -> None:
    # Columns at 0 and 360 degrees would share one footprint and count its area twice.
    path = _write_grib(tmp_path / "e.grib", [_grib(grid=WIDE_GRID)])
    with pytest.raises(ValueError, match=r"7 longitudes 60\.0 degrees apart span more than 360"):
        readers.iter_era5_winds(path)


def test_grib_accepts_a_global_row_of_exactly_360_degrees(tmp_path: Path) -> None:
    grid = {
        "Ni": 8,
        "iDirectionIncrementInDegrees": 45.0,
        "longitudeOfLastGridPointInDegrees": 315.0,
    }
    messages = [_grib(short_name=name, level=level, grid=grid) for name, level, _ in WIND_FIELDS]
    (month,) = _read_winds(_write_grib(tmp_path / "e.grib", messages))
    np.testing.assert_array_equal(month.lons, 45.0 * np.arange(8))


@pytest.mark.parametrize(
    ("grid", "message"),
    [
        ({"latitudeOfLastGridPointInDegrees": -2.0}, "latitudes from the first point"),
        ({"longitudeOfLastGridPointInDegrees": 1.0}, "longitudes from the first point"),
    ],
)
def test_grib_rejects_inconsistent_grid_keys(
    tmp_path: Path, grid: dict[str, float], message: str
) -> None:
    path = _write_grib(tmp_path / "e.grib", [_grib(grid=grid)])
    with pytest.raises(ValueError, match=message):
        readers.iter_era5_winds(path)


def test_grib_rejects_a_non_regular_grid(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="unsupported gridType 'regular_gg'"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", [_gaussian()]))


def test_grib_rejects_alternative_row_scanning(tmp_path: Path) -> None:
    message = _grib(sample="regular_ll_pl_grib2", flags={"alternativeRowScanning": 1})
    with pytest.raises(ValueError, match="alternative row scanning"):
        readers.iter_era5_winds(_write_grib(tmp_path / "e.grib", [message]))


def test_grib_rejects_an_empty_or_non_grib_file(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="no GRIB messages"):
        readers.iter_era5_winds(_write_grib(tmp_path / "empty.grib", []))
    with pytest.raises(ValueError, match="no GRIB messages"):
        readers.read_era5_invariants(_write_grib(tmp_path / "text.grib", [b"plain text only"]))
    # A stray "GRIB" marker starts a message that ecCodes cannot decode.
    with pytest.raises(ValueError, match="unreadable GRIB message 1"):
        readers.read_era5_invariants(_write_grib(tmp_path / "junk.grib", [b"not a GRIB file"]))


def test_grib_rejects_a_truncated_message(tmp_path: Path) -> None:
    first, second = _wind_month(19820101)[:2]
    path = _write_grib(tmp_path / "t.grib", [first, second[: len(second) // 2]])
    with pytest.raises(ValueError, match="unreadable GRIB message 2"):
        readers.iter_era5_winds(path)


def test_invalid_data_date_is_rejected() -> None:
    assert readers._month_from_data_date(19820131, "m") == (1982, 1)
    with pytest.raises(ValueError, match="m: invalid dataDate 19821301"):
        readers._month_from_data_date(19821301, "m")


def test_read_era5_invariants(tmp_path: Path) -> None:
    lats, lons, lsm, z = readers.read_era5_invariants(
        _write_grib(tmp_path / "i.grib", _invariants())
    )
    np.testing.assert_array_equal(lats, [1.0, 0.0, -1.0])
    np.testing.assert_array_equal(lons, [0.0, 0.25, 0.5, 0.75])
    np.testing.assert_allclose(lsm, np.linspace(0.0, 1.0, 12).reshape(3, 4), atol=1e-6)
    np.testing.assert_allclose(z, np.linspace(-100.0, 12000.0, 12).reshape(3, 4), atol=1e-3)
    for field in (lats, lons, lsm, z):
        assert field.dtype == np.float64
        assert not field.flags.writeable


def test_read_era5_invariants_decodes_by_name_in_any_order(tmp_path: Path) -> None:
    _, _, lsm, z = readers.read_era5_invariants(
        _write_grib(tmp_path / "i.grib", _invariants()[::-1])
    )
    assert lsm.max() == pytest.approx(1.0, abs=1e-6)
    assert z.max() == pytest.approx(12000.0, abs=1e-3)


def test_read_era5_invariants_rejects_era5t(tmp_path: Path) -> None:
    path = _write_grib(tmp_path / "i.grib", _invariants(expver="0005"))
    with pytest.raises(ERA5TError, match="GRIB message 1 has expver '0005'"):
        readers.read_era5_invariants(path)


def test_read_era5_invariants_requires_era5_monthly_means(tmp_path: Path) -> None:
    path = _write_grib(tmp_path / "i.grib", _invariants(stream="oper"))
    with pytest.raises(ValueError, match="GRIB message 1: class/stream 'ea'/'oper' is not ERA5"):
        readers.read_era5_invariants(path)


@pytest.mark.parametrize(
    ("messages", "message"),
    [
        (lambda: [_grib(short_name="u")], "unexpected shortName 'u'"),
        (
            lambda: [_grib(short_name="lsm", sample="regular_ll_pl_grib1", level=LOWER)],
            "unexpected typeOfLevel 'isobaricInhPa'",
        ),
        (
            lambda: [*_invariants(), _invariants()[0]],
            "GRIB message 3: duplicate 'lsm'",
        ),
        (lambda: _invariants()[:1], "missing z"),
        (
            lambda: _invariants(
                grid={
                    "latitudeOfFirstGridPointInDegrees": 2.0,
                    "latitudeOfLastGridPointInDegrees": 0.0,
                }
            )[::-1],
            "GRIB message 2: grid differs",
        ),
    ],
)
def test_read_era5_invariants_rejects_malformed_files(
    tmp_path: Path, messages: Any, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        readers.read_era5_invariants(_write_grib(tmp_path / "i.grib", messages()))


def test_readers_take_pressure_levels_and_the_fill_only_from_config() -> None:
    # Spec hard rule: frozen values are imported from config, never re-typed.
    tree = ast.parse(Path(readers.__file__).read_text(encoding="utf-8"))
    numbers = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, int | float)
    }
    assert numbers.isdisjoint({*config.PRESSURE_LEVELS_HPA, config.MERRA2_BELOW_GROUND_FILL})


# --- RONI --------------------------------------------------------------------

RONI_HEADER = "Year  DJF  JFM  FMA  MAM  AMJ  MJJ  JJA  JAS  ASO  SON  OND  NDJ"


def _roni_row(year: int, cells: Sequence[str]) -> str:
    return " ".join([str(year), *cells])


FULL_1982 = _roni_row(1982, ["0.1"] * 12)


def test_read_roni_table_parses_values_and_skips_placeholders() -> None:
    text = "\n".join(
        [
            "",
            RONI_HEADER,
            "1982  0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0 1.1 1.2",
            "",
            "   ",
            RONI_HEADER.upper(),
            "1983  -0.53 -99.9 NA -99.99 nan -- 0 +0.5 -0.50 -99.90 m 2.25",
            "1984  - --- n/a N/A NaN M .5 5. -.25 1.5 -1 0.0",
            "1985  -0.7 -0.6",
        ]
    )
    values = readers.read_roni_table(text)

    for k, season in enumerate(readers.RONI_SEASONS):
        assert values[(1982, season)] == pytest.approx(0.1 * (k + 1))
    assert values[(1983, "DJF")] == -0.53
    assert values[(1983, "JJA")] == 0.0
    assert values[(1983, "JAS")] == 0.5
    assert values[(1983, "ASO")] == -0.5
    assert values[(1983, "NDJ")] == 2.25
    for season in ("JFM", "FMA", "MAM", "AMJ", "MJJ", "SON", "OND"):
        assert (1983, season) not in values
    assert [values.get((1984, season)) for season in readers.RONI_SEASONS] == [
        *([None] * 6),
        0.5,
        5.0,
        -0.25,
        1.5,
        -1.0,
        0.0,
    ]
    assert values[(1985, "DJF")] == -0.7
    assert values[(1985, "JFM")] == -0.6
    assert (1985, "FMA") not in values
    assert len(values) == 12 + 5 + 6 + 2


def test_read_roni_table_header_is_case_insensitive() -> None:
    header = "year " + " ".join(s.lower() for s in readers.RONI_SEASONS)
    assert readers.read_roni_table(f"{header}\n2000 -1.5") == {(2000, "DJF"): -1.5}


def test_read_roni_table_accepts_a_last_row_with_only_its_year() -> None:
    values = readers.read_roni_table(f"{RONI_HEADER}\n{FULL_1982}\n1983")
    assert len(values) == 12
    assert {year for year, _ in values} == {1982}


@pytest.mark.parametrize(
    "token",
    [
        "−0.53",  # Unicode minus, common in HTML-derived tables
        "0.5*",  # footnote or preliminary mark
        "1,2",  # comma decimal
        "inf",
        "-inf",
        "1e-1",
        ".",
        "+",
        "0x1",
        "０.5",  # full-width digit
        "9" * 400,  # overflows to infinity
    ],
)
def test_read_roni_table_rejects_any_other_token(token: str) -> None:
    row = _roni_row(1983, [token, *["0.1"] * 11])
    message = re.escape(
        f"RONI row for 1983: {token!r} is neither a number nor a listed placeholder"
    )
    with pytest.raises(ValueError, match=message):
        readers.read_roni_table(f"{RONI_HEADER}\n{row}")


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("", "must start with a 'Year DJF JFM ... NDJ' header"),
        ("\n  \n", "must start with a 'Year DJF JFM ... NDJ' header"),
        ("1982 0.1 0.2\n" + RONI_HEADER, "must start with a 'Year DJF JFM ... NDJ' header"),
        ("Year DJF JFM", "RONI header must be"),
        ("Year JFM DJF FMA MAM AMJ MJJ JJA JAS ASO SON OND NDJ", "RONI header must be"),
        (f"{RONI_HEADER}\n1982 0.1\nYear DJF", "RONI header must be"),
        (f"{RONI_HEADER}\n1982.0 0.1", "non-integer year: '1982.0 0.1'"),
        (f"{RONI_HEADER}\n+1982 0.1", "non-integer year"),
        (f"{RONI_HEADER}\nSEAS 0.1", "non-integer year"),
        (f"{RONI_HEADER}\n1982 0.1\n1982 0.2", "RONI row for 1982 follows 1982"),
        (f"{RONI_HEADER}\n{FULL_1982}\n1984 0.2", "RONI row for 1984 follows 1982"),
        (f"{RONI_HEADER}\n{FULL_1982}\n1981 0.2", "RONI row for 1981 follows 1982"),
        (f"{RONI_HEADER}\n1982" + " 0.1" * 13, "more than 12 values"),
        (
            f"{RONI_HEADER}\n{_roni_row(1982, ['0.1'] * 11)}\n{_roni_row(1983, ['0.2'] * 12)}",
            "RONI row for 1982 has 11 values; every row but the last needs 12",
        ),
        (f"{RONI_HEADER}\n1982\n1983 0.1", "RONI row for 1982 has 0 values"),
        (RONI_HEADER, "no data rows"),
        (f"{RONI_HEADER}\n\n{RONI_HEADER}", "no data rows"),
    ],
)
def test_read_roni_table_rejects_malformed_tables(text: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        readers.read_roni_table(text)


def test_read_roni_table_keeps_a_row_of_missing_codes() -> None:
    row = _roni_row(1950, ["-99.9", "-99.99"] * 6)
    values = readers.read_roni_table(f"{RONI_HEADER}\n{row}\n1951 0.3")
    assert values == {(1951, "DJF"): 0.3}


# --- RONI HTML table (Stage A.1, 2026-10-05) -----------------------------------------------


def _roni_header_row(seasons: tuple[str, ...] = readers.RONI_SEASONS) -> str:
    cells = "".join(
        f'<th scope="col"><abbr>{s} <span class="tooltip" role="tooltip">tip {s}</span></abbr></th>'
        for s in seasons
    )
    return (
        '<tr><th class="year-cell" scope="col"><p>Year '
        '<span class="tooltip tooltip-right" role="tooltip">The year</span></p></th>'
        f"{cells}</tr>"
    )


def _roni_cell(value: str, cls: str | None = "roni-normal") -> str:
    if cls is None:
        return f"<td>{value}</td>"
    return f'<td><span class="{cls}" aria-describedby="x">{value}</span></td>'


def _roni_table(
    rows: list[tuple[int, list[str]]],
    *,
    header: str | None = None,
    trailing_header: bool = True,
) -> str:
    body = "".join(
        f'<tr><th scope="row"><p>{year}</p></th>{"".join(cells)}</tr>' for year, cells in rows
    )
    trailer = _roni_header_row() if trailing_header else ""
    return (
        '<table id="roni-v5-table2"><caption><b>RONI</b></caption><tbody>'
        f"{header or _roni_header_row()}{body}{trailer}</tbody></table>"
    )


def _roni_html(
    rows: list[tuple[int, list[str]]],
    *,
    extra: str = "",
    header: str | None = None,
    trailing_header: bool = True,
) -> str:
    table = _roni_table(rows, header=header, trailing_header=trailing_header)
    return (
        # A spanning cell in another table is no concern of the RONI reader.
        "<html><body><table id='layout'><tr><td colspan=\"3\">banner</td></tr></table>"
        '<table id="roni-v5-table" style="display:none;"><tbody></tbody></table>'
        f"{table}{extra}</body></html>"
    )


def _full_row(year: int, value: str = "0.1", cls: str = "roni-normal") -> tuple[int, list[str]]:
    return year, [_roni_cell(value, cls) for _ in readers.RONI_SEASONS]


def test_roni_html_values_and_classes() -> None:
    warm = [_roni_cell("0.5", "roni-warm") for _ in readers.RONI_SEASONS]
    last = [_roni_cell("-0.6", "roni-cold"), _roni_cell("", None), _roni_cell("", "roni-normal")]
    text = _roni_html([_full_row(1981), (1982, warm), (1983, last)])
    assert text.count('<th scope="row">') == 3  # the table also ends with a header row
    values = readers.read_roni_html(text)
    assert values[(1981, "DJF")] == 0.1
    assert values[(1982, "NDJ")] == 0.5
    assert values[(1983, "DJF")] == -0.6
    assert (1983, "JFM") not in values  # trailing empty cells of the last row are dropped
    assert readers.read_roni(text) == values
    # CPC's page starts with blank lines before its doctype; it is still HTML.
    assert readers.read_roni("\r\n\r\n<!DOCTYPE html>" + text) == values
    labels = readers.read_roni_html_classes(text)
    assert labels[(1981, "MAM")] == "neutral"
    assert labels[(1982, "SON")] == "el_nino"
    assert labels[(1983, "DJF")] == "la_nina"
    assert set(labels) == set(values)


def test_roni_html_interior_empty_cell_is_missing() -> None:
    cells = [_roni_cell("0.2") for _ in readers.RONI_SEASONS]
    cells[3] = _roni_cell("")
    text = _roni_html([(1990, cells), _full_row(1991)])
    values = readers.read_roni_html(text)
    assert (1990, "MAM") not in values
    assert values[(1990, "AMJ")] == 0.2
    assert (1990, "MAM") not in readers.read_roni_html_classes(text)


def test_roni_dispatch_reads_text_tables_too() -> None:
    text = "Year " + " ".join(readers.RONI_SEASONS) + "\n2000 " + " ".join(["0.3"] * 12)
    assert readers.read_roni(text) == readers.read_roni_table(text)


@pytest.mark.parametrize(
    ("html", "message"),
    [
        ("<html><table><tr><td>no RONI here</td></tr></table></html>", "found 0"),
        (_roni_html([_full_row(1990)]) + _roni_html([_full_row(1991)]), "found 2"),
    ],
)
def test_roni_html_needs_exactly_one_table(html: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        readers.read_roni_html(html)


@pytest.mark.parametrize(
    "seasons",
    [
        readers.RONI_SEASONS[1:] + readers.RONI_SEASONS[:1],
        readers.RONI_SEASONS[:-1],
        tuple("JAJ" if s == "JJA" else s for s in readers.RONI_SEASONS),
    ],
    ids=["rotated", "one-short", "misspelled"],
)
def test_roni_html_header_must_name_every_season_in_order(seasons: tuple[str, ...]) -> None:
    # The rewritten table always gets the canonical header, so this check of the
    # HTML header is what stops a column from being read as another season.
    text = _roni_html([_full_row(1990), _full_row(1991)], header=_roni_header_row(seasons))
    with pytest.raises(ValueError, match="found 0"):
        readers.read_roni_html(text)


@pytest.mark.parametrize(
    "cell",
    [
        _roni_cell("0.1", None),
        _roni_cell("0.6", "roni-warm roni-cold"),
        '<td><span class="roni-warm">0.</span><span class="roni-warm">6</span></td>',
    ],
    ids=["no-class", "two-classes-on-one-span", "two-spans"],
)
def test_roni_html_class_must_be_unique(cell: str) -> None:
    cells = [cell] + [_roni_cell("0.1") for _ in readers.RONI_SEASONS[1:]]
    text = _roni_html([(1990, cells)])
    assert (1990, "DJF") in readers.read_roni_html(text)
    with pytest.raises(ValueError, match="exactly one episode class"):
        readers.read_roni_html_classes(text)


def test_roni_html_class_ignores_other_span_classes() -> None:
    cells = [_roni_cell("0.6", "bold roni-warm extra")]
    cells += [_roni_cell("0.1") for _ in readers.RONI_SEASONS[1:]]
    assert readers.read_roni_html_classes(_roni_html([(1990, cells)]))[(1990, "DJF")] == "el_nino"


def test_roni_html_ignores_stray_markup() -> None:
    stray = "</table><tr><td>orphan</td></tr><td>loose</td><p>text</p>"
    nested = _roni_cell("<b>0.1</b>")
    cells = [nested] + [_roni_cell("0.1") for _ in readers.RONI_SEASONS[1:]]
    text = stray + _roni_html([(1990, cells), _full_row(1991)], extra=stray)
    assert readers.read_roni_html(text)[(1990, "DJF")] == 0.1


def test_roni_html_rejects_bad_tokens_like_the_text_reader() -> None:
    cells = [_roni_cell("0.1") for _ in readers.RONI_SEASONS]
    cells[5] = _roni_cell("1,2")
    with pytest.raises(ValueError):
        readers.read_roni_html(_roni_html([(1990, cells), _full_row(1991)]))


def test_roni_html_short_final_row_before_a_trailing_header() -> None:
    # A final year with fewer cells, followed by the repeated header CPC prints.
    text = _roni_html([_full_row(2024), (2025, [_roni_cell("0.4"), _roni_cell("0.2")])])
    values = readers.read_roni_html(text)
    assert values[(2025, "JFM")] == 0.2
    assert (2025, "FMA") not in values
    assert readers.read_roni_html_classes(text)[(2025, "DJF")] == "neutral"


def test_roni_html_interior_header_row_is_skipped() -> None:
    header_mid = _roni_html([_full_row(1990)]).replace(
        '</tr><tr><th class="year-cell"',
        "</tr>" + _roni_header_row() + '<tr><th class="year-cell"',
        1,
    )
    text = header_mid.replace(
        _roni_header_row() + "</tbody>",
        _roni_header_row()
        + '<tr><th scope="row"><p>1991</p></th>'
        + "".join(_roni_cell("0.1") for _ in readers.RONI_SEASONS)
        + "</tr></tbody>",
    )
    values = readers.read_roni_html(text)
    labels = readers.read_roni_html_classes(text)
    assert values[(1991, "NDJ")] == 0.1 and set(labels) == set(values)


def test_roni_html_final_row_without_its_end_tag() -> None:
    # CPC's page ends its latest year's row with no </tr>, straight into </tbody></table>.
    last = (2026, [_roni_cell("-0.9", "roni-cold"), _roni_cell("1.7")])
    text = _roni_html([_full_row(2025), last], trailing_header=False)
    text = text.replace("</td></tr></tbody>", "</td></tbody>")
    assert "1.7</span></td></tbody></table>" in text
    values = readers.read_roni_html(text)
    assert (values[(2026, "DJF")], values[(2026, "JFM")]) == (-0.9, 1.7)
    assert (2026, "FMA") not in values
    labels = readers.read_roni_html_classes(text)
    assert labels[(2026, "DJF")] == "la_nina" and set(labels) == set(values)


def _unclosed(cell: str) -> str:
    return cell.removesuffix("</td>")


_CELL_ENDINGS = [
    # How the last cell of the short final row ends. Text after a tag that closes
    # the cell is outside every cell (a browser moves it out of the table); were
    # the cell still open, it would join the cell and fail the one-value rule.
    pytest.param("</tr>" + _roni_header_row() + "</tbody></table>", id="trailing-header"),
    "</tbody></table>",  # as on CPC's page
    "<td></table>",  # an empty cell is a missing value
    "<th></table>",
    "<tr></table>",
    *(f"<{tag}>stray</table>" for tag in ("caption", "col", "colgroup", "tbody", "tfoot", "thead")),
    *(f"</{tag}>stray</table>" for tag in ("td", "th", "tr", "tbody", "tfoot", "thead")),
    "</table>",
]


@pytest.mark.parametrize("ending", _CELL_ENDINGS)
def test_roni_html_cells_without_end_tags_keep_their_seasons(ending: str) -> None:
    # </td>, </th> and </tr> are optional in HTML: a browser closes a cell at the
    # next cell or row, or at the end of its row, section, or table. A lost cell
    # would move the short final row's later values into earlier seasons.
    tokens = [f"{i / 10:.1f}" for i in range(12)]
    full = "".join(_unclosed(_roni_cell(token)) for token in tokens)
    last = "".join(_unclosed(_roni_cell(v, "roni-warm")) for v in ("-0.9", "-0.8", "1.7"))
    text = (
        "<html><body><table><caption>RONI</caption><tbody>"
        f'{_roni_header_row()}<tr><th scope="row"><p>2025</p>{full}'
        f'<tr><th scope="row"><p>2026</p>{last}{ending}</body></html>'
    )
    values = readers.read_roni_html(text)
    assert [values[(2025, s)] for s in readers.RONI_SEASONS] == [float(t) for t in tokens]
    assert [values.get((2026, s)) for s in readers.RONI_SEASONS[:4]] == [-0.9, -0.8, 1.7, None]
    labels = readers.read_roni_html_classes(text)
    assert set(labels) == set(values)
    assert (labels[(2025, "NDJ")], labels[(2026, "FMA")]) == ("neutral", "el_nino")


def test_roni_html_table_nested_in_an_open_layout_cell() -> None:
    # CPC nests the RONI table in a page-layout cell. That outer cell, left open
    # here, must not take or close any cell of the RONI table.
    rows = [_full_row(1990), _full_row(1991, "0.7", "roni-warm")]
    text = (
        "<html><body><table id='page'><tr><td>menu<td>"
        f"{_roni_table(rows)}footer</table></body></html>"
    )
    values = readers.read_roni_html(text)
    assert len(values) == 24 and values[(1991, "NDJ")] == 0.7
    assert readers.read_roni_html_classes(text)[(1991, "DJF")] == "el_nino"


@pytest.mark.parametrize("value", ["- 0.9", "0.1 0.2", "0.1&nbsp;0.2"])
def test_roni_html_cell_must_hold_one_value(value: str) -> None:
    # In the short final row no count check would catch a split cell: its later
    # values would move into other seasons, and '- 0.9' would lose its sign.
    text = _roni_html([_full_row(1990), (1991, [_roni_cell(value), _roni_cell("0.3")])])
    with pytest.raises(ValueError, match="must hold one value or be empty"):
        readers.read_roni_html(text)
    with pytest.raises(ValueError, match="must hold one value or be empty"):
        readers.read_roni_html_classes(text)


@pytest.mark.parametrize(
    "attrs", ['colspan="2"', 'rowspan="2"', "colspan", 'colspan="1" rowspan="3"']
)
def test_roni_html_rejects_spanning_cells(attrs: str) -> None:
    # One cell shown over two seasons would be counted once, moving every later
    # value of the short final row one season early.
    spanned = f'<td {attrs}><span class="roni-normal">0.5</span></td>'
    row = [_roni_cell("0.2"), spanned, _roni_cell("1.0")]
    text = _roni_html([_full_row(1990), (1991, row)])
    with pytest.raises(ValueError, match="span one column and one row"):
        readers.read_roni_html(text)


def test_roni_html_accepts_spans_of_one() -> None:
    one = '<td colspan="1" rowspan=" 1 "><span class="roni-normal">0.5</span></td>'
    text = _roni_html([_full_row(1990), (1991, [_roni_cell("0.2"), one])])
    assert readers.read_roni_html(text)[(1991, "JFM")] == 0.5


@pytest.mark.parametrize("minus", ["&minus;", "&#8722;", "&#x2212;"])
def test_roni_html_entity_minus_raises_like_a_unicode_minus(minus: str) -> None:
    # Character references are decoded before the strict-number check; a dropped
    # entity would silently flip the value's sign.
    cells = [_roni_cell(f"{minus}0.6", "roni-cold")]
    cells += [_roni_cell("0.1") for _ in readers.RONI_SEASONS[1:]]
    with pytest.raises(ValueError, match="neither a number nor a listed placeholder"):
        readers.read_roni_html(_roni_html([(1990, cells), _full_row(1991)]))


def test_roni_html_non_breaking_space_cell_is_missing() -> None:
    cells = [_roni_cell("0.1") for _ in readers.RONI_SEASONS]
    cells[2] = _roni_cell("&nbsp;")
    values = readers.read_roni_html(_roni_html([(1990, cells), _full_row(1991)]))
    assert (1990, "FMA") not in values and values[(1990, "MAM")] == 0.1


@pytest.mark.parametrize(
    "inner",
    [
        '<span class="tooltip">Jul Aug<br>Sep</span>0.3',
        '<span class="tooltip">a<img src="x.png">b</span>0.3',
        '<span class="tooltip">a<br/>b</span>0.3',
        '<span class="tooltip">a<wbr></span>0.3</br>',
        '0.3<span class="tooltip">a<span/>b</span>',
    ],
)
def test_roni_html_void_and_self_closing_tags_keep_cell_text(inner: str) -> None:
    # Review A.1: a void element never closes, so it must not deepen the tooltip skip.
    cells = [_roni_cell("0.1") for _ in readers.RONI_SEASONS]
    cells[7] = f'<td><span class="roni-normal">{inner}</span></td>'
    text = _roni_html([(1990, cells), _full_row(1991)])
    assert readers.read_roni_html(text)[(1990, "JAS")] == 0.3
    assert readers.read_roni_html_classes(text)[(1990, "JAS")] == "neutral"
