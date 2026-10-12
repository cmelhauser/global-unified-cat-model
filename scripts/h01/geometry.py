"""Basin geometry, cell footprints, cell areas, and crosswalk weights (H01).

Implements the membership and weight rules of the H01 execution manifest
(docs/GF4_DP_01_EXECUTION_MANIFEST.md, section 3): conventions `B` (EPSG:4326,
longitudes in [-180, 180) with antimeridian splits, analytic spherical area,
and WGS84 ellipsoidal area as the declared sensitivity), rule 1 (cell
footprints), rule 3 (inland and isolated water), rule 4 (baseline
fractional-overlap weight), and rule 5 with R3 (centroid and full-containment
variants on the same water set). Provider arrays are never reordered or
regridded: weights are sparse (row, column) indices into the native grid.

The manifest gives the area formula only for rectilinear cells. For the
polygons that the basin cuts out of a cell, polygon edges are read as straight
in the (longitude, latitude) plane, the plane in which the EPSG:4326 basin
vertices and shapely's intersections are defined. Both area models use the
same edges.
"""

from __future__ import annotations

import functools
import math
from dataclasses import dataclass

import numpy as np
import shapely
from numpy.typing import ArrayLike, NDArray
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from shapely.geometry import Polygon
from shapely.geometry.base import BaseGeometry

from scripts._config import EARTH_RADIUS_M
from scripts.h01 import config

SPACING_TOL_DEG = 1e-6  # uniform-spacing tolerance for grid centres
# R3 tie-break: before the inside test a centre moves east by the first step and
# north by the second, much smaller one. The east step decides on every edge
# that is not a parallel (|dlon/dlat| < 1e5 holds for every basin edge), so
# longitude is [west, east) and a centre on a sloped land-path divide goes to
# the basin east of it. The north step decides only on parallels, which gives
# latitude [south, north).
CENTROID_NUDGE_EAST_DEG = 1e-7
CENTROID_NUDGE_NORTH_DEG = 1e-12

# Area models (conventions `B`): the spherical baseline and the declared WGS84
# ellipsoidal sensitivity.
SPHERICAL = config.AREA_MODEL_BASELINE
WGS84_ELLIPSOIDAL = config.AREA_MODEL_SENSITIVITY
AREA_MODELS = (SPHERICAL, WGS84_ELLIPSOIDAL)
BASELINE_AREA_MODEL = SPHERICAL
# WGS84 defining parameters (EPSG:7030; NIMA TR8350.2, 3rd ed., table 3.1).
WGS84_SEMI_MAJOR_AXIS_M = config.WGS84_SEMI_MAJOR_AXIS_M
WGS84_INVERSE_FLATTENING = config.WGS84_INVERSE_FLATTENING
_WGS84_E2 = (2.0 - 1.0 / WGS84_INVERSE_FLATTENING) / WGS84_INVERSE_FLATTENING  # f (2 - f)
_WGS84_E = math.sqrt(_WGS84_E2)
# Eight-point Gauss-Legendre rule on [0, 1] for the ellipsoidal edge integral.
_GL_X, _GL_W = np.polynomial.legendre.leggauss(8)
_EDGE_T = 0.5 * (_GL_X + 1.0)
_EDGE_W = 0.5 * _GL_W

_DPHI_EPS_RAD = 1e-15  # an edge with |dphi| at or below this is a parallel
_POLYGON_TYPE_ID = 3  # shapely type ids: 3 Polygon, 4..7 multi-part/collections
_FIRST_MULTI_TYPE_ID = 4

FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]
BoolArray = NDArray[np.bool_]


def normalize_longitude(lon: ArrayLike) -> FloatArray:
    """Map longitudes (degrees) into the half-open frame [-180, 180) (rule 1)."""
    out = np.remainder(np.asarray(lon, dtype=np.float64) + 180.0, 360.0) - 180.0
    # Rounding can land the float just below -180 on +180; fold it back.
    return np.where(out >= 180.0, out - 360.0, out)


