"""H01 Stage A provider readers: OISST, MERRA-2, ERA5, and the CPC RONI table.

Every reader returns plain NumPy float64 arrays indexed ``[lat, lon]`` in the
provider's native order, with ``np.nan`` wherever the provider marks a value
masked, fill, or absent from a GRIB bitmap. Readers never regrid, reorder,
fill, or interpolate (manifest section 3, source-support rows). NetCDF is read
with netCDF4 auto mask-and-scale. GRIB is read with the ecCodes Python API, not
cfgrib, so that every message's ``expver`` is checked: H01 accepts only final
ERA5 (``expver`` ``0001``) and stops on any other vintage.

ERA5 winds are streamed: :func:`iter_era5_winds` checks every message header
first and then decodes one month at a time, so the single 516-month request
file stays within the manifest's "one month per read" bound and its 2 GiB
memory ceiling (section 4, draft resource bounds).

Returned arrays are read-only, so a frozen record cannot be edited in place.
"""

from __future__ import annotations

import math
import os
import re
from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass, field
from datetime import date
from html.parser import HTMLParser
from itertools import pairwise
from typing import Any, BinaryIO, TypeVar

import eccodes
import netCDF4
import numpy as np
from numpy.typing import NDArray

from scripts.h01 import config
from scripts.h01.regime import CPC_SEASONS

Month = tuple[int, int]
FloatArray = NDArray[np.float64]
_T = TypeVar("_T")

# WindMonth's u200/v200 hold the upper (lower-pressure) configured level and
# u850/v850 the lower one; the levels themselves come only from config.
_UPPER_HPA, _LOWER_HPA = sorted(config.PRESSURE_LEVELS_HPA)

# CPC overlapping three-month seasons, in table column order: the one tuple the
# R2(b) phase rule orders seasons by, so a parsed key always names a known season.
RONI_SEASONS: tuple[str, ...] = CPC_SEASONS
RONI_MISSING_VALUES: tuple[float, ...] = (-99.9, -99.99)
# Non-numeric cells read as missing (compared case-insensitively). Any other
# token that is not a plain decimal number raises; it is never skipped.
RONI_PLACEHOLDERS: frozenset[str] = frozenset({"-", "--", "---", "NA", "N/A", "NAN", "M"})
_RONI_NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)")
_RONI_YEAR = re.compile(r"[0-9]+")
ERA5_WIND_SHORT_NAMES: tuple[str, ...] = ("u", "v")
ERA5_INVARIANT_SHORT_NAMES: tuple[str, ...] = ("lsm", "z")
# MARS labels of the manifest's ERA5 product: class ``ea`` (ERA5) and stream
# ``moda``, the monthly means of daily means that the CDS serves as
# ``monthly_averaged_reanalysis`` (ERA5 data documentation). *To verify* on the
# first delivered asset (Stage B static fields, Stage C winds).
ERA5_MARS_CLASS = "ea"
ERA5_MONTHLY_MEANS_STREAM = "moda"
# GRIB1 stores grid coordinates in millidegrees.
GRIB_GRID_TOLERANCE_DEG = 1e-3
_FULL_CIRCLE_DEG = 360.0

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
    """Monthly-mean winds at 200 and 850 hPa on one native grid (``H01-T-SHEAR-v1``).

    Both levels come from the same monthly record (one file or one month of
    GRIB messages), as ``H01-T-SHEAR-v1`` requires.
    """

    month: Month
    lats: FloatArray
    lons: FloatArray
    u200: FloatArray
    u850: FloatArray
    v200: FloatArray
    v850: FloatArray


