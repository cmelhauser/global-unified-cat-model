"""H01 Stage A provider readers: OISST, MERRA-2, ERA5, and the CPC RONI table.

Every reader returns plain NumPy float64 arrays indexed ``[lat, lon]`` in the
provider's native order, with ``np.nan`` wherever the provider marks a value
masked, fill, or absent from a GRIB bitmap. Readers never regrid, reorder,
fill, or interpolate (manifest section 3, source-support rows). NetCDF is read
with netCDF4 auto mask-and-scale. GRIB is read with the ecCodes Python API, not
cfgrib, so that every message's ``expver`` is checked: H01 accepts only final
ERA5 (``expver`` ``0001``) and stops on any other vintage.

Returned arrays are read-only, so a frozen record cannot be edited in place.
"""

from __future__ import annotations

import math
import os
from dataclasses import dataclass
from datetime import date
from itertools import pairwise
from typing import Any

import eccodes
import netCDF4
import numpy as np
from numpy.typing import NDArray

from scripts.h01 import config

Month = tuple[int, int]
FloatArray = NDArray[np.float64]

# CPC overlapping three-month seasons, in table column order.
RONI_SEASONS: tuple[str, ...] = (
    "DJF",
    "JFM",
    "FMA",
    "MAM",
    "AMJ",
    "MJJ",
    "JJA",
    "JAS",
    "ASO",
    "SON",
    "OND",
    "NDJ",
)
RONI_MISSING_VALUES: tuple[float, ...] = (-99.9, -99.99)
# MERRA-2 marks below-ground points with fill 1e15 (manifest, H01-T-SHEAR-v1).
MERRA2_FILL_VALUE = 1.0e15
ERA5_WIND_SHORT_NAMES: tuple[str, ...] = ("u", "v")
ERA5_INVARIANT_SHORT_NAMES: tuple[str, ...] = ("lsm", "z")
# GRIB1 stores grid coordinates in millidegrees.
GRIB_GRID_TOLERANCE_DEG = 1e-3

_OISST_LEADING_DIMS: tuple[tuple[str, ...], ...] = ((), ("time",), ("zlev",), ("time", "zlev"))
_MERRA2_WIND_DIMS = ("time", "lev", "lat", "lon")
_MERRA2_CONSTANT_DIMS = ("time", "lat", "lon")


class ERA5TError(Exception):
    """A GRIB message is not final ERA5: its ``expver`` is not ``0001``.

    Deliberately not a ``ValueError``: a vintage failure is a stop that is
    re-requested (manifest ERA5 vintage rule), never absorbed by a generic
    malformed-input handler.
    """


@dataclass(frozen=True, eq=False)
class OisstDay:
    """One OISST v2.1 daily analysis on its native 0.25° grid.

    Inputs to ``H01-T-OISST-D2M-v1``. ``err`` is the diagnostic analysis error
    (``D-e1``). ``ice`` is returned as read: for ``D1`` a finite value > 0 is
    ice and a masked/NaN value is no ice (*to verify* against the asset at
    Stage C).
    """

    day: date
    lats: FloatArray
    lons: FloatArray
    sst: FloatArray
    err: FloatArray
    ice: FloatArray


@dataclass(frozen=True, eq=False)
class WindMonth:
    """Monthly-mean winds at 200 and 850 hPa on one native grid (``H01-T-SHEAR-v1``)."""

    month: Month
    lats: FloatArray
    lons: FloatArray
    u200: FloatArray
    u850: FloatArray
    v200: FloatArray
    v850: FloatArray


@dataclass(frozen=True, eq=False)
class _GribField:
    short_name: str
    type_of_level: str
    level: int
    month: Month
    lats: FloatArray
    lons: FloatArray
    values: FloatArray


def _frozen(array: FloatArray) -> FloatArray:
    array.setflags(write=False)
    return array


def _to_float64(data: Any) -> FloatArray:
    """Return a writable float64 copy with every masked point set to NaN."""
    filled = np.ma.filled(np.ma.asarray(data, dtype=np.float64), np.nan)
    return np.array(filled, dtype=np.float64, copy=True)


# --- NetCDF (OISST, MERRA-2) -------------------------------------------------


def _nc_variable(ds: Any, name: str, where: str) -> Any:
    if name not in ds.variables:
        raise ValueError(f"{where}: missing variable {name!r}")
    return ds.variables[name]