def _axis(values: ArrayLike, name: str) -> FloatArray:
    axis = np.array(values, dtype=np.float64)
    if axis.ndim != 1 or axis.size < 2:
        raise ValueError(f"{name} must be a 1-D array of at least 2 cell centres")
    if not np.all(np.isfinite(axis)):
        raise ValueError(f"{name} must be finite")
    return axis


def _check_spacing(axis: FloatArray, spacing: float, name: str) -> float:
    steps = np.diff(axis)
    if not (np.all(steps > 0.0) or np.all(steps < 0.0)):
        raise ValueError(f"{name} must be strictly monotonic")
    spacing = float(spacing)
    if not (np.isfinite(spacing) and spacing > 0.0):
        raise ValueError(f"{name} spacing must be positive and finite")
    if np.any(np.abs(np.abs(steps) - spacing) > SPACING_TOL_DEG):
        raise ValueError(f"{name} spacing is not uniform within {SPACING_TOL_DEG} degrees")
    return spacing


@dataclass(frozen=True, eq=False)
class RegularGrid:
    """Regular latitude/longitude cell centres in provider-native order.

    Latitudes may ascend or descend and longitudes may use 0--360 or
    -180--180; geometry maps native indices to footprints and never reorders.
    """

    lats: FloatArray
    lons: FloatArray
    dlat: float
    dlon: float

    def __post_init__(self) -> None:
        lats = _axis(self.lats, "lats")
        lons = _axis(self.lons, "lons")
        dlat = _check_spacing(lats, self.dlat, "lats")
        dlon = _check_spacing(lons, self.dlon, "lons")
        if np.any(np.abs(lats) > 90.0):
            raise ValueError("lats must lie within [-90, 90]")
        if lons.size * dlon > 360.0 + SPACING_TOL_DEG * lons.size:
            raise ValueError("longitude cells overlap: nlon * dlon exceeds 360 degrees")
        lats.setflags(write=False)
        lons.setflags(write=False)
        object.__setattr__(self, "lats", lats)
        object.__setattr__(self, "lons", lons)
        object.__setattr__(self, "dlat", dlat)
        object.__setattr__(self, "dlon", dlon)

    @classmethod
    def from_centers(cls, lats: ArrayLike, lons: ArrayLike) -> RegularGrid:
        """Build a grid from 1-D centres, inferring the (positive) spacings."""
        lat = _axis(lats, "lats")
        lon = _axis(lons, "lons")
        dlat = abs(lat[-1] - lat[0]) / (lat.size - 1)
        dlon = abs(lon[-1] - lon[0]) / (lon.size - 1)
        return cls(lat, lon, float(dlat), float(dlon))

    @property
    def shape(self) -> tuple[int, int]:
        """The native (nlat, nlon) shape of fields on this grid."""
        return (int(self.lats.size), int(self.lons.size))

    @property
    def is_global(self) -> bool:
        """True when the longitudes close around the globe (nlon * dlon == 360)."""
        nlon = self.lons.size
        return bool(abs(nlon * self.dlon - 360.0) <= SPACING_TOL_DEG * nlon)


def _lat_bounds(grid: RegularGrid) -> tuple[FloatArray, FloatArray]:
    half = grid.dlat / 2.0
    south = np.clip(grid.lats - half, -90.0, 90.0)
    north = np.clip(grid.lats + half, -90.0, 90.0)
    return south, north


def _lon_pieces(
    grid: RegularGrid,
) -> tuple[FloatArray, FloatArray, FloatArray, FloatArray, BoolArray]:
    """Per column: the in-frame piece (w1, e1) and, if split at +-180, (w2, e2)."""
    half = grid.dlon / 2.0
    centre = normalize_longitude(grid.lons)
    west = centre - half
    east = centre + half
    low = west < -180.0
    high = east > 180.0
    w1 = np.where(low, -180.0, west)
    e1 = np.where(high, 180.0, east)
    w2 = np.where(low, west + 360.0, np.where(high, -180.0, np.nan))
    e2 = np.where(low, 180.0, np.where(high, east - 360.0, np.nan))
    return w1, e1, w2, e2, low | high


