"""Tests for the H01 Stage A readers (synthetic NetCDF/GRIB in tmp_path; no data access)."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from pathlib import Path
from typing import Any

import eccodes
import netCDF4
import numpy as np
import pytest

from scripts.h01 import config, readers
from scripts.h01.readers import ERA5TError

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
    sst = np.ma.masked_array(
        [[21.5, 22.25, -1.8], [25.0, 26.75, 27.01]], mask=[[0, 0, 0], [1, 0, 0]]
    ).reshape((*lead, 2, 3))
    err = np.ma.masked_array(
        [[0.3, 0.25, 0.5], [0.0, 0.11, 0.2]], mask=[[0, 0, 0], [1, 0, 0]]
    ).reshape((*lead, 2, 3))
    ice = np.ma.masked_array(
        [[0.0, 0.0, 0.6], [0.0, 0.0, 0.0]], mask=[[1, 0, 0], [1, 1, 1]]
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


MERRA2_LEVELS = np.array([1000.0, 850.0, 500.0, 200.0, 100.0])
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


def _grib(
    *,
    short_name: str = "u",
    level: int = 200,
    type_of_level: str = "isobaricInhPa",
    data_date: int = 19820101,
    expver: str | None = "0001",
    sample: str = "regular_ll_pl_grib1",
    values: np.ndarray | None = None,
    missing: Sequence[int] = (),
    grid: dict[str, float] | None = None,
    flags: dict[str, int] | None = None,
) -> bytes:
    """Return one encoded GRIB message built from an installed ecCodes sample."""
    gid = eccodes.codes_grib_new_from_samples(sample)
    try:
        if expver is None:
            eccodes.codes_set(gid, "centre", "kwbc")  # no MARS local section
        else:
            eccodes.codes_set(gid, "centre", "ecmf")
            eccodes.codes_set(gid, "setLocalDefinition", 1)
            eccodes.codes_set(gid, "expver", expver)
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


def _wind_month(data_date: int, offset: float = 0.0, skip: Sequence[str] = ()) -> list[bytes]:
    messages = []
    for name, level, delta in (("u", 200, 0), ("u", 850, 10), ("v", 200, 20), ("v", 850, 30)):
        if f"{name}{level}" in skip:
            continue
        values = np.arange(12, dtype=np.float64) + offset + delta
        messages.append(_grib(short_name=name, level=level, data_date=data_date, values=values))
    return messages


def _write_grib(path: Path, messages: Sequence[bytes]) -> Path:
    path.write_bytes(b"".join(messages))
    return path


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
        (np.array([1000.0, 900.0, 500.0, 200.0, 100.0]), "one 850 hPa level, found 0"),
        (np.array([1000.0, 850.0, 200.0, 200.0, 100.0]), "one 200 hPa level, found 2"),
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


def _merra2_constants(
    *, frocean_dims: tuple[str, ...] = ("time", "lat", "lon"), ntime: int = 1, phis: bool = True
) -> list[VarSpec]:
    frocean = np.ma.masked_array(
        np.linspace(0.0, 1.0, 6).reshape(3, 2), mask=[[0, 0], [1, 0], [0, 0]]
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


def test_read_era5_winds_groups_and_sorts_months(tmp_path: Path) -> None:
    messages = _wind_month(19820201, offset=1000.0) + _wind_month(19820101)
    months = readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))

    assert [m.month for m in months] == [(1982, 1), (1982, 2)]
    np.testing.assert_array_equal(months[0].lats, [1.0, 0.0, -1.0])
    np.testing.assert_array_equal(months[0].lons, [0.0, 0.25, 0.5, 0.75])
    grid = np.arange(12, dtype=np.float64).reshape(3, 4)
    np.testing.assert_allclose(months[0].u200, grid, atol=1e-6)
    np.testing.assert_allclose(months[0].u850, grid + 10, atol=1e-6)
    np.testing.assert_allclose(months[0].v200, grid + 20, atol=1e-6)
    np.testing.assert_allclose(months[0].v850, grid + 30, atol=1e-6)
    np.testing.assert_allclose(months[1].u200, grid + 1000, atol=1e-6)
    assert months[1].v850.dtype == np.float64
    assert not months[1].v850.flags.writeable


def test_read_era5_winds_maps_bitmap_points_to_nan(tmp_path: Path) -> None:
    messages = _wind_month(19820101)
    messages[0] = _grib(short_name="u", level=200, missing=(1, 6))
    (month,) = readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))
    assert np.isnan(month.u200[0, 1])
    assert np.isnan(month.u200[1, 2])
    assert np.count_nonzero(np.isnan(month.u200)) == 2
    assert np.all(np.isfinite(month.u850))


def test_read_era5_winds_accepts_grib2_final_messages(tmp_path: Path) -> None:
    messages = [
        _grib(short_name=name, level=level, sample="regular_ll_pl_grib2")
        for name in ("u", "v")
        for level in (200, 850)
    ]
    (month,) = readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))
    np.testing.assert_allclose(month.v850, np.arange(12).reshape(3, 4) + 0.5, atol=1e-6)


@pytest.mark.parametrize("sample", ["regular_ll_pl_grib1", "regular_ll_pl_grib2"])
def test_read_era5_winds_rejects_era5t(tmp_path: Path, sample: str) -> None:
    messages = _wind_month(19820101)
    messages[2] = _grib(short_name="v", level=200, expver="0005", sample=sample)
    with pytest.raises(ERA5TError, match="GRIB message 3 has expver '0005'"):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_read_era5_winds_rejects_a_message_without_expver(tmp_path: Path) -> None:
    messages = _wind_month(19820101)
    messages[0] = _grib(expver=None)
    with pytest.raises(ERA5TError, match="has no expver"):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_era5t_check_precedes_every_other_check(tmp_path: Path) -> None:
    message = _grib(short_name="t", level=500, expver="0005")
    with pytest.raises(ERA5TError):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", [message]))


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
def test_read_era5_winds_rejects_unexpected_messages(
    tmp_path: Path, override: dict[str, Any], message: str
) -> None:
    messages = [*_wind_month(19820101), _grib(**{"data_date": 19820201, **override})]
    with pytest.raises(ValueError, match=message):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_read_era5_winds_rejects_duplicates(tmp_path: Path) -> None:
    messages = [*_wind_month(19820101), _grib(short_name="v", level=850)]
    with pytest.raises(ValueError, match=r"duplicate v850 for month \(1982, 1\)"):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_read_era5_winds_rejects_a_month_missing_fields(tmp_path: Path) -> None:
    messages = _wind_month(19820101) + _wind_month(19820201, skip=("u850", "v200"))
    with pytest.raises(ValueError, match=r"month \(1982, 2\) is missing u850, v200"):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_read_era5_winds_rejects_a_month_gap(tmp_path: Path) -> None:
    messages = _wind_month(19821201) + _wind_month(19830101) + _wind_month(19830301)
    with pytest.raises(ValueError, match=r"not contiguous between \(1983, 1\) and \(1983, 3\)"):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))


def test_read_era5_winds_accepts_a_year_boundary(tmp_path: Path) -> None:
    messages = _wind_month(19821201) + _wind_month(19830101)
    months = readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))
    assert [m.month for m in months] == [(1982, 12), (1983, 1)]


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
        for name in ("u", "v")
        for level in (200, 850)
    ]
    (month,) = readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))
    np.testing.assert_array_equal(month.lats, [-1.0, 0.0, 1.0])
    np.testing.assert_array_equal(month.lons, [0.75, 0.5, 0.25, 0.0])
    np.testing.assert_allclose(month.u200, np.arange(12).reshape(3, 4) + 0.5, atol=1e-6)


def test_grib_j_consecutive_points_are_laid_out_lat_by_lon(tmp_path: Path) -> None:
    messages = [
        _grib(short_name=name, level=level, flags={"jPointsAreConsecutive": 1})
        for name in ("u", "v")
        for level in (200, 850)
    ]
    (month,) = readers.read_era5_winds(_write_grib(tmp_path / "e.grib", messages))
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
        readers.read_era5_winds(path)


def test_grib_rejects_a_non_regular_grid(tmp_path: Path) -> None:
    gid = eccodes.codes_grib_new_from_samples("regular_gg_pl_grib1")
    eccodes.codes_set(gid, "centre", "ecmf")
    eccodes.codes_set(gid, "setLocalDefinition", 1)
    eccodes.codes_set(gid, "expver", "0001")
    message = bytes(eccodes.codes_get_message(gid))
    eccodes.codes_release(gid)
    with pytest.raises(ValueError, match="unsupported gridType 'regular_gg'"):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", [message]))


def test_grib_rejects_alternative_row_scanning(tmp_path: Path) -> None:
    message = _grib(sample="regular_ll_pl_grib2", flags={"alternativeRowScanning": 1})
    with pytest.raises(ValueError, match="alternative row scanning"):
        readers.read_era5_winds(_write_grib(tmp_path / "e.grib", [message]))


def test_grib_rejects_an_empty_or_non_grib_file(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="no GRIB messages"):
        readers.read_era5_winds(_write_grib(tmp_path / "empty.grib", []))
    with pytest.raises(ValueError, match="no GRIB messages"):
        readers.read_era5_invariants(_write_grib(tmp_path / "text.grib", [b"plain text only"]))
    # A stray "GRIB" marker starts a message that ecCodes cannot decode.
    with pytest.raises(ValueError, match="unreadable GRIB message 1"):
        readers.read_era5_invariants(_write_grib(tmp_path / "junk.grib", [b"not a GRIB file"]))


def test_grib_rejects_a_truncated_message(tmp_path: Path) -> None:
    first, second = _wind_month(19820101)[:2]
    path = _write_grib(tmp_path / "t.grib", [first, second[: len(second) // 2]])
    with pytest.raises(ValueError, match="unreadable GRIB message 2"):
        readers.read_era5_winds(path)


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


def test_read_era5_invariants_rejects_era5t(tmp_path: Path) -> None:
    path = _write_grib(tmp_path / "i.grib", _invariants(expver="0005"))
    with pytest.raises(ERA5TError, match="GRIB message 1 has expver '0005'"):
        readers.read_era5_invariants(path)


@pytest.mark.parametrize(
    ("messages", "message"),
    [
        (lambda: [_grib(short_name="u")], "unexpected shortName 'u'"),
        (
            lambda: [_grib(short_name="lsm", sample="regular_ll_pl_grib1", level=850)],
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


# --- RONI --------------------------------------------------------------------

RONI_HEADER = "Year  DJF  JFM  FMA  MAM  AMJ  MJJ  JJA  JAS  ASO  SON  OND  NDJ"


def test_read_roni_table_parses_values_and_skips_placeholders() -> None:
    text = "\n".join(
        [
            "",
            RONI_HEADER,
            "1982  0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0 1.1 1.2",
            "",
            "   ",
            RONI_HEADER.upper(),
            "1983  -0.53 -99.9 NA -99.99 nan -- 0 +0.5 -0.50 -99.90 inf 2.25",
            "2025  -0.7 -0.6",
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
    assert values[(2025, "DJF")] == -0.7
    assert values[(2025, "JFM")] == -0.6
    assert (2025, "FMA") not in values
    assert len(values) == 12 + 5 + 2


def test_read_roni_table_header_is_case_insensitive() -> None:
    header = "year " + " ".join(s.lower() for s in readers.RONI_SEASONS)
    assert readers.read_roni_table(f"{header}\n2000 -1.5") == {(2000, "DJF"): -1.5}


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
        (f"{RONI_HEADER}\nSEAS 0.1", "non-integer year"),
        (f"{RONI_HEADER}\n1982 0.1\n1982 0.2", "repeats year 1982"),
        (f"{RONI_HEADER}\n1982" + " 0.1" * 13, "more than 12 values"),
        (RONI_HEADER, "no data rows"),
        (f"{RONI_HEADER}\n\n{RONI_HEADER}", "no data rows"),
    ],
)
def test_read_roni_table_rejects_malformed_tables(text: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        readers.read_roni_table(text)


def test_read_roni_table_keeps_a_row_of_placeholders() -> None:
    values = readers.read_roni_table(f"{RONI_HEADER}\n1950 -99.9 -99.99\n1951 0.3")
    assert values == {(1951, "DJF"): 0.3}