def _wind_month(
    month: Month,
    lats: FloatArray,
    lons: FloatArray,
    fields: Mapping[tuple[str, int], FloatArray],
    u_name: str,
    v_name: str,
) -> WindMonth:
    return WindMonth(
        month=month,
        lats=lats,
        lons=lons,
        u200=fields[(u_name, _UPPER_HPA)],
        u850=fields[(u_name, _LOWER_HPA)],
        v200=fields[(v_name, _UPPER_HPA)],
        v850=fields[(v_name, _LOWER_HPA)],
    )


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
    """Return the file's single time stamp, decoded with its units and calendar.

    ``time`` must be 1-D on dimension ``time`` with one step, so every field on
    that dimension holds exactly one time step and none is selected silently.
    """
    values = _nc_coordinate(ds, "time", where)
    var = ds.variables["time"]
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
    """Return MERRA-2 values with masked points and the below-ground fill set to NaN.

    The fill (``config.MERRA2_BELOW_GROUND_FILL``, 1e15; H01-T-SHEAR-v1) is
    matched even where a file declares no fill attribute.
    """
    values = _to_float64(data)
    fill = config.MERRA2_BELOW_GROUND_FILL
    values[np.isclose(values, fill, rtol=1e-6, atol=0.0)] = np.nan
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
    below-ground point stays invalid (``H01-T-SHEAR-v1``). The ``time``
    dimension must have exactly one step.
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
    return _wind_month((stamp.year, stamp.month), lats, lons, fields, "U", "V")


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


@dataclass(frozen=True)
class _GribGrid:
    """A regular lat/lon grid: the first point plus k signed increments, in scan order."""

    ni: int
    nj: int
    lat_first: float
    lon_first: float
    lat_step: float
    lon_step: float

    def lats(self) -> FloatArray:
        return self.lat_first + self.lat_step * np.arange(self.nj, dtype=np.float64)

    def lons(self) -> FloatArray:
        return self.lon_first + self.lon_step * np.arange(self.ni, dtype=np.float64)


@dataclass(frozen=True)
class _GribHeader:
    """Everything H01 checks in one message except its values."""

    short_name: str
    type_of_level: str
    level: int
    month: Month
    grid: _GribGrid
    j_consecutive: bool


@dataclass(frozen=True)
class _GribMessage:
    """A checked message and where its bytes lie, for the one-month decode pass."""

    label: str
    offset: int
    length: int
    header: _GribHeader


def _check_expver(gid: Any, label: str) -> None:
    """Raise :class:`ERA5TError` unless the message is final ERA5 (``expver`` ``0001``)."""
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


def _read_grid(gid: Any, label: str) -> _GribGrid:
    grid_type = eccodes.codes_get_string(gid, "gridType")
    if grid_type != "regular_ll":
        raise ValueError(f"{label}: unsupported gridType {grid_type!r}; expected 'regular_ll'")
    if eccodes.codes_get_long(gid, "alternativeRowScanning"):
        raise ValueError(f"{label}: alternative row scanning is not supported")

    ni = eccodes.codes_get_long(gid, "Ni")
    nj = eccodes.codes_get_long(gid, "Nj")
    lat_last = eccodes.codes_get_double(gid, "latitudeOfLastGridPointInDegrees")
    lon_last = eccodes.codes_get_double(gid, "longitudeOfLastGridPointInDegrees")
    di = eccodes.codes_get_double(gid, "iDirectionIncrementInDegrees")
    dj = eccodes.codes_get_double(gid, "jDirectionIncrementInDegrees")
    # Footprints of a wider row would overlap, counting the same water twice.
    if ni * di > _FULL_CIRCLE_DEG + GRIB_GRID_TOLERANCE_DEG:
        raise ValueError(f"{label}: {ni} longitudes {di} degrees apart span more than 360 degrees")
    grid = _GribGrid(
        ni=ni,
        nj=nj,
        lat_first=eccodes.codes_get_double(gid, "latitudeOfFirstGridPointInDegrees"),
        lon_first=eccodes.codes_get_double(gid, "longitudeOfFirstGridPointInDegrees"),
        lat_step=dj if eccodes.codes_get_long(gid, "jScansPositively") else -dj,
        lon_step=-di if eccodes.codes_get_long(gid, "iScansNegatively") else di,
    )
    lats, lons = grid.lats(), grid.lons()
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
    return grid