def cell_footprint(grid: RegularGrid, i: int, j: int) -> tuple[BaseGeometry, ...]:
    """Return cell (i, j)'s footprint rectangle(s) in the [-180, 180] plane (rule 1).

    Latitude is clipped to [-90, 90]; a footprint straddling +-180 is split
    into two rectangles (in-frame piece first) before any intersection.
    """
    nlat, nlon = grid.shape
    if not (0 <= i < nlat and 0 <= j < nlon):
        raise ValueError(f"cell index ({i}, {j}) outside grid shape {grid.shape}")
    south, north = _lat_bounds(grid)
    w1, e1, w2, e2, split = _lon_pieces(grid)
    pieces = [shapely.box(w1[j], south[i], e1[j], north[i])]
    if split[j]:
        pieces.append(shapely.box(w2[j], south[i], e2[j], north[i]))
    return tuple(pieces)


def _check_area_model(area_model: str) -> None:
    if area_model not in AREA_MODELS:
        raise ValueError(f"unknown area model: {area_model!r}; expected one of {AREA_MODELS}")


def _scale_m2(area_model: str) -> float:
    """R^2 for the sphere, a^2 for the WGS84 ellipsoid."""
    return EARTH_RADIUS_M**2 if area_model == SPHERICAL else WGS84_SEMI_MAJOR_AXIS_M**2


def _zone(phi: FloatArray, area_model: str) -> FloatArray:
    """Zone function F(phi), F(0) = 0: the area of the band from 0 to phi is scale * dlambda * F.

    Sphere: F = sin(phi). WGS84: F = q(phi) / 2 with the authalic
    q(phi) = (1 - e^2) [sin(phi) / (1 - e^2 sin^2(phi)) + atanh(e sin(phi)) / e],
    so a band's area is a^2 * dlambda * (q(phi_n) - q(phi_s)) / 2.
    """
    s = np.sin(phi)
    if area_model == SPHERICAL:
        return s
    e2 = _WGS84_E2
    q = (1.0 - e2) * (s / (1.0 - e2 * s * s) + np.arctanh(_WGS84_E * s) / _WGS84_E)
    return np.asarray(0.5 * q, dtype=np.float64)


def _rect_area_m2(
    west: ArrayLike, south: ArrayLike, east: ArrayLike, north: ArrayLike, area_model: str
) -> FloatArray:
    """Analytic rectangle area (conventions `B`).

    Spherical baseline: R^2 * dlambda * (sin phi_n - sin phi_s). WGS84
    sensitivity: a^2 * dlambda * (q(phi_n) - q(phi_s)) / 2.
    """
    dlam = np.radians(np.asarray(east, dtype=np.float64) - np.asarray(west, dtype=np.float64))
    dzone = _zone(np.radians(np.asarray(north, dtype=np.float64)), area_model) - _zone(
        np.radians(np.asarray(south, dtype=np.float64)), area_model
    )
    return np.asarray(_scale_m2(area_model) * dlam * dzone, dtype=np.float64)


def cell_area_m2(grid: RegularGrid, area_model: str = BASELINE_AREA_MODEL) -> FloatArray:
    """Analytic area of every (pole-clipped) cell footprint, shape (nlat, nlon).

    ``area_model`` is the spherical baseline or the WGS84 ellipsoidal
    sensitivity (conventions `B`).
    """
    _check_area_model(area_model)
    south, north = _lat_bounds(grid)
    row_area = _rect_area_m2(0.0, south, grid.dlon, north, area_model)
    return np.repeat(row_area[:, np.newaxis], grid.lons.size, axis=1)