def _nc_coordinate(ds: Any, name: str, where: str) -> FloatArray:
    var = _nc_variable(ds, name, where)
    if tuple(var.dimensions) != (name,):
        raise ValueError(
            f"{where}: coordinate {name!r} must be 1-D on dimension {name!r}, "
            f"got {tuple(var.dimensions)}"
        )
    return _frozen(_to_float64(var[:]))


def _nc_single_time(ds: Any, where: str) -> Any:
    """Return the file's single time stamp, decoded with its units and calendar."""
    var = _nc_variable(ds, "time", where)
    values = _to_float64(var[...]).ravel()
    if values.size != 1:
        raise ValueError(f"{where}: expected exactly one time step, found {values.size}")
    if not np.isfinite(values[0]):
        raise ValueError(f"{where}: the time value is missing")
    if "units" not in var.ncattrs():
        raise ValueError(f"{where}: variable 'time' has no units attribute")
    calendar = getattr(var, "calendar", "standard")
    return netCDF4.num2date(values[0], units=var.units, calendar=calendar)


def _oisst_field(ds: Any, name: str, shape: tuple[int, int], where: str) -> FloatArray:
    var = _nc_variable(ds, name, where)
    dims = tuple(var.dimensions)
    if dims[-2:] != ("lat", "lon") or dims[:-2] not in _OISST_LEADING_DIMS:
        raise ValueError(
            f"{where}: variable {name!r} has dimensions {dims}; expected [time,] [zlev,] lat, lon"
        )
    if any(ds.dimensions[dim].size != 1 for dim in dims[:-2]):
        raise ValueError(f"{where}: variable {name!r} has a non-singleton time/zlev dimension")
    return _frozen(_to_float64(var[...]).reshape(shape))


def read_oisst_day(path: str | os.PathLike[str]) -> OisstDay:
    """Read one OISST v2.1 daily file (``sst``, ``err``, ``ice``; ``D1``, ``D-e1``).

    Singleton ``time``/``zlev`` dimensions are squeezed; the file must hold
    exactly one time step. Packed, masked, and fill values are converted by
    netCDF4 auto mask-and-scale to float64 with NaN.
    """
    where = os.fspath(path)
    with netCDF4.Dataset(path, "r") as ds:
        ds.set_auto_maskandscale(True)
        lats = _nc_coordinate(ds, "lat", where)
        lons = _nc_coordinate(ds, "lon", where)
        stamp = _nc_single_time(ds, where)
        shape = (lats.size, lons.size)
        sst = _oisst_field(ds, "sst", shape, where)
        err = _oisst_field(ds, "err", shape, where)
        ice = _oisst_field(ds, "ice", shape, where)
    return OisstDay(
        day=date(stamp.year, stamp.month, stamp.day),
        lats=lats,
        lons=lons,
        sst=sst,
        err=err,
        ice=ice,
    )


def _merra2_values(data: Any) -> FloatArray:
    """Return MERRA-2 values with masked points and any 1e15 fill set to NaN."""
    values = _to_float64(data)
    values[np.isclose(values, MERRA2_FILL_VALUE, rtol=1e-6, atol=0.0)] = np.nan
    return _frozen(values)


def _merra2_level_index(levels: FloatArray, hpa: int, where: str) -> int:
    matches = np.flatnonzero(np.isclose(levels, hpa))
    if matches.size != 1:
        raise ValueError(f"{where}: expected exactly one {hpa} hPa level, found {matches.size}")
    return int(matches[0])


def read_merra2_month(path: str | os.PathLike[str]) -> WindMonth:
    """Read ``U``/``V`` at 200 and 850 hPa from one MERRA-2 ``instM_3d_asm_Np`` file.

    Levels are selected by value (``lev`` in hPa), never by position. Fill
    (``_FillValue``/``missing_value``, and 1e15 in any case) becomes NaN, so a
    below-ground point stays invalid (``H01-T-SHEAR-v1``).
    """
    where = os.fspath(path)
    with netCDF4.Dataset(path, "r") as ds:
        ds.set_auto_maskandscale(True)
        lats = _nc_coordinate(ds, "lat", where)
        lons = _nc_coordinate(ds, "lon", where)
        stamp = _nc_single_time(ds, where)
        levels = _nc_coordinate(ds, "lev", where)
        index = {hpa: _merra2_level_index(levels, hpa, where) for hpa in config.PRESSURE_LEVELS_HPA}
        fields: dict[tuple[str, int], FloatArray] = {}
        for name in ("U", "V"):
            var = _nc_variable(ds, name, where)
            if tuple(var.dimensions) != _MERRA2_WIND_DIMS:
                raise ValueError(
                    f"{where}: variable {name!r} has dimensions {tuple(var.dimensions)}; "
                    f"expected {_MERRA2_WIND_DIMS}"
                )
            for hpa, k in index.items():
                fields[(name, hpa)] = _merra2_values(var[0, k, :, :])
    return WindMonth(
        month=(stamp.year, stamp.month),
        lats=lats,
        lons=lons,
        u200=fields[("U", 200)],
        u850=fields[("U", 850)],
        v200=fields[("V", 200)],
        v850=fields[("V", 850)],
    )