def _read_header(gid: Any, label: str) -> _GribHeader:
    """Check one message's product identity and grid; its ``expver`` is checked first."""
    mars_class = eccodes.codes_get_string(gid, "class")
    stream = eccodes.codes_get_string(gid, "stream")
    if (mars_class, stream) != (ERA5_MARS_CLASS, ERA5_MONTHLY_MEANS_STREAM):
        raise ValueError(
            f"{label}: class/stream {mars_class!r}/{stream!r} is not ERA5 monthly means "
            f"({ERA5_MARS_CLASS!r}/{ERA5_MONTHLY_MEANS_STREAM!r})"
        )
    grid = _read_grid(gid, label)
    return _GribHeader(
        short_name=eccodes.codes_get_string(gid, "shortName"),
        type_of_level=eccodes.codes_get_string(gid, "typeOfLevel"),
        level=eccodes.codes_get_long(gid, "level"),
        month=_month_from_data_date(eccodes.codes_get_long(gid, "dataDate"), label),
        grid=grid,
        j_consecutive=bool(eccodes.codes_get_long(gid, "jPointsAreConsecutive")),
    )


def _scan_headers(path: str | os.PathLike[str], visit: Callable[[Any, str], _T]) -> list[_T]:
    """Apply ``visit`` to every message read headers-only (no values are decoded).

    ecCodes failures, such as a truncated message, become ``ValueError``.
    """
    where = os.fspath(path)
    results: list[_T] = []
    with open(path, "rb") as handle:
        try:
            while (gid := eccodes.codes_grib_new_from_file(handle, headers_only=True)) is not None:
                try:
                    results.append(visit(gid, f"{where}: GRIB message {len(results) + 1}"))
                finally:
                    eccodes.codes_release(gid)
        except eccodes.GribInternalError as exc:
            raise ValueError(f"{where}: unreadable GRIB message {len(results) + 1}: {exc}") from exc
    if not results:
        raise ValueError(f"{where}: no GRIB messages")
    return results


def _locate(gid: Any, label: str) -> _GribMessage:
    return _GribMessage(
        label=label,
        header=_read_header(gid, label),
        offset=eccodes.codes_get_long(gid, "offset"),
        length=eccodes.codes_get_long(gid, "totalLength"),
    )


def _scan_grib(path: str | os.PathLike[str]) -> list[_GribMessage]:
    """Check every message header, ``expver`` of all messages first.

    A vintage stop is therefore never hidden behind an earlier malformed
    message (ERA5 vintage rule).
    """
    _scan_headers(path, _check_expver)
    return _scan_headers(path, _locate)


def _decode(handle: BinaryIO, message: _GribMessage) -> FloatArray:
    """Decode one checked message from its recorded bytes; bitmap points become NaN.

    The ``expver`` and header are checked again, so a file changed after the
    header pass stops instead of yielding another field.
    """
    handle.seek(message.offset)
    data = handle.read(message.length)
    if len(data) != message.length:
        raise ValueError(f"{message.label} is truncated; the file changed after it was checked")
    try:
        gid = eccodes.codes_new_from_message(data)
        try:
            _check_expver(gid, message.label)
            if _read_header(gid, message.label) != message.header:
                raise ValueError(f"{message.label} changed after its header was checked")
            values = np.array(eccodes.codes_get_values(gid), dtype=np.float64)
            if eccodes.codes_get_long(gid, "bitmapPresent"):
                bitmap = np.asarray(eccodes.codes_get_long_array(gid, "bitmap"))
                values[bitmap == 0] = np.nan
        finally:
            eccodes.codes_release(gid)
    except eccodes.GribInternalError as exc:
        raise ValueError(f"{message.label} cannot be decoded: {exc}") from exc
    grid = message.header.grid
    if message.header.j_consecutive:
        array = values.reshape(grid.ni, grid.nj).T
    else:
        array = values.reshape(grid.nj, grid.ni)
    return _frozen(np.ascontiguousarray(array))


def _require_same_grid(message: _GribMessage, reference: _GribGrid) -> None:
    if message.header.grid != reference:
        raise ValueError(f"{message.label}: grid differs from GRIB message 1")


def _month_number(month: Month) -> int:
    return month[0] * 12 + month[1] - 1