def _polygon_parts(geoms: NDArray[np.object_]) -> tuple[NDArray[np.object_], IntArray]:
    """Flatten (nested) multi-part geometries to polygons with their owner index."""
    parts = geoms
    owner = np.arange(geoms.size, dtype=np.int64)
    multi = shapely.get_type_id(parts) >= _FIRST_MULTI_TYPE_ID
    while multi.any():
        sub, idx = shapely.get_parts(parts[multi], return_index=True)
        parts = np.concatenate([parts[~multi], sub])
        owner = np.concatenate([owner[~multi], owner[multi][idx]])
        multi = shapely.get_type_id(parts) >= _FIRST_MULTI_TYPE_ID
    keep = shapely.get_type_id(parts) == _POLYGON_TYPE_ID
    return parts[keep], owner[keep]


def _ring_integrals(rings: NDArray[np.object_], area_model: str) -> FloatArray:
    """|sum over edges of the Green's-theorem term int F(phi) dlambda| per ring.

    A straight (lambda, phi) edge contributes dlambda times the mean of F along
    it. Sphere (F = sin phi): dlambda * (cos phi1 - cos phi2) / dphi, evaluated
    through the exact identity cos phi1 - cos phi2 = 2 sin((phi1 + phi2) / 2)
    sin(dphi / 2), which avoids cancellation on nearly parallel edges;
    dlambda * sin(phi1) when |dphi| <= 1e-15. WGS84 (F = q / 2, no elementary
    antiderivative): the mean is an eight-point Gauss-Legendre average over the
    edge, which is exact on parallels and needs no division by dphi.
    """
    coords, ring_idx = shapely.get_coordinates(rings, return_index=True)
    lam = np.radians(coords[:, 0])
    phi = np.radians(coords[:, 1])
    same = ring_idx[1:] == ring_idx[:-1]
    phi1 = phi[:-1][same]
    phi2 = phi[1:][same]
    dlam = lam[1:][same] - lam[:-1][same]
    dphi = phi2 - phi1
    if area_model == SPHERICAL:
        sloped = np.abs(dphi) > _DPHI_EPS_RAD
        safe = np.where(sloped, dphi, 1.0)
        mean_zone = np.where(
            sloped,
            2.0 * np.sin(0.5 * (phi1 + phi2)) * np.sin(0.5 * dphi) / safe,
            np.sin(phi1),
        )
    else:
        nodes = phi1[:, np.newaxis] + dphi[:, np.newaxis] * _EDGE_T
        mean_zone = _zone(nodes, area_model) @ _EDGE_W
    sums = np.bincount(ring_idx[:-1][same], weights=dlam * mean_zone, minlength=rings.size)
    return np.abs(sums)


def _areas_m2(geoms: NDArray[np.object_], area_model: str) -> FloatArray:
    coords = shapely.get_coordinates(geoms)
    if not np.all(np.isfinite(coords)) or np.any(np.abs(coords[:, 1]) > 90.0):
        raise ValueError("geometry coordinates must be finite with latitudes in [-90, 90]")
    polys, owner = _polygon_parts(geoms)
    rings, poly_idx = shapely.get_rings(polys, return_index=True)
    ring_sum = _ring_integrals(rings, area_model)
    exterior = np.ones(rings.size, dtype=bool)
    exterior[1:] = poly_idx[1:] != poly_idx[:-1]
    signed = np.where(exterior, ring_sum, -ring_sum)
    poly_area = np.bincount(poly_idx, weights=signed, minlength=polys.size)
    total = np.bincount(owner, weights=poly_area, minlength=geoms.size)
    return np.asarray(_scale_m2(area_model) * total, dtype=np.float64)


def _geometry_area_m2(geom: BaseGeometry, area_model: str) -> float:
    if not shapely.is_geometry(geom):
        raise ValueError("area needs a shapely geometry")
    geoms = np.empty(1, dtype=object)
    geoms[0] = geom
    return float(_areas_m2(geoms, area_model)[0])