def read_merra2_constants(
    path: str | os.PathLike[str],
) -> tuple[FloatArray, FloatArray, FloatArray, FloatArray]:
    """Read ``(lats, lons, FROCEAN, PHIS)`` from the MERRA-2 ``const_2d_asm_Nx`` file.

    Inputs to the MERRA-2 static water set and elevation guard (manifest
    section 3); fill becomes NaN as in :func:`read_merra2_month`.
    """
    where = os.fspath(path)
    with netCDF4.Dataset(path, "r") as ds:
        ds.set_auto_maskandscale(True)
        lats = _nc_coordinate(ds, "lat", where)
        lons = _nc_coordinate(ds, "lon", where)
        fields: list[FloatArray] = []
        for name in ("FROCEAN", "PHIS"):
            var = _nc_variable(ds, name, where)
            if tuple(var.dimensions) != _MERRA2_CONSTANT_DIMS:
                raise ValueError(
                    f"{where}: variable {name!r} has dimensions {tuple(var.dimensions)}; "
                    f"expected {_MERRA2_CONSTANT_DIMS}"
                )
            if ds.dimensions["time"].size != 1:
                raise ValueError(f"{where}: variable {name!r} has a non-singleton time dimension")
            fields.append(_merra2_values(var[0, :, :]))
    return lats, lons, fields[0], fields[1]


# --- GRIB (ERA5) -------------------------------------------------------------


def normalize_expver(raw: object) -> str:
    """Return ``expver`` as a 4-character zero-padded string (``1`` -> ``0001``)."""
    return str(raw).strip().zfill(4)