def iter_era5_winds(path: str | os.PathLike[str]) -> Iterator[WindMonth]:
    """Stream ERA5 monthly-mean ``u``/``v`` at 200/850 hPa from a GRIB file, a month a step.

    Replaces the spec's list-returning ``read_era5_winds``: manifest section 4
    bounds ERA5 to one month per read within 2 GiB, and request payload 1 is
    one 516-month file (about 16 GiB decoded). Every check runs on headers
    only when this function is called, before any value is decoded:

    - every message's ``expver`` first (:class:`ERA5TError` unless ``0001``);
    - class ``ea``, stream ``moda`` (ERA5 ``monthly_averaged_reanalysis``);
    - one regular lat/lon grid for the whole file, at most 360° wide;
    - ``isobaricInhPa`` ``u``/``v`` at the configured levels; each month has
      exactly the four fields, no duplicates, and no month is missing between
      the first and the last.

    The returned iterator decodes only the four messages of one month per step,
    in month order, re-checking each against the file. Coordinates are the
    first grid point plus k increments in scan direction; longitudes are not
    wrapped, so a grid crossing 360° stays monotonic.
    """
    where = os.fspath(path)
    messages = _scan_grib(path)
    reference = messages[0].header.grid
    slots: dict[Month, dict[tuple[str, int], _GribMessage]] = {}
    for message in messages:
        header = message.header
        if header.short_name not in ERA5_WIND_SHORT_NAMES:
            raise ValueError(f"{message.label}: unexpected shortName {header.short_name!r}")
        if header.type_of_level != "isobaricInhPa":
            raise ValueError(f"{message.label}: unexpected typeOfLevel {header.type_of_level!r}")
        if header.level not in config.PRESSURE_LEVELS_HPA:
            raise ValueError(f"{message.label}: unexpected level {header.level} hPa")
        _require_same_grid(message, reference)
        slot = slots.setdefault(header.month, {})
        key = (header.short_name, header.level)
        if key in slot:
            raise ValueError(
                f"{message.label}: duplicate {header.short_name}{header.level} "
                f"for month {header.month}"
            )
        slot[key] = message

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
    return _stream_wind_months(path, reference, [(month, slots[month]) for month in months])


def _stream_wind_months(
    path: str | os.PathLike[str],
    grid: _GribGrid,
    plan: list[tuple[Month, dict[tuple[str, int], _GribMessage]]],
) -> Iterator[WindMonth]:
    lats, lons = _frozen(grid.lats()), _frozen(grid.lons())
    with open(path, "rb") as handle:
        for month, slot in plan:
            # No local keeps a yielded month alive while the next one is decoded.
            yield _wind_month(
                month,
                lats,
                lons,
                {key: _decode(handle, message) for key, message in slot.items()},
                *ERA5_WIND_SHORT_NAMES,
            )


def read_era5_invariants(
    path: str | os.PathLike[str],
) -> tuple[FloatArray, FloatArray, FloatArray, FloatArray]:
    """Read ``(lats, lons, land_sea_mask, geopotential)`` from an ERA5 GRIB file.

    Exactly one ``lsm`` and one ``z`` message on ``surface`` level, on one
    grid; the ``expver``, product, and grid checks of :func:`iter_era5_winds`
    apply, and all run before either field is decoded. Inputs to the ERA5
    static water set and elevation guard (manifest section 3).
    """
    where = os.fspath(path)
    messages = _scan_grib(path)
    reference = messages[0].header.grid
    found: dict[str, _GribMessage] = {}
    for message in messages:
        header = message.header
        if header.short_name not in ERA5_INVARIANT_SHORT_NAMES:
            raise ValueError(f"{message.label}: unexpected shortName {header.short_name!r}")
        if header.type_of_level != "surface":
            raise ValueError(f"{message.label}: unexpected typeOfLevel {header.type_of_level!r}")
        _require_same_grid(message, reference)
        if header.short_name in found:
            raise ValueError(f"{message.label}: duplicate {header.short_name!r}")
        found[header.short_name] = message
    missing = [name for name in ERA5_INVARIANT_SHORT_NAMES if name not in found]
    if missing:
        raise ValueError(f"{where}: missing {', '.join(missing)}")
    with open(path, "rb") as handle:
        lsm, z = (_decode(handle, found[name]) for name in ERA5_INVARIANT_SHORT_NAMES)
    return _frozen(reference.lats()), _frozen(reference.lons()), lsm, z