def spherical_area_m2(geom: BaseGeometry) -> float:
    """Analytic spherical area (m^2) of a planar lon/lat geometry (conventions `B`).

    Green's theorem with straight edges in the (lambda, phi) plane on a sphere of
    radius EARTH_RADIUS_M: ring area R^2 * |sum of edge terms|; polygon =
    exterior - interiors; multi-part geometries and collections sum their
    polygon parts (points and lines add nothing); empty -> 0. Exact for
    rectangles: R^2 * dlambda * (sin phi2 - sin phi1).
    """
    return _geometry_area_m2(geom, SPHERICAL)


def wgs84_area_m2(geom: BaseGeometry) -> float:
    """WGS84 ellipsoidal area (m^2): the declared area sensitivity of conventions `B`.

    Same edges and polygon rules as :func:`spherical_area_m2`, with the
    ellipsoid's area element in place of the sphere's. Exact for rectangles:
    a^2 * dlambda * (q(phi2) - q(phi1)) / 2. The whole ellipsoid is
    4 pi R_q^2, with authalic radius R_q = 6 371 007.1809 m (TR8350.2).
    """
    return _geometry_area_m2(geom, WGS84_ELLIPSOIDAL)


@functools.cache
def _basin_geometry(basin_id: str) -> BaseGeometry:
    basin = {b.basin_id: b for b in config.BASINS}[basin_id]
    exclusions = {e.exclusion_id: e for e in config.EXCLUSIONS}
    geom = shapely.union_all([Polygon(part) for part in basin.parts])
    for exclusion_id in basin.exclusions:
        geom = shapely.difference(geom, Polygon(exclusions[exclusion_id].ring))
    shapely.prepare(geom)
    return geom


def basin_geometry(basin_id: str) -> BaseGeometry:
    """Return the basin's union of parts minus its exclusions (cached per basin).

    Planar lon/lat polygons from the frozen vertex table in ``config``
    (selected basin geometry, `A1` marginal-sea exclusions); longitudes in
    [-180, 180], so ``SP`` is a two-part MultiPolygon split at the antimeridian.
    """
    if basin_id not in {b.basin_id for b in config.BASINS}:
        raise ValueError(f"unknown basin id: {basin_id!r}")
    return _basin_geometry(basin_id)


def _centre_inside(basin: BaseGeometry, lat: FloatArray, lon: FloatArray) -> BoolArray:
    x = normalize_longitude(lon) + CENTROID_NUDGE_EAST_DEG
    y = lat + CENTROID_NUDGE_NORTH_DEG
    return np.asarray(shapely.contains_xy(basin, x, y), dtype=np.bool_)


def centre_in_basin(basin_id: str, lat: ArrayLike, lon: ArrayLike) -> BoolArray:
    """R3 centre test of the ``centroid`` variant (rule 5) for cell centres in degrees.

    The longitude is normalized to [-180, 180) and the centre nudged east, then
    (far less) north, before the inside test: latitude is [south, north),
    longitude [west, east), and a centre on a land-path divide goes to the
    basin east of it.
    """
    basin = basin_geometry(basin_id)
    lats = np.asarray(lat, dtype=np.float64)
    lons = np.asarray(lon, dtype=np.float64)
    if lats.shape != lons.shape:
        raise ValueError(f"lat shape {lats.shape} != lon shape {lons.shape}")
    if not (np.all(np.isfinite(lats)) and np.all(np.isfinite(lons))):
        raise ValueError("centre coordinates must be finite")
    return _centre_inside(basin, lats, lons)


@dataclass(frozen=True)
class DroppedComponent:
    """An inland or isolated water component removed under rule 3.

    The centroid is the baseline-weight-weighted mean of the component's cell
    centres (circular mean for longitude, reported in [-180, 180)).
    """

    centroid_lat: float
    centroid_lon: float
    area_km2: float
    n_cells: int


@dataclass(frozen=True, eq=False)
class BasinWeights:
    """Sparse per-cell weights (m^2, all positive) of one basin under one variant.

    ``area_model`` names the area convention of ``weights_m2``: the spherical
    baseline or the WGS84 ellipsoidal sensitivity (conventions `B`).
    """

    rows: IntArray
    cols: IntArray
    weights_m2: FloatArray
    variant: str
    basin_id: str
    dropped_components: tuple[DroppedComponent, ...]
    area_model: str