def _month_from_data_date(value: int, label: str) -> Month:
    try:
        stamp = date(value // 10000, value // 100 % 100, value % 100)
    except ValueError as exc:
        raise ValueError(f"{label}: invalid dataDate {value}") from exc
    return (stamp.year, stamp.month)


def _wrap180(degrees: float) -> float:
    return (degrees + 180.0) % 360.0 - 180.0


def _decode_grib_message(gid: Any, label: str) -> _GribField:
    """Decode one message; the ``expver`` check comes first, before any other check."""
    try:
        raw_expver = eccodes.codes_get_string(gid, "expver")
    except eccodes.KeyValueNotFoundError as exc:
        raise ERA5TError(
            f"{label} has no expver; final ERA5 ({config.ERA5_FINAL_EXPVER}) cannot be confirmed"
        ) from exc
    expver = normalize_expver(raw_expver)
    if expver != config.ERA5_FINAL_EXPVER:
        raise ERA5TError(
            f"{label} has expver {expver!r}; H01 accepts only final ERA5 "
            f"expver {config.ERA5_FINAL_EXPVER!r}"
        )

    grid_type = eccodes.codes_get_string(gid, "gridType")
    if grid_type != "regular_ll":
        raise ValueError(f"{label}: unsupported gridType {grid_type!r}; expected 'regular_ll'")
    if eccodes.codes_get_long(gid, "alternativeRowScanning"):
        raise ValueError(f"{label}: alternative row scanning is not supported")

    ni = eccodes.codes_get_long(gid, "Ni")
    nj = eccodes.codes_get_long(gid, "Nj")
    lat_first = eccodes.codes_get_double(gid, "latitudeOfFirstGridPointInDegrees")
    lat_last = eccodes.codes_get_double(gid, "latitudeOfLastGridPointInDegrees")
    lon_first = eccodes.codes_get_double(gid, "longitudeOfFirstGridPointInDegrees")
    lon_last = eccodes.codes_get_double(gid, "longitudeOfLastGridPointInDegrees")
    di = eccodes.codes_get_double(gid, "iDirectionIncrementInDegrees")
    dj = eccodes.codes_get_double(gid, "jDirectionIncrementInDegrees")
    j_step = dj if eccodes.codes_get_long(gid, "jScansPositively") else -dj
    i_step = -di if eccodes.codes_get_long(gid, "iScansNegatively") else di
    lats = lat_first + j_step * np.arange(nj, dtype=np.float64)
    lons = lon_first + i_step * np.arange(ni, dtype=np.float64)
    if abs(lats[-1] - lat_last) > GRIB_GRID_TOLERANCE_DEG:
        raise ValueError(
            f"{label}: latitudes from the first point and increment end at {lats[-1]}, "
            f"not at the declared last point {lat_last}"
        )
    if abs(_wrap180(lons[-1] - lon_last)) > GRIB_GRID_TOLERANCE_DEG:
        raise ValueError(
            f"{label}: longitudes from the first point and increment end at {lons[-1]}, "
            f"not at the declared last point {lon_last}"
        )

    values = np.array(eccodes.codes_get_values(gid), dtype=np.float64)
    if eccodes.codes_get_long(gid, "bitmapPresent"):
        bitmap = np.asarray(eccodes.codes_get_long_array(gid, "bitmap"))
        values[bitmap == 0] = np.nan
    if eccodes.codes_get_long(gid, "jPointsAreConsecutive"):
        grid = values.reshape(ni, nj).T
    else:
        grid = values.reshape(nj, ni)

    return _GribField(
        short_name=eccodes.codes_get_string(gid, "shortName"),
        type_of_level=eccodes.codes_get_string(gid, "typeOfLevel"),
        level=eccodes.codes_get_long(gid, "level"),
        month=_month_from_data_date(eccodes.codes_get_long(gid, "dataDate"), label),
        lats=_frozen(lats),
        lons=_frozen(lons),
        values=_frozen(np.ascontiguousarray(grid)),
    )


def _read_grib(path: str | os.PathLike[str]) -> list[_GribField]:
    """Decode every message in a GRIB file; ecCodes failures become ``ValueError``."""
    where = os.fspath(path)
    fields: list[_GribField] = []
    with open(path, "rb") as handle:
        try:
            while (gid := eccodes.codes_grib_new_from_file(handle)) is not None:
                try:
                    label = f"{where}: GRIB message {len(fields) + 1}"
                    fields.append(_decode_grib_message(gid, label))
                finally:
                    eccodes.codes_release(gid)
        except eccodes.GribInternalError as exc:
            raise ValueError(f"{where}: unreadable GRIB message {len(fields) + 1}: {exc}") from exc
    if not fields:
        raise ValueError(f"{where}: no GRIB messages")
    return fields


def _require_same_grid(field: _GribField, reference: _GribField, label: str) -> None:
    same = np.array_equal(field.lats, reference.lats) and np.array_equal(field.lons, reference.lons)
    if not same:
        raise ValueError(f"{label}: grid differs from GRIB message 1")


def _month_number(month: Month) -> int:
    return month[0] * 12 + month[1] - 1


def read_era5_winds(path: str | os.PathLike[str]) -> list[WindMonth]:
    """Read ERA5 monthly-mean ``u``/``v`` at 200/850 hPa from a GRIB file.

    Every message must be final ERA5 (``expver`` ``0001``, else
    :class:`ERA5TError`), on ``isobaricInhPa`` level 200 or 850, on one
    regular lat/lon grid shared by the whole file. Each month needs exactly
    the four fields; duplicates, missing fields, or missing months between
    the first and last month raise ``ValueError``. Months are returned sorted.
    Coordinates are the first grid point plus k increments in the message's
    scan direction; longitudes are not wrapped, so a grid crossing 360°
    stays monotonic.
    """
    where = os.fspath(path)
    fields = _read_grib(path)
    reference = fields[0]
    slots: dict[Month, dict[tuple[str, int], FloatArray]] = {}
    for number, field in enumerate(fields, start=1):
        label = f"{where}: GRIB message {number}"
        if field.short_name not in ERA5_WIND_SHORT_NAMES:
            raise ValueError(f"{label}: unexpected shortName {field.short_name!r}")
        if field.type_of_level != "isobaricInhPa":
            raise ValueError(f"{label}: unexpected typeOfLevel {field.type_of_level!r}")
        if field.level not in config.PRESSURE_LEVELS_HPA:
            raise ValueError(f"{label}: unexpected level {field.level} hPa")
        _require_same_grid(field, reference, label)
        slot = slots.setdefault(field.month, {})
        key = (field.short_name, field.level)
        if key in slot:
            raise ValueError(
                f"{label}: duplicate {field.short_name}{field.level} for month {field.month}"
            )
        slot[key] = field.values

    months = sorted(slots)
    for month in months:
        missing = [
            f"{name}{level}"
            for name in ERA5_WIND_SHORT_NAMES
            for level in config.PRESSURE_LEVELS_HPA
            if (name, level) not in slots[month]
        ]
        if missing:
            raise ValueError(f"{where}: month {month} is missing {', '.join(missing)}")
    for previous, current in pairwise(months):
        if _month_number(current) - _month_number(previous) != 1:
            raise ValueError(f"{where}: months are not contiguous between {previous} and {current}")
    return [
        WindMonth(
            month=month,
            lats=reference.lats,
            lons=reference.lons,
            u200=slots[month][("u", 200)],
            u850=slots[month][("u", 850)],
            v200=slots[month][("v", 200)],
            v850=slots[month][("v", 850)],
        )
        for month in months
    ]


def read_era5_invariants(
    path: str | os.PathLike[str],
) -> tuple[FloatArray, FloatArray, FloatArray, FloatArray]:
    """Read ``(lats, lons, land_sea_mask, geopotential)`` from an ERA5 GRIB file.

    Exactly one ``lsm`` and one ``z`` message on ``surface`` level, on one
    grid; the ``expver`` rule of :func:`read_era5_winds` applies. Inputs to the
    ERA5 static water set and elevation guard (manifest section 3).
    """
    where = os.fspath(path)
    fields = _read_grib(path)
    reference = fields[0]
    found: dict[str, FloatArray] = {}
    for number, field in enumerate(fields, start=1):
        label = f"{where}: GRIB message {number}"
        if field.short_name not in ERA5_INVARIANT_SHORT_NAMES:
            raise ValueError(f"{label}: unexpected shortName {field.short_name!r}")
        if field.type_of_level != "surface":
            raise ValueError(f"{label}: unexpected typeOfLevel {field.type_of_level!r}")
        _require_same_grid(field, reference, label)
        if field.short_name in found:
            raise ValueError(f"{label}: duplicate {field.short_name!r}")
        found[field.short_name] = field.values
    missing = [name for name in ERA5_INVARIANT_SHORT_NAMES if name not in found]
    if missing:
        raise ValueError(f"{where}: missing {', '.join(missing)}")
    return reference.lats, reference.lons, found["lsm"], found["z"]


# --- CPC RONI table (R2(b), H01-T-RONI-PHASE-v1 input) ------------------------


def _is_roni_header(tokens: list[str]) -> bool:
    if tokens[0].lower() != "year":
        return False
    if [token.upper() for token in tokens[1:]] != list(RONI_SEASONS):
        raise ValueError(
            f"RONI header must be 'Year {' '.join(RONI_SEASONS)}', got {' '.join(tokens)!r}"
        )
    return True


def _roni_value(token: str) -> float | None:
    """Return a table value, or None for a missing-value code or placeholder."""
    try:
        value = float(token)
    except ValueError:
        return None
    if not math.isfinite(value) or value in RONI_MISSING_VALUES:
        return None
    return value


def read_roni_table(text: str) -> dict[tuple[int, str], float]:
    """Parse the CPC RONI whitespace table into ``{(year, season3): value}``.

    The first non-blank row is the header ``Year DJF JFM ... NDJ`` (``Year``
    case-insensitive); an identical header may repeat. Each data row is a year
    then up to 12 values in column order. Blank lines, -99.9/-99.99 codes, and
    non-numeric placeholders are skipped. (Format *to verify* against the CPC
    asset at Stage B, ``L-RONI-02``.)
    """
    rows = [tokens for tokens in (line.split() for line in text.splitlines()) if tokens]
    if not rows or not _is_roni_header(rows[0]):
        raise ValueError("RONI table must start with a 'Year DJF JFM ... NDJ' header row")
    values: dict[tuple[int, str], float] = {}
    years: set[int] = set()
    for tokens in rows[1:]:
        if _is_roni_header(tokens):
            continue
        try:
            year = int(tokens[0])
        except ValueError as exc:
            raise ValueError(f"RONI row has a non-integer year: {' '.join(tokens)!r}") from exc
        if year in years:
            raise ValueError(f"RONI table repeats year {year}")
        if len(tokens) - 1 > len(RONI_SEASONS):
            raise ValueError(f"RONI row for {year} has more than {len(RONI_SEASONS)} values")
        years.add(year)
        for season, token in zip(RONI_SEASONS, tokens[1:]):
            value = _roni_value(token)
            if value is not None:
                values[(year, season)] = value
    if not years:
        raise ValueError("RONI table has no data rows")
    return values