# --- CPC RONI table (R2(b), H01-T-RONI-PHASE-v1 input) ------------------------


def _is_roni_header(tokens: list[str]) -> bool:
    if tokens[0].lower() != "year":
        return False
    if [token.upper() for token in tokens[1:]] != list(RONI_SEASONS):
        raise ValueError(
            f"RONI header must be 'Year {' '.join(RONI_SEASONS)}', got {' '.join(tokens)!r}"
        )
    return True


def _roni_value(token: str, year: int) -> float | None:
    """Return a table value, or None for a -99.9/-99.99 code or a listed placeholder.

    Any other token that is not a finite plain decimal (a Unicode minus, a
    footnote mark, a comma decimal) raises: a silently dropped season would
    shorten or break an R2(b) phase run.
    """
    if token.upper() in RONI_PLACEHOLDERS:
        return None
    value = float(token) if _RONI_NUMBER.fullmatch(token) else math.nan
    if not math.isfinite(value):
        raise ValueError(
            f"RONI row for {year}: {token!r} is neither a number nor a listed placeholder"
        )
    return None if value in RONI_MISSING_VALUES else value


def read_roni_table(text: str) -> dict[tuple[int, str], float]:
    """Parse the CPC RONI whitespace table into ``{(year, season3): value}``.

    The first non-blank row is the header ``Year DJF JFM ... NDJ`` (``Year``
    case-insensitive); an identical header may repeat. Each data row is a year
    then its values in column order. Years must increase by one, and every row
    but the last must have all 12 cells, so a lost cell cannot shift later
    values into the wrong season. Blank lines, -99.9/-99.99 codes, and the
    :data:`RONI_PLACEHOLDERS` are skipped; any other non-numeric token raises.
    (Format *to verify* against the CPC asset at Stage B, ``L-RONI-02``.)
    """
    rows = [tokens for tokens in (line.split() for line in text.splitlines()) if tokens]
    if not rows or not _is_roni_header(rows[0]):
        raise ValueError("RONI table must start with a 'Year DJF JFM ... NDJ' header row")
    table: list[tuple[int, list[str]]] = []
    for tokens in rows[1:]:
        if _is_roni_header(tokens):
            continue
        if not _RONI_YEAR.fullmatch(tokens[0]):
            raise ValueError(f"RONI row has a non-integer year: {' '.join(tokens)!r}")
        year = int(tokens[0])
        if table and year != table[-1][0] + 1:
            raise ValueError(
                f"RONI row for {year} follows {table[-1][0]}; years must increase by one"
            )
        if len(tokens) - 1 > len(RONI_SEASONS):
            raise ValueError(f"RONI row for {year} has more than {len(RONI_SEASONS)} values")
        table.append((year, tokens[1:]))
    if not table:
        raise ValueError("RONI table has no data rows")
    for year, cells in table[:-1]:
        if len(cells) != len(RONI_SEASONS):
            raise ValueError(
                f"RONI row for {year} has {len(cells)} values; every row but the last "
                f"needs {len(RONI_SEASONS)}"
            )
    values: dict[tuple[int, str], float] = {}
    for year, cells in table:
        for season, token in zip(RONI_SEASONS, cells):
            value = _roni_value(token, year)
            if value is not None:
                values[(year, season)] = value
    return values


# CPC publishes RONI only as an HTML table (no text file is linked from its page,
# checked 2026-10-05 at Stage B). Each value sits in a span whose class is CPC's
# own episode classification, which the Stage B check compares with
# `H01-T-RONI-PHASE-v1`.
RONI_HTML_CLASSES: Mapping[str, str] = {
    "roni-warm": "el_nino",
    "roni-cold": "la_nina",
    "roni-normal": "neutral",
}
_RONI_PLACEHOLDER = "-"