def _overlaps(
    grid: RegularGrid, basin: BaseGeometry, water: BoolArray, area_model: str
) -> tuple[IntArray, IntArray, FloatArray, FloatArray, BoolArray]:
    """Water cells with positive footprint-basin overlap (rules 1 and 4).

    Returns rows, cols, the spherical overlap (the baseline weight, which also
    decides candidacy and rule 3), the same overlap under ``area_model``, and
    whether every footprint piece is covered by the basin.
    """
    south, north = _lat_bounds(grid)
    w1, e1, w2, e2, split = _lon_pieces(grid)
    # Bounding-box prefilter per basin part; a zero-length overlap has zero area.
    bounds = shapely.bounds(shapely.get_parts(basin))
    minx, miny, maxx, maxy = (bounds[:, k, np.newaxis] for k in range(4))
    lat_hit = (south < maxy) & (north > miny)
    with np.errstate(invalid="ignore"):
        lon_hit = ((w1 < maxx) & (e1 > minx)) | (split & (w2 < maxx) & (e2 > minx))
    candidate = np.any(lat_hit[:, :, np.newaxis] & lon_hit[:, np.newaxis, :], axis=0) & water
    rows, cols = (idx.astype(np.int64) for idx in np.nonzero(candidate))

    n = rows.size
    cell = np.concatenate([np.arange(n, dtype=np.int64), np.flatnonzero(split[cols])])
    second = np.arange(cell.size) >= n
    pc = cols[cell]
    west = np.where(second, w2[pc], w1[pc])
    east = np.where(second, e2[pc], e1[pc])
    lo = south[rows[cell]]
    hi = north[rows[cell]]
    boxes = shapely.box(west, lo, east, hi)
    covered = shapely.covers(basin, boxes)
    partial = ~covered & shapely.intersects(basin, boxes)
    pieces = shapely.intersection(boxes[partial], basin)

    def overlap(model: str) -> FloatArray:
        area = np.where(covered, _rect_area_m2(west, lo, east, hi, model), 0.0)
        area[partial] = _areas_m2(pieces, model)
        return np.bincount(cell, weights=area, minlength=n)

    sphere = overlap(SPHERICAL)
    modelled = sphere if area_model == SPHERICAL else overlap(area_model)
    uncovered = np.bincount(cell, weights=~covered, minlength=n)
    positive = sphere > 0.0
    return (
        rows[positive],
        cols[positive],
        sphere[positive],
        modelled[positive],
        (uncovered == 0)[positive],
    )


def _components(grid: RegularGrid, rows: IntArray, cols: IntArray) -> tuple[int, IntArray]:
    """8-connected components on the grid index; longitude wraps on a global grid."""
    nlat, nlon = grid.shape
    n = rows.size
    index = np.full(grid.shape, -1, dtype=np.int64)
    index[rows, cols] = np.arange(n, dtype=np.int64)
    src: list[IntArray] = []
    dst: list[IntArray] = []
    for di, dj in ((0, 1), (1, -1), (1, 0), (1, 1)):
        r2 = rows + di
        c2 = (cols + dj) % nlon if grid.is_global else cols + dj
        ok = (r2 < nlat) & (c2 >= 0) & (c2 < nlon)
        neighbour = np.full(n, -1, dtype=np.int64)
        neighbour[ok] = index[r2[ok], c2[ok]]
        hit = neighbour >= 0
        src.append(np.flatnonzero(hit))
        dst.append(neighbour[hit])
    s = np.concatenate(src)
    d = np.concatenate(dst)
    graph = coo_matrix((np.ones(s.size), (s, d)), shape=(n, n))
    count, labels = connected_components(graph, directed=False)
    return int(count), np.asarray(labels, dtype=np.int64)