# Tags that end an open cell even when its optional </td> or </th> is omitted,
# as HTML's "in cell" parsing rules close it: these start tags, and these end tags.
# HTML void elements have no end tag; inside a cell they never open anything.
_VOID_TAGS: frozenset[str] = frozenset(
    {
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "source",
        "track",
        "wbr",
    }
)
_CELL_ENDING_START_TAGS = frozenset(
    {"caption", "col", "colgroup", "tbody", "td", "tfoot", "th", "thead", "tr"}
)
_CELL_ENDING_END_TAGS = frozenset({"table", "tbody", "td", "tfoot", "th", "thead", "tr"})


@dataclass(frozen=True)
class _HtmlCell:
    text: str
    classes: tuple[str, ...]
    span: str  # the cell's colspan/rowspan attributes that are not 1, or ""


@dataclass
class _OpenCell:
    span: str
    parts: list[str] = field(default_factory=list)
    classes: list[str] = field(default_factory=list)
    open: list[str] = field(default_factory=list)
    skip_depth: int = 0


@dataclass
class _OpenTable:
    rows: list[list[_HtmlCell]] = field(default_factory=list)
    cell: _OpenCell | None = None

    def close_cell(self) -> None:
        """Add the open cell, if any, to the current row."""
        if self.cell is not None:
            text = " ".join("".join(self.cell.parts).split())
            self.rows[-1].append(_HtmlCell(text, tuple(self.cell.classes), self.cell.span))
            self.cell = None


def _cell_span(attrs: list[tuple[str, str | None]]) -> str:
    return " ".join(
        f"{name}={value!r}"
        for name, value in attrs
        if name in ("colspan", "rowspan") and (value or "").strip() != "1"
    )


class _TableCollector(HTMLParser):
    """Collect every HTML table as rows of cells, ignoring tooltip text.

    Each table, nested ones included, keeps its own open cell. A cell whose
    optional ``</td>`` or ``</th>`` is omitted closes where a browser closes
    it: at the next cell or row, or at the end of its row, section, or table.
    So no cell is lost and no later cell takes its column.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[list[list[_HtmlCell]]] = []
        self._stack: list[_OpenTable] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "table":
            self._stack.append(_OpenTable())
            return
        if not self._stack:
            return
        table = self._stack[-1]
        if tag in _CELL_ENDING_START_TAGS:
            table.close_cell()
            if tag == "tr":
                table.rows.append([])
            elif tag in ("td", "th") and table.rows:
                table.cell = _OpenCell(_cell_span(attrs))
        elif tag in _VOID_TAGS:
            return  # never opened, so it must not deepen the tooltip skip
        elif table.cell is not None:
            cell = table.cell
            classes = (dict(attrs).get("class") or "").split()
            if cell.skip_depth or "tooltip" in classes:
                cell.skip_depth += 1
            elif tag == "span":
                cell.classes.extend(c for c in classes if c in RONI_HTML_CLASSES)
            cell.open.append(tag)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        # A self-closing tag (``<br/>``, ``<col/>``, ``<span/>``) opens nothing that
        # stays open; a void one still ends a cell where HTML says so (``<col>``).
        self.handle_starttag(tag, attrs)
        if tag not in _VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if not self._stack or tag in _VOID_TAGS:
            return
        table = self._stack[-1]
        if tag in _CELL_ENDING_END_TAGS:
            table.close_cell()
            if tag == "table":
                self.tables.append(self._stack.pop().rows)
        elif table.cell is not None and table.cell.open:
            table.cell.open.pop()
            if table.cell.skip_depth:
                table.cell.skip_depth -= 1

    def handle_data(self, data: str) -> None:
        cell = self._stack[-1].cell if self._stack else None
        if cell is not None and not cell.skip_depth:
            cell.parts.append(data)


def _roni_html_table(text: str) -> list[list[_HtmlCell]]:
    """The one HTML table with a ``Year DJF ... NDJ`` header and data rows."""
    collector = _TableCollector()
    collector.feed(text)
    collector.close()
    header = ["YEAR", *RONI_SEASONS]
    found = [
        [row for row in rows if row]
        for rows in collector.tables
        if rows and [cell.text.split(" ")[0].upper() for cell in rows[0]] == header
    ]
    found = [rows for rows in found if len(rows) > 1]
    if len(found) != 1:
        raise ValueError(
            f"RONI HTML must hold exactly one 'Year DJF ... NDJ' table with data; found {len(found)}"
        )
    return found[0]


def _is_html_header(row: list[_HtmlCell]) -> bool:
    return row[0].text.split(" ")[0].upper() == "YEAR"


def _roni_html_data_rows(text: str) -> list[list[_HtmlCell]]:
    """The table's rows after its header, without trailing repeated headers.

    Every cell of the table must span one column and one row, and every cell
    returned must hold one token or none. Each cell is then exactly one token
    of the table :func:`read_roni_html` rewrites, so no cell can move a value
    into another season, even in the short final row.
    """
    table = _roni_html_table(text)
    for row in table:
        for cell in row:
            if cell.span:
                raise ValueError(
                    f"RONI HTML cell {cell.text!r} in the row starting {row[0].text!r} has "
                    f"{cell.span}; every cell must span one column and one row"
                )
    rows = table[1:]
    while rows and _is_html_header(rows[-1]):
        rows.pop()
    for row in rows:
        for cell in row:
            if " " in cell.text:
                raise ValueError(
                    f"RONI HTML cell {cell.text!r} in the row starting {row[0].text!r} "
                    "must hold one value or be empty"
                )
    return rows


def _read_roni_html_cells(
    text: str,
) -> tuple[dict[tuple[int, str], float], dict[tuple[int, str], _HtmlCell]]:
    """The RONI values, and the HTML cell of every ``(year, season3)``."""
    rows = _roni_html_data_rows(text)
    lines = ["Year " + " ".join(RONI_SEASONS)]
    lines += [" ".join(cell.text or _RONI_PLACEHOLDER for cell in row) for row in rows]
    values = read_roni_table("\n".join(lines))
    cells = {
        (int(row[0].text), season): cell
        for row in rows
        if not _is_html_header(row)  # a repeated header row, as read_roni_table allows
        for season, cell in zip(RONI_SEASONS, row[1:])
    }
    return values, cells


def read_roni_html(text: str) -> dict[tuple[int, str], float]:
    """Parse CPC's RONI HTML table into ``{(year, season3): value}``.

    The table is rewritten as the whitespace table :func:`read_roni_table`
    reads, one token per cell, so every rule of that parser applies: header
    (repeats allowed), years increasing by one, full rows except the last,
    and strict numbers. An empty cell is a missing value. Trailing repeated
    header rows are dropped first, so the final data row is the table's last
    row. A cell holding more than one token, or spanning more than one column
    or row, raises.
    """
    return _read_roni_html_cells(text)[0]


def read_roni_html_classes(text: str) -> dict[tuple[int, str], str]:
    """CPC's own episode label per ``(year, season3)``, from each value's span class.

    Used only to check `H01-T-RONI-PHASE-v1` against CPC's published
    classification at Stage B; it never feeds a result. The labels are keyed
    by exactly the keys :func:`read_roni_html` returns, each read from the
    cell that holds that value. A value cell with no or several RONI classes
    raises.
    """
    values, cells = _read_roni_html_cells(text)
    labels: dict[tuple[int, str], str] = {}
    for year, season in values:
        classes = cells[(year, season)].classes
        if len(classes) != 1:
            raise ValueError(
                f"RONI cell {year} {season} must carry exactly one episode class, "
                f"got {list(classes)}"
            )
        labels[(year, season)] = RONI_HTML_CLASSES[classes[0]]
    return labels


def read_roni(text: str) -> dict[tuple[int, str], float]:
    """Read a RONI asset: CPC's HTML table page, or the whitespace text table."""
    if text.lstrip().startswith("<"):
        return read_roni_html(text)
    return read_roni_table(text)