def _dropped_components(
    grid: RegularGrid,
    rows: IntArray,
    cols: IntArray,
    baseline: FloatArray,
    labels: IntArray,
    count: int,
    dropped: BoolArray,
) -> tuple[DroppedComponent, ...]:
    lat = grid.lats[rows]
    lon = np.radians(normalize_longitude(grid.lons[cols]))
    area = np.bincount(labels, weights=baseline, minlength=count)
    lat_sum = np.bincount(labels, weights=baseline * lat, minlength=count)
    sin_sum = np.bincount(labels, weights=baseline * np.sin(lon), minlength=count)
    cos_sum = np.bincount(labels, weights=baseline * np.cos(lon), minlength=count)
    n_cells = np.bincount(labels, minlength=count)
    centroid_lon = normalize_longitude(np.degrees(np.arctan2(sin_sum, cos_sum)))
    return tuple(
        DroppedComponent(
            centroid_lat=float(lat_sum[k] / area[k]),
            centroid_lon=float(centroid_lon[k]),
            area_km2=float(area[k] / 1e6),
            n_cells=int(n_cells[k]),
        )
        for k in np.flatnonzero(dropped)
    )


def basin_weights(
    grid: RegularGrid,
    basin_id: str,
    water_mask: ArrayLike,
    variant: str,
    area_model: str = BASELINE_AREA_MODEL,
) -> BasinWeights:
    """Sparse crosswalk weights of one basin on one path's static water set.

    Candidates are ``water_mask`` cells whose footprint overlaps the basin with
    positive area; the baseline weight is that overlap's area with no
    minimum-overlap threshold (rule 4). Masked ``water_mask`` entries are never
    water. Candidates form 8-connected components and every component whose
    summed spherical baseline weight is below ``INLAND_COMPONENT_MIN_AREA_KM2``
    is dropped and listed (rule 3); the kept cells are the water set of all
    three variants. ``centroid`` gives the full footprint area to kept cells
    whose centre, normalized to [-180, 180) and nudged east (then, far less,
    north), lies inside the basin (R3: half-open edges; a centre on a land-path
    divide goes to the basin east of it); ``full-containment`` gives it to kept
    cells whose footprint pieces are all covered by the basin (rule 5).

    ``area_model`` selects the area convention of the weights: the spherical
    baseline or the WGS84 ellipsoidal sensitivity (conventions `B`). The
    candidates, components, dropped components, and selected cells do not
    depend on it, so the sensitivity runs on the same water set.
    """
    if variant not in config.CROSSWALK_VARIANTS:
        raise ValueError(f"unknown crosswalk variant: {variant!r}")
    _check_area_model(area_model)
    basin = basin_geometry(basin_id)
    water = np.asarray(np.ma.filled(water_mask, False))
    if water.dtype != np.bool_ or water.shape != grid.shape:
        raise ValueError(f"water_mask must be a boolean array of shape {grid.shape}")

    rows, cols, baseline, modelled, contained = _overlaps(grid, basin, water, area_model)
    count, labels = _components(grid, rows, cols)
    component_area = np.bincount(labels, weights=baseline, minlength=count)
    dropped = component_area < config.INLAND_COMPONENT_MIN_AREA_KM2 * 1e6
    kept = ~dropped[labels]

    if variant == config.BASELINE_CROSSWALK:
        select = kept
        weight = modelled
    else:
        if variant == "centroid":
            inside = _centre_inside(basin, grid.lats[rows], grid.lons[cols])
        else:
            inside = contained
        select = kept & inside
        south, north = _lat_bounds(grid)
        weight = _rect_area_m2(0.0, south[rows], grid.dlon, north[rows], area_model)

    out_rows = rows[select]
    out_cols = cols[select]
    out_weights = np.asarray(weight[select], dtype=np.float64)
    for arr in (out_rows, out_cols, out_weights):
        arr.setflags(write=False)
    return BasinWeights(
        rows=out_rows,
        cols=out_cols,
        weights_m2=out_weights,
        variant=variant,
        basin_id=basin_id,
        dropped_components=_dropped_components(grid, rows, cols, baseline, labels, count, dropped),
        area_model=area_model,
    )
