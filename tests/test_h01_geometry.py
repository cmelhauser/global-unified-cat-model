"""Tests for H01 basin geometry, footprints, areas, and crosswalk weights (synthetic)."""

from __future__ import annotations

import dataclasses
import functools
import math
import time
from itertools import pairwise

import numpy as np
import pytest
import shapely
from scipy.integrate import quad
from shapely.geometry import GeometryCollection, LineString, MultiPolygon, Point, Polygon, box

from scripts._config import EARTH_RADIUS_M
from scripts.h01 import config, geometry
from scripts.h01.geometry import (
    BasinWeights,
    DroppedComponent,
    RegularGrid,
    basin_geometry,
    basin_weights,
    cell_area_m2,
    cell_footprint,
    centre_in_basin,
    normalize_longitude,
    spherical_area_m2,
    wgs84_area_m2,
)

R2 = EARTH_RADIUS_M**2
SPHERE_M2 = 4.0 * math.pi * R2
BASELINE, CENTROID, CONTAINMENT = config.CROSSWALK_VARIANTS
SPHERICAL, WGS84 = geometry.AREA_MODELS
# WGS84 (EPSG:7030) and its published authalic radius: NIMA TR8350.2, 3rd ed.,
# "radius of sphere of equal area" R2 = 6 371 007.1809 m.
WGS84_A2 = 6_378_137.0**2
WGS84_E2 = (2.0 - 1.0 / 298.257223563) / 298.257223563
WGS84_AUTHALIC_RADIUS_M = 6_371_007.1809
ELLIPSOID_M2 = 4.0 * math.pi * WGS84_AUTHALIC_RADIUS_M**2
CLOSED_TOL_DEG = 1e-9  # closure tolerance for centres on a boundary up to float rounding


def _rect_m2(west: float, south: float, east: float, north: float) -> float:
    dsin = math.sin(math.radians(north)) - math.sin(math.radians(south))
    return R2 * math.radians(east - west) * dsin


def _wgs84_density(phi: float) -> float:
    """dA / (a^2 dlambda dphi) = M N cos(phi) / a^2 on the WGS84 ellipsoid."""
    s = math.sin(phi)
    return (1.0 - WGS84_E2) * math.cos(phi) / (1.0 - WGS84_E2 * s * s) ** 2


def _wgs84_rect_m2(west: float, south: float, east: float, north: float) -> float:
    """Ellipsoidal rectangle area by numerical quadrature (independent of the closed form)."""
    band, _ = quad(_wgs84_density, math.radians(south), math.radians(north), epsabs=0, epsrel=1e-13)
    return WGS84_A2 * math.radians(east - west) * band


def _literal_ring_m2(coords: list[tuple[float, float]]) -> float:
    """The specification's edge formula, written verbatim (reference only)."""
    lam, phi = np.radians(np.asarray(coords, dtype=float)).T
    total = 0.0
    for k in range(len(coords) - 1):
        dl = lam[k + 1] - lam[k]
        dp = phi[k + 1] - phi[k]
        if abs(dp) > 1e-15:
            total += dl * (math.cos(phi[k]) - math.cos(phi[k + 1])) / dp
        else:
            total += dl * math.sin(phi[k])
    return R2 * abs(total)


def _offset_grid(lon0: float = -179.5, descending: bool = False) -> RegularGrid:
    """Global 1-degree grid with centres on half degrees (OISST-like)."""
    lats = np.arange(-89.5, 90.0, 1.0)
    return RegularGrid.from_centers(lats[::-1] if descending else lats, lon0 + np.arange(360.0))


def _integer_grid() -> RegularGrid:
    """Global 1-degree grid with centres on whole degrees incl. poles (ERA5-like)."""
    return RegularGrid.from_centers(np.arange(90.0, -90.5, -1.0), np.arange(0.0, 360.0, 1.0))


# Provider-like global grids (source-support rows): native centres and order.
PROVIDER_GRIDS = {
    "oisst": (np.arange(-89.875, 90.0, 0.25), np.arange(0.125, 360.0, 0.25)),
    "era5": (np.arange(90.0, -90.01, -0.25), np.arange(0.0, 360.0, 0.25)),
    "merra2": (np.arange(-90.0, 90.01, 0.5), -180.0 + 0.625 * np.arange(576)),
    "integer-1deg": (np.arange(90.0, -90.5, -1.0), np.arange(0.0, 360.0, 1.0)),
}


@functools.cache
def _ownership(
    name: str,
) -> tuple[RegularGrid, dict[str, np.ndarray], dict[str, np.ndarray], np.ndarray]:
    """Centroid owners and closed (to 1e-9 deg) membership of every centre, all water.

    Returns the grid, per-basin centroid-owner masks, per-basin closed-membership
    masks, and the mask of centres in the interior of the union of all basins.
    """
    grid = RegularGrid.from_centers(*PROVIDER_GRIDS[name])
    water = _all_water(grid)
    lat2, lon2 = np.meshgrid(grid.lats, normalize_longitude(grid.lons), indexing="ij")
    band = (lat2 >= -41.0) & (lat2 <= 47.0)  # every basin lies in -40..46
    points = shapely.points(lon2[band], lat2[band])
    owners: dict[str, np.ndarray] = {}
    closed: dict[str, np.ndarray] = {}
    for basin in config.BASINS:
        weights = basin_weights(grid, basin.basin_id, water, CENTROID)
        owners[basin.basin_id] = np.zeros(grid.shape, dtype=bool)
        owners[basin.basin_id][weights.rows, weights.cols] = True
        closed[basin.basin_id] = np.zeros(grid.shape, dtype=bool)
        geom = basin_geometry(basin.basin_id)
        closed[basin.basin_id][band] = shapely.dwithin(geom, points, CLOSED_TOL_DEG)
    union = shapely.union_all([basin_geometry(b.basin_id) for b in config.BASINS])
    interior = np.zeros(grid.shape, dtype=bool)
    interior[band] = shapely.contains(union, points) & ~shapely.dwithin(
        union.boundary, points, CLOSED_TOL_DEG
    )
    return grid, owners, closed, interior


def _index(grid: RegularGrid, lat: float, lon: float) -> tuple[int, int]:
    i = int(np.flatnonzero(np.isclose(grid.lats, lat))[0])
    j = int(np.flatnonzero(np.isclose(normalize_longitude(grid.lons), normalize_longitude(lon)))[0])
    return i, j


def _cells(weights: BasinWeights) -> dict[tuple[int, int], float]:
    return {
        (int(r), int(c)): float(w)
        for r, c, w in zip(weights.rows, weights.cols, weights.weights_m2)
    }


def _all_water(grid: RegularGrid) -> np.ndarray:
    return np.ones(grid.shape, dtype=bool)


def _lake_mask(grid: RegularGrid, lake: list[tuple[float, float]]) -> np.ndarray:
    """All water except a one-cell land ring isolating the given lake cells."""
    water = _all_water(grid)
    nlon = grid.shape[1]
    cells = [_index(grid, lat, lon) for lat, lon in lake]
    for i, j in cells:
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                water[i + di, (j + dj) % nlon] = False
    for i, j in cells:
        water[i, j] = True
    return water


# --- RegularGrid -----------------------------------------------------------------


def test_from_centers_infers_spacing_and_keeps_native_order() -> None:
    lats = np.arange(90.0, -90.01, -0.25)
    lons = np.arange(0.0, 360.0, 0.25)
    grid = RegularGrid.from_centers(lats, lons)
    assert grid.dlat == 0.25 and grid.dlon == 0.25
    assert grid.shape == (721, 1440)
    assert grid.is_global
    np.testing.assert_array_equal(grid.lats, lats)
    np.testing.assert_array_equal(grid.lons, lons)
    assert grid.lats.dtype == np.float64 and not grid.lats.flags.writeable
    assert not grid.lons.flags.writeable
    with pytest.raises(dataclasses.FrozenInstanceError):
        grid.dlat = 1.0  # type: ignore[misc]


def test_merra2_like_grid_is_global() -> None:
    grid = RegularGrid.from_centers(np.arange(-90.0, 90.01, 0.5), -180.0 + 0.625 * np.arange(576))
    assert grid.shape == (361, 576) and grid.dlon == 0.625 and grid.is_global


def test_regional_grid_is_not_global() -> None:
    grid = RegularGrid.from_centers([0.5, 1.5, 2.5], [10.0, 11.0, 12.0, 13.0])
    assert grid.shape == (3, 4) and not grid.is_global


def test_spacing_tolerance_is_one_micro_degree() -> None:
    lons = np.arange(0.0, 10.0, 1.0)
    jittered = lons.copy()
    jittered[4] += 4e-7
    RegularGrid.from_centers([0.0, 1.0], jittered)
    jittered[4] += 2e-6
    with pytest.raises(ValueError, match="lons spacing is not uniform"):
        RegularGrid.from_centers([0.0, 1.0], jittered)


@pytest.mark.parametrize(
    ("lats", "lons", "message"),
    [
        (np.zeros((2, 2)), [0.0, 1.0], "lats must be a 1-D array"),
        ([0.0], [0.0, 1.0], "lats must be a 1-D array"),
        ([0.0, 1.0], [5.0], "lons must be a 1-D array"),
        ([0.0, np.nan], [0.0, 1.0], "lats must be finite"),
        ([0.0, 1.0], [0.0, np.inf], "lons must be finite"),
        ([0.0, 1.0, 0.0], [0.0, 1.0], "lats must be strictly monotonic"),
        ([0.0, 0.0], [0.0, 1.0], "lats must be strictly monotonic"),
        ([0.0, 1.0, 3.0], [0.0, 1.0], "lats spacing is not uniform"),
        ([89.0, 90.0, 91.0], [0.0, 1.0], r"lats must lie within \[-90, 90\]"),
        ([0.0, 1.0], np.arange(0.0, 361.0, 1.0), "longitude cells overlap"),
    ],
)
def test_from_centers_rejects_invalid_axes(lats: object, lons: object, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        RegularGrid.from_centers(lats, lons)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("dlat", "dlon", "message"),
    [
        (0.0, 1.0, "lats spacing must be positive"),
        (math.nan, 1.0, "lats spacing must be positive"),
        (1.0, -1.0, "lons spacing must be positive"),
        (2.0, 1.0, "lats spacing is not uniform"),
    ],
)
def test_direct_construction_is_validated(dlat: float, dlon: float, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        RegularGrid(np.array([0.0, 1.0]), np.array([0.0, 1.0]), dlat, dlon)


# --- longitudes and footprints ---------------------------------------------------


def test_normalize_longitude_half_open_frame() -> None:
    below = np.nextafter(-180.0, -np.inf)
    values = np.array([0.0, 180.0, 359.75, -180.0, 540.0, -190.0, 179.75, below])
    out = normalize_longitude(values)
    np.testing.assert_array_equal(out[:7], [0.0, -180.0, -0.25, -180.0, -180.0, 170.0, 179.75])
    assert np.all((out >= -180.0) & (out < 180.0))


def test_footprint_interior_cell() -> None:
    grid = _offset_grid()
    (piece,) = cell_footprint(grid, *_index(grid, 10.5, 20.5))
    assert piece.bounds == (20.0, 10.0, 21.0, 11.0)


def test_footprint_clipped_at_poles() -> None:
    grid = _integer_grid()
    (south_pole,) = cell_footprint(grid, grid.shape[0] - 1, 5)
    (north_pole,) = cell_footprint(grid, 0, 5)
    assert south_pole.bounds == (4.5, -90.0, 5.5, -89.5)
    assert north_pole.bounds == (4.5, 89.5, 5.5, 90.0)


def test_footprint_straddling_antimeridian_is_split() -> None:
    grid = _integer_grid()
    i, j = _index(grid, -10.0, 180.0)
    first, second = cell_footprint(grid, i, j)
    assert first.bounds == (-180.0, -10.5, -179.5, -9.5)
    assert second.bounds == (179.5, -10.5, 180.0, -9.5)
    pieces_area = spherical_area_m2(first) + spherical_area_m2(second)
    assert pieces_area == pytest.approx(cell_area_m2(grid)[i, j], rel=1e-12)

    east_overflow = RegularGrid.from_centers([0.0, 0.5], [179.3, 179.8])
    first, second = cell_footprint(east_overflow, 1, 1)
    assert first.bounds == pytest.approx((179.55, 0.25, 180.0, 0.75))
    assert second.bounds == pytest.approx((-180.0, 0.25, -179.95, 0.75))
    (whole,) = cell_footprint(east_overflow, 0, 0)
    assert whole.bounds == pytest.approx((179.05, -0.25, 179.55, 0.25))


@pytest.mark.parametrize(("i", "j"), [(-1, 0), (0, -1), (181, 0), (0, 360)])
def test_footprint_rejects_out_of_range_index(i: int, j: int) -> None:
    with pytest.raises(ValueError, match="outside grid shape"):
        cell_footprint(_integer_grid(), i, j)


# --- spherical area ----------------------------------------------------------------


@pytest.mark.parametrize(
    "rect",
    [
        (0.0, 0.0, 1.0, 1.0),
        (10.0, -30.0, 50.0, 60.0),
        (-5.0, 89.0, 5.0, 90.0),
        (179.0, -10.0, 180.0, 10.0),
        (-180.0, -90.0, 180.0, 90.0),
        (100.0, 12.5, 100.25, 12.75),
    ],
)
def test_rectangle_area_identity(rect: tuple[float, float, float, float]) -> None:
    assert spherical_area_m2(box(*rect)) == pytest.approx(_rect_m2(*rect), rel=1e-9)


def test_global_set_of_rectangles_sums_to_sphere() -> None:
    edges_lon = np.arange(-180.0, 181.0, 15.0)
    edges_lat = np.arange(-90.0, 91.0, 10.0)
    rects = [box(w, s, e, n) for w, e in pairwise(edges_lon) for s, n in pairwise(edges_lat)]
    assert sum(spherical_area_m2(r) for r in rects) == pytest.approx(SPHERE_M2, rel=1e-12)
    assert spherical_area_m2(MultiPolygon(rects)) == pytest.approx(SPHERE_M2, rel=1e-12)


def test_area_is_orientation_independent() -> None:
    ring = [(0.0, 0.0), (10.0, 0.0), (10.0, 5.0), (0.0, 5.0)]
    assert spherical_area_m2(Polygon(ring)) == spherical_area_m2(Polygon(ring[::-1]))


def test_triangle_matches_closed_form() -> None:
    # Region 0 <= phi <= a, 0 <= lambda <= a - phi has area R^2 (1 - cos a).
    a = 10.0
    tri = Polygon([(0.0, 0.0), (a, 0.0), (0.0, a)])
    expected = R2 * (1.0 - math.cos(math.radians(a)))
    assert spherical_area_m2(tri) == pytest.approx(expected, rel=1e-12)


def test_well_conditioned_edges_match_the_literal_formula() -> None:
    coords = [(-99.0, 20.0), (-97.0, 18.5), (-93.5, 17.0), (-90.5, 15.0), (-80.0, 35.0)]
    ring = [*coords, coords[0]]
    assert spherical_area_m2(Polygon(coords)) == pytest.approx(_literal_ring_m2(ring), rel=1e-12)


@pytest.mark.parametrize("dphi_rad", [2e-15, 1e-13, 1e-10])
def test_nearly_parallel_edge_is_numerically_stable(dphi_rad: float) -> None:
    # A bottom edge rising by dphi over 1 degree: exact area to first order in dphi.
    ring = [(0.0, 10.0), (1.0, 10.0 + math.degrees(dphi_rad)), (1.0, 20.0), (0.0, 20.0)]
    expected = _rect_m2(0.0, 10.0, 1.0, 20.0) - R2 * math.radians(1.0) * math.cos(
        math.radians(10.0)
    ) * (dphi_rad / 2.0)
    assert spherical_area_m2(Polygon(ring)) == pytest.approx(expected, rel=1e-13)
    # The literal (cos phi1 - cos phi2) / dphi form cancels catastrophically here.
    assert abs(_literal_ring_m2([*ring, ring[0]]) / expected - 1.0) > 1e-7


def test_polygon_with_hole_subtracts_interior() -> None:
    shell = [(0.0, 0.0), (20.0, 0.0), (20.0, 20.0), (0.0, 20.0)]
    hole = [(5.0, 5.0), (5.0, 10.0), (10.0, 10.0), (10.0, 5.0)]
    expected = _rect_m2(0.0, 0.0, 20.0, 20.0) - _rect_m2(5.0, 5.0, 10.0, 10.0)
    assert spherical_area_m2(Polygon(shell, [hole])) == pytest.approx(expected, rel=1e-12)


def test_multipart_and_collections_sum_polygon_parts() -> None:
    a = box(0.0, 0.0, 1.0, 1.0)
    b = box(30.0, -40.0, 32.0, -38.0)
    expected = _rect_m2(0.0, 0.0, 1.0, 1.0) + _rect_m2(30.0, -40.0, 32.0, -38.0)
    assert spherical_area_m2(MultiPolygon([a, b])) == pytest.approx(expected, rel=1e-12)
    collection = GeometryCollection([a, Point(5.0, 5.0), LineString([(0, 0), (9, 9)]), b])
    assert spherical_area_m2(collection) == pytest.approx(expected, rel=1e-12)
    nested = GeometryCollection([MultiPolygon([a]), GeometryCollection([b, Point(1.0, 1.0)])])
    assert spherical_area_m2(nested) == pytest.approx(expected, rel=1e-12)


@pytest.mark.parametrize(
    "geom",
    [Polygon(), GeometryCollection(), MultiPolygon(), LineString([(0, 0), (1, 1)]), Point(3, 4)],
)
def test_empty_and_non_areal_geometries_have_zero_area(geom: object) -> None:
    assert spherical_area_m2(geom) == 0.0


@pytest.mark.parametrize(
    "geom",
    [box(0.0, 80.0, 1.0, 91.0), Polygon([(0.0, 0.0), (1.0, np.nan), (1.0, 1.0)]), "POLYGON"],
)
def test_spherical_area_rejects_invalid_input(geom: object) -> None:
    with pytest.raises(ValueError):
        spherical_area_m2(geom)


# --- WGS84 ellipsoidal area (conventions `B` sensitivity) -----------------------------


def test_wgs84_parameters_reproduce_the_published_authalic_radius() -> None:
    assert geometry.WGS84_SEMI_MAJOR_AXIS_M == 6_378_137.0
    assert geometry.WGS84_INVERSE_FLATTENING == 298.257223563
    whole = wgs84_area_m2(box(-180.0, -90.0, 180.0, 90.0))
    assert whole == pytest.approx(ELLIPSOID_M2, rel=1e-10)
    north = wgs84_area_m2(box(-180.0, 0.0, 180.0, 90.0))
    assert north == pytest.approx(ELLIPSOID_M2 / 2.0, rel=1e-10)


@pytest.mark.parametrize(
    "rect",
    [
        (0.0, 0.0, 1.0, 1.0),
        (10.0, -30.0, 50.0, 60.0),
        (-5.0, 89.0, 5.0, 90.0),
        (179.0, -10.0, 180.0, 10.0),
        (100.0, 12.5, 100.25, 12.75),
        (-120.0, -40.0, -68.0, 0.0),
    ],
)
def test_wgs84_rectangle_matches_numerical_quadrature(
    rect: tuple[float, float, float, float],
) -> None:
    assert wgs84_area_m2(box(*rect)) == pytest.approx(_wgs84_rect_m2(*rect), rel=1e-11)


def test_wgs84_sloped_edges_match_numerical_quadrature() -> None:
    # Triangle 0 <= phi <= 10 deg, 0 <= lambda <= 10 deg - phi.
    top = math.radians(10.0)
    tri, _ = quad(lambda p: (top - p) * _wgs84_density(p), 0.0, top, epsabs=0, epsrel=1e-13)
    assert wgs84_area_m2(Polygon([(0.0, 0.0), (10.0, 0.0), (0.0, 10.0)])) == pytest.approx(
        WGS84_A2 * tri, rel=1e-12
    )

    # A 60-degree sloped edge from (20E, 10N) to (5E, 70N), closed along 0E.
    def width(p: float) -> float:
        return math.radians(20.0 - 15.0 * (math.degrees(p) - 10.0) / 60.0)

    lo, hi = math.radians(10.0), math.radians(70.0)
    trap, _ = quad(lambda p: width(p) * _wgs84_density(p), lo, hi, epsabs=0, epsrel=1e-13)
    quad_poly = Polygon([(0.0, 10.0), (20.0, 10.0), (5.0, 70.0), (0.0, 70.0)])
    assert wgs84_area_m2(quad_poly) == pytest.approx(WGS84_A2 * trap, rel=1e-12)
    assert wgs84_area_m2(Polygon(list(quad_poly.exterior.coords)[::-1])) == pytest.approx(
        WGS84_A2 * trap, rel=1e-12
    )


@pytest.mark.parametrize("dphi_rad", [0.0, 2e-15, 1e-13, 1e-10])
def test_wgs84_nearly_parallel_edge_is_numerically_stable(dphi_rad: float) -> None:
    ring = [(0.0, 10.0), (1.0, 10.0 + math.degrees(dphi_rad)), (1.0, 20.0), (0.0, 20.0)]
    # Exact area to first order in dphi: the rectangle minus the thin bottom triangle.
    sliver = WGS84_A2 * math.radians(1.0) * _wgs84_density(math.radians(10.0)) * dphi_rad / 2.0
    expected = _wgs84_rect_m2(0.0, 10.0, 1.0, 20.0) - sliver
    assert wgs84_area_m2(Polygon(ring)) == pytest.approx(expected, rel=1e-12)


def test_wgs84_holes_parts_and_empty_geometries() -> None:
    shell = [(0.0, 0.0), (20.0, 0.0), (20.0, 20.0), (0.0, 20.0)]
    hole = [(5.0, 5.0), (5.0, 10.0), (10.0, 10.0), (10.0, 5.0)]
    expected = _wgs84_rect_m2(0.0, 0.0, 20.0, 20.0) - _wgs84_rect_m2(5.0, 5.0, 10.0, 10.0)
    assert wgs84_area_m2(Polygon(shell, [hole])) == pytest.approx(expected, rel=1e-12)
    parts = MultiPolygon([box(0.0, 0.0, 1.0, 1.0), box(30.0, -40.0, 32.0, -38.0)])
    expected = _wgs84_rect_m2(0.0, 0.0, 1.0, 1.0) + _wgs84_rect_m2(30.0, -40.0, 32.0, -38.0)
    assert wgs84_area_m2(parts) == pytest.approx(expected, rel=1e-12)
    assert wgs84_area_m2(Polygon()) == 0.0
    assert wgs84_area_m2(LineString([(0, 0), (1, 1)])) == 0.0


@pytest.mark.parametrize("geom", [box(0.0, 80.0, 1.0, 91.0), "POLYGON"])
def test_wgs84_area_rejects_invalid_input(geom: object) -> None:
    with pytest.raises(ValueError):
        wgs84_area_m2(geom)


# --- cell areas --------------------------------------------------------------------


@pytest.mark.parametrize(
    "grid",
    [
        _offset_grid(),
        _offset_grid(lon0=0.5, descending=True),
        _integer_grid(),
        RegularGrid.from_centers(np.arange(-90.0, 90.01, 0.5), -180.0 + 0.625 * np.arange(576)),
    ],
)
def test_global_cell_areas_sum_to_sphere(grid: RegularGrid) -> None:
    areas = cell_area_m2(grid)
    assert areas.shape == grid.shape
    assert np.all(areas > 0.0)
    assert float(areas.sum()) == pytest.approx(SPHERE_M2, rel=1e-12)


def test_cell_area_matches_footprint_area() -> None:
    grid = _integer_grid()
    areas = cell_area_m2(grid)
    ellipsoidal = cell_area_m2(grid, WGS84)
    for i, j in [(0, 0), (90, 180), (45, 10), (180, 359), (100, 0)]:
        pieces = cell_footprint(grid, i, j)
        assert sum(spherical_area_m2(p) for p in pieces) == pytest.approx(areas[i, j], rel=1e-12)
        assert sum(wgs84_area_m2(p) for p in pieces) == pytest.approx(ellipsoidal[i, j], rel=1e-12)
    np.testing.assert_array_equal(areas[:, 0], areas[:, 123])
    np.testing.assert_array_equal(cell_area_m2(grid, SPHERICAL), areas)


@pytest.mark.parametrize("name", list(PROVIDER_GRIDS))
def test_wgs84_cell_areas_sum_to_the_ellipsoid(name: str) -> None:
    grid = RegularGrid.from_centers(*PROVIDER_GRIDS[name])
    areas = cell_area_m2(grid, WGS84)
    assert areas.shape == grid.shape and np.all(areas > 0.0)
    assert float(areas.sum()) == pytest.approx(ELLIPSOID_M2, rel=1e-10)
    # The sensitivity moves a cell's area by under 1% (about -0.45% at the equator).
    ratio = areas / cell_area_m2(grid)
    assert np.all(np.abs(ratio - 1.0) < 0.01)


def test_unknown_area_model_is_rejected() -> None:
    grid = _offset_grid()
    with pytest.raises(ValueError, match="unknown area model"):
        cell_area_m2(grid, "ellipsoid")
    with pytest.raises(ValueError, match="unknown area model"):
        basin_weights(grid, "NA", _all_water(grid), BASELINE, area_model="WGS84")


# --- basin geometry ----------------------------------------------------------------


def test_basin_geometries_are_valid_and_cached() -> None:
    for basin in config.BASINS:
        geom = basin_geometry(basin.basin_id)
        assert geom.is_valid and geom.area > 0.0
        assert basin_geometry(basin.basin_id) is geom
        minx, miny, maxx, maxy = geom.bounds
        assert minx >= -180.0 and maxx <= 180.0
        assert miny >= -90.0 and maxy <= 90.0


def test_south_pacific_is_split_at_the_antimeridian() -> None:
    sp = basin_geometry("SP")
    assert isinstance(sp, MultiPolygon) and len(sp.geoms) == 2
    assert sorted(p.bounds for p in sp.geoms) == [
        (-180.0, -40.0, -120.0, 0.0),
        (135.0, -40.0, 180.0, 0.0),
    ]
    expected = _rect_m2(0.0, -40.0, 105.0, 0.0)
    assert spherical_area_m2(sp) == pytest.approx(expected, rel=1e-12)


@pytest.mark.parametrize(
    ("basin_id", "lon", "lat", "inside"),
    [
        ("NI", 65.0, 15.0, True),
        ("NI", 41.0, 20.0, False),  # Red Sea
        ("NI", 50.0, 27.0, False),  # Persian Gulf
        ("NI", 45.0, 12.0, True),  # Gulf of Aden stays in
        ("MED", 15.0, 35.0, True),
        ("MED", -3.0, 44.0, False),  # Bay of Biscay
        ("MED", 33.0, 43.0, False),  # Black Sea
        ("WNP", 150.0, 20.0, True),
        ("ENP", -150.0, 20.0, True),
        ("NA", -50.0, 20.0, True),
    ],
)
def test_exclusions_are_removed(basin_id: str, lon: float, lat: float, inside: bool) -> None:
    assert bool(basin_geometry(basin_id).contains(Point(lon, lat))) == inside


def test_basin_area_subtracts_exclusions() -> None:
    hosts = {"NI": ("RED_SEA", "PERSIAN_GULF"), "MED": ("BAY_OF_BISCAY", "BLACK_SEA_MARMARA_AZOV")}
    rings = {e.exclusion_id: Polygon(e.ring) for e in config.EXCLUSIONS}
    for basin in config.BASINS:
        if basin.basin_id not in hosts:
            continue
        whole = spherical_area_m2(shapely.union_all([Polygon(p) for p in basin.parts]))
        removed = sum(spherical_area_m2(rings[x]) for x in hosts[basin.basin_id])
        expected = whole - removed
        assert spherical_area_m2(basin_geometry(basin.basin_id)) == pytest.approx(
            expected, rel=1e-12
        )


@pytest.mark.parametrize("basin_id", ["XX", "na", "", "RED_SEA"])
def test_unknown_basin_is_rejected(basin_id: str) -> None:
    with pytest.raises(ValueError, match="unknown basin id"):
        basin_geometry(basin_id)


# --- basin weights -----------------------------------------------------------------


@pytest.mark.parametrize(
    "grid",
    [_offset_grid(), _offset_grid(lon0=0.5, descending=True), _integer_grid()],
    ids=["offset-180", "offset-0360-descending", "integer-0360"],
)
def test_baseline_weights_partition_every_basin(grid: RegularGrid) -> None:
    water = _all_water(grid)
    for basin in config.BASINS:
        weights = basin_weights(grid, basin.basin_id, water, BASELINE)
        area = spherical_area_m2(basin_geometry(basin.basin_id))
        assert float(weights.weights_m2.sum()) == pytest.approx(area, rel=1e-9)
        assert weights.basin_id == basin.basin_id and weights.variant == BASELINE
        assert weights.area_model == SPHERICAL
        assert weights.dropped_components == ()
        assert np.all(weights.weights_m2 > 0.0)
        assert weights.rows.dtype == np.int64 and weights.cols.dtype == np.int64
        assert weights.weights_m2.dtype == np.float64
        assert not weights.weights_m2.flags.writeable
        flat = weights.rows * grid.shape[1] + weights.cols
        assert np.all(np.diff(flat) > 0)  # unique, row-major
        # WGS84 sensitivity: same cells, weights partition the ellipsoidal basin area.
        ellipsoidal = basin_weights(grid, basin.basin_id, water, BASELINE, area_model=WGS84)
        assert ellipsoidal.area_model == WGS84
        np.testing.assert_array_equal(ellipsoidal.rows, weights.rows)
        np.testing.assert_array_equal(ellipsoidal.cols, weights.cols)
        assert np.all(ellipsoidal.weights_m2 > 0.0)
        wgs84_area = wgs84_area_m2(basin_geometry(basin.basin_id))
        assert float(ellipsoidal.weights_m2.sum()) == pytest.approx(wgs84_area, rel=1e-9)


def test_global_quarter_degree_grid_is_fast() -> None:
    grid = RegularGrid.from_centers(np.arange(90.0, -90.01, -0.25), np.arange(0.0, 360.0, 0.25))
    water = _all_water(grid)
    for basin_id in ("SP", "NA"):
        for variant in config.CROSSWALK_VARIANTS:
            start = time.perf_counter()
            weights = basin_weights(grid, basin_id, water, variant)
            assert time.perf_counter() - start < 60.0
            assert weights.weights_m2.size > 60_000
        area = spherical_area_m2(basin_geometry(basin_id))
        baseline = basin_weights(grid, basin_id, water, BASELINE)
        assert float(baseline.weights_m2.sum()) == pytest.approx(area, rel=1e-9)


@pytest.mark.parametrize("area_model", [SPHERICAL, WGS84])
def test_fractional_weights_never_exceed_cell_area_and_basins_do_not_overlap(
    area_model: str,
) -> None:
    grid = _integer_grid()
    water = _all_water(grid)
    total = np.zeros(grid.shape)
    centroid_hits = np.zeros(grid.shape, dtype=int)
    for basin in config.BASINS:
        base = basin_weights(grid, basin.basin_id, water, BASELINE, area_model=area_model)
        np.add.at(total, (base.rows, base.cols), base.weights_m2)
        cen = basin_weights(grid, basin.basin_id, water, CENTROID, area_model=area_model)
        np.add.at(centroid_hits, (cen.rows, cen.cols), 1)
    assert np.all(total <= cell_area_m2(grid, area_model) * (1.0 + 1e-12))
    # R3: half-open edges put every centre in at most one basin.
    assert centroid_hits.max() == 1


def test_lake_component_is_dropped_and_listed() -> None:
    grid = _offset_grid()
    lake = [(-17.5, 80.5), (-17.5, 81.5)]
    water = _lake_mask(grid, lake)
    results = {v: basin_weights(grid, "SI", water, v) for v in config.CROSSWALK_VARIANTS}
    lake_cells = {_index(grid, lat, lon) for lat, lon in lake}
    expected_area = sum(_rect_m2(lon - 0.5, lat - 0.5, lon + 0.5, lat + 0.5) for lat, lon in lake)
    for weights in results.values():
        (dropped,) = weights.dropped_components
        assert dropped.n_cells == 2
        assert dropped.area_km2 == pytest.approx(expected_area / 1e6, rel=1e-12)
        assert dropped.area_km2 < config.INLAND_COMPONENT_MIN_AREA_KM2
        assert dropped.centroid_lat == pytest.approx(-17.5)
        assert dropped.centroid_lon == pytest.approx(81.0)
        assert lake_cells.isdisjoint(_cells(weights))
    assert results[CENTROID].dropped_components == results[BASELINE].dropped_components
    assert results[CONTAINMENT].dropped_components == results[BASELINE].dropped_components
    with pytest.raises(dataclasses.FrozenInstanceError):
        dropped.n_cells = 3  # type: ignore[misc]
    # The WGS84 sensitivity keeps the same water set and the same (spherical) record.
    for variant, weights in results.items():
        ellipsoidal = basin_weights(grid, "SI", water, variant, area_model=WGS84)
        assert ellipsoidal.dropped_components == weights.dropped_components
        assert set(_cells(ellipsoidal)) == set(_cells(weights))


@pytest.mark.parametrize("between", [0.25, 0.5, 0.75])
def test_rule_3_thresholds_spherical_areas_under_both_area_models(
    monkeypatch: pytest.MonkeyPatch, between: float
) -> None:
    # Conventions B and rule 7: the WGS84 sensitivity runs on the spherical baseline's
    # water set, so a component whose spherical and ellipsoidal areas lie on opposite
    # sides of the rule 3 threshold is kept (or dropped) under both area models alike.
    grid = _offset_grid()
    lake = [(-17.5, 80.5), (-17.5, 81.5)]
    water = _lake_mask(grid, lake)
    spherical = sum(_rect_m2(lon - 0.5, lat - 0.5, lon + 0.5, lat + 0.5) for lat, lon in lake)
    ellipsoidal = sum(
        _wgs84_rect_m2(lon - 0.5, lat - 0.5, lon + 0.5, lat + 0.5) for lat, lon in lake
    )
    assert ellipsoidal < spherical  # this lake lies where the ellipsoid's cells are smaller
    threshold_m2 = ellipsoidal + between * (spherical - ellipsoidal)
    monkeypatch.setattr(config, "INLAND_COMPONENT_MIN_AREA_KM2", threshold_m2 / 1e6)
    lake_cells = {_index(grid, lat, lon) for lat, lon in lake}
    for variant in config.CROSSWALK_VARIANTS:
        sphere = basin_weights(grid, "SI", water, variant)
        ellipsoid = basin_weights(grid, "SI", water, variant, area_model=WGS84)
        assert sphere.dropped_components == ellipsoid.dropped_components == ()
        np.testing.assert_array_equal(sphere.rows, ellipsoid.rows)
        np.testing.assert_array_equal(sphere.cols, ellipsoid.cols)
        assert lake_cells <= set(_cells(sphere)) and lake_cells <= set(_cells(ellipsoid))


@pytest.mark.parametrize("grid", [_integer_grid(), _offset_grid()], ids=["descending", "ascending"])
@pytest.mark.parametrize(("dlat", "dlon"), [(1, 1), (1, -1), (-1, 1), (-1, -1)])
def test_water_joined_only_at_a_corner_is_kept(grid: RegularGrid, dlat: int, dlon: int) -> None:
    # Rule 3 groups water into 8-connected components: a one-cell bay that meets the
    # open sea only diagonally belongs to the main component and keeps its weight.
    lat, lon = (-20.0, 60.0) if grid.lats[0] > 0 else (-20.5, 60.5)
    water = _lake_mask(grid, [(lat, lon)])
    assert basin_weights(grid, "SI", water, BASELINE).dropped_components  # isolated: dropped
    water[_index(grid, lat + dlat, lon + dlon)] = True  # reopen one corner only
    bay = _index(grid, lat, lon)
    full = cell_area_m2(grid)[bay]
    for variant in config.CROSSWALK_VARIANTS:
        weights = basin_weights(grid, "SI", water, variant)
        assert weights.dropped_components == ()
        assert _cells(weights)[bay] == pytest.approx(full, rel=1e-12)


@pytest.mark.parametrize("area_model", [SPHERICAL, WGS84])
def test_variants_share_the_kept_water_set(area_model: str) -> None:
    grid = _integer_grid()
    water = _lake_mask(grid, [(-20.0, 60.0)])
    water[_index(grid, -10.0, 70.0)] = False  # a land cell inside the basin
    base = _cells(basin_weights(grid, "SI", water, BASELINE, area_model=area_model))
    cen = _cells(basin_weights(grid, "SI", water, CENTROID, area_model=area_model))
    con = _cells(basin_weights(grid, "SI", water, CONTAINMENT, area_model=area_model))
    assert set(cen) <= set(base) and set(con) <= set(base)
    for cell in [_index(grid, -20.0, 60.0), _index(grid, -10.0, 70.0)]:
        assert cell not in base and cell not in cen and cell not in con
    full = cell_area_m2(grid, area_model)
    for (i, j), w in {**cen, **con}.items():
        assert w == pytest.approx(full[i, j], rel=1e-15)
    for i, j in con:
        assert base[i, j] == pytest.approx(full[i, j], rel=1e-12)


def test_component_threshold_is_inclusive(monkeypatch: pytest.MonkeyPatch) -> None:
    grid = _offset_grid()
    water = _lake_mask(grid, [(-17.5, 80.5), (-17.5, 81.5)])
    monkeypatch.setattr(config, "INLAND_COMPONENT_MIN_AREA_KM2", 0.0)
    kept = _cells(basin_weights(grid, "SI", water, BASELINE))
    lake_area = kept[_index(grid, -17.5, 80.5)] + kept[_index(grid, -17.5, 81.5)]
    # Find km^2 thresholds whose m^2 product equals, then just exceeds, the lake area.
    equal = lake_area / 1e6
    for _ in range(64):
        if equal * 1e6 == lake_area:
            break
        equal = float(np.nextafter(equal, np.inf if equal * 1e6 < lake_area else -np.inf))
    assert equal * 1e6 == lake_area
    above = float(np.nextafter(equal, np.inf))
    while above * 1e6 <= lake_area:
        above = float(np.nextafter(above, np.inf))
    monkeypatch.setattr(config, "INLAND_COMPONENT_MIN_AREA_KM2", equal)
    assert basin_weights(grid, "SI", water, BASELINE).dropped_components == ()
    monkeypatch.setattr(config, "INLAND_COMPONENT_MIN_AREA_KM2", above)
    (dropped,) = basin_weights(grid, "SI", water, BASELINE).dropped_components
    assert dropped.n_cells == 2


def test_longitude_wraps_only_on_a_global_grid() -> None:
    # Global 0..360 grid: a lake on columns 0 and 359 is one component across the seam.
    grid = _offset_grid(lon0=0.5)
    water = _lake_mask(grid, [(-20.5, 0.5), (-20.5, 359.5)])
    (dropped,) = basin_weights(grid, "SA", water, BASELINE).dropped_components
    assert dropped.n_cells == 2
    assert dropped.centroid_lon == pytest.approx(0.0, abs=1e-9)
    assert dropped.centroid_lat == pytest.approx(-20.5)

    # A regional grid never wraps: its first and last columns stay apart.
    regional = RegularGrid.from_centers(np.arange(-39.5, 0.0, 1.0), np.arange(-9.5, 10.0, 1.0))
    water = np.ones(regional.shape, dtype=bool)
    row = int(np.flatnonzero(regional.lats == -20.5)[0])
    water[row - 1 : row + 2, [0, 1, -2, -1]] = False
    water[row, [0, -1]] = True
    dropped_list = basin_weights(regional, "SA", water, BASELINE).dropped_components
    assert [d.n_cells for d in dropped_list] == [1, 1]
    assert sorted(d.centroid_lon for d in dropped_list) == pytest.approx([-9.5, 9.5])


def test_centroid_tie_breaks_follow_r3() -> None:
    grid = _integer_grid()
    water = _all_water(grid)
    full = cell_area_m2(grid)
    cen = {
        b.basin_id: _cells(basin_weights(grid, b.basin_id, water, CENTROID)) for b in config.BASINS
    }
    base = {
        b.basin_id: _cells(basin_weights(grid, b.basin_id, water, BASELINE)) for b in config.BASINS
    }

    def owner(lat: float, lon: float) -> list[str]:
        cell = _index(grid, lat, lon)
        return [b for b, cells in cen.items() if cell in cells]

    assert owner(0.0, -150.0) == ["ENP"]  # latitude [south, north): equator goes north
    assert owner(-40.0, -150.0) == ["SP"]
    assert owner(40.0, -150.0) == []  # north edge excluded
    assert owner(10.0, 180.0) == ["ENP"]  # 180 -> -180: the eastern side
    assert owner(-10.0, 180.0) == ["SP"]
    assert owner(-10.0, 20.0) == ["SI"]  # longitude [west, east)
    assert owner(30.0, 60.0) == []  # NI north edge excluded
    assert owner(30.0, -99.0) == ["NA"]  # centre on the NA/ENP divide goes east
    assert owner(1.0, 104.0) == ["WNP"]  # centre on the NI/WNP divide goes east
    assert owner(0.0, 104.0) == ["WNP"]
    assert owner(35.0, 10.0) == ["MED"]
    # The equator cell straddles ENP and SP: half its area in each fractional weight.
    i, j = _index(grid, 0.0, -150.0)
    assert base["ENP"][i, j] == pytest.approx(full[i, j] / 2.0, rel=1e-12)
    assert base["SP"][i, j] == pytest.approx(full[i, j] / 2.0, rel=1e-12)
    assert cen["ENP"][i, j] == pytest.approx(full[i, j], rel=1e-15)


def test_east_nudge_decides_on_every_sloped_basin_edge() -> None:
    # The north step must never outweigh the east step on an edge that is not a
    # parallel: (north / east) * |dlon / dlat| << 1 for every basin edge.
    kappa = geometry.CENTROID_NUDGE_NORTH_DEG / geometry.CENTROID_NUDGE_EAST_DEG
    steepest = 0.0
    for basin in config.BASINS:
        rings = shapely.get_rings(shapely.get_parts(basin_geometry(basin.basin_id)))
        coords, idx = shapely.get_coordinates(rings, return_index=True)
        same = idx[1:] == idx[:-1]
        dlon = np.diff(coords[:, 0])[same]
        dlat = np.diff(coords[:, 1])[same]
        sloped = dlat != 0.0
        steepest = max(steepest, float(np.max(np.abs(dlon[sloped] / dlat[sloped]))))
    assert steepest >= 1.0  # the Panama segment alone has dlon / dlat = 1.625
    assert kappa * steepest < 1e-3


@pytest.mark.parametrize("divide", ["NA_ENP_DIVIDE", "NI_WNP_DIVIDE"])
def test_centre_on_any_divide_segment_goes_to_the_basin_east_of_it(divide: str) -> None:
    # R3, read literally: the owner is the basin found a short step due east of
    # the centre (due north on a parallel segment, where "east of it" is undefined).
    basins = [b.basin_id for b in config.BASINS]
    for (x1, y1), (x2, y2) in pairwise(getattr(config, divide)):
        for t in (0.25, 0.5, 0.75):
            x, y = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
            probe = Point(x + 1e-4, y) if y1 != y2 else Point(x, y + 1e-4)
            expected = [b for b in basins if basin_geometry(b).contains(probe)]
            owners = [b for b in basins if centre_in_basin(b, y, x)]
            assert len(expected) == 1
            assert owners == expected, ((x, y), owners, expected)


def test_centre_on_the_panama_divide_goes_to_the_basin_east_of_it(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Segment (9.2N, 79.7W) -> (8.4N, 81.0W) has dlon / dlat = 1.625: a nudge with
    # equal east and north steps would send an on-divide centre north-west, to NA.
    monkeypatch.setattr(config, "INLAND_COMPONENT_MIN_AREA_KM2", 0.0)
    grid = RegularGrid.from_centers([8.4, 8.8], [-81.0, -80.35])
    water = _all_water(grid)
    cen = {b: _cells(basin_weights(grid, b, water, CENTROID)) for b in ("NA", "ENP")}

    def owner(i: int, j: int) -> list[str]:
        return [b for b, cells in cen.items() if (i, j) in cells]

    assert owner(0, 0) == ["ENP"]  # (8.4N, 81.0W): a divide vertex
    assert owner(1, 1) == ["ENP"]  # (8.8N, 80.35W): mid-segment
    assert owner(0, 1) == ["ENP"]
    assert owner(1, 0) == ["NA"]
    assert basin_geometry("ENP").contains(Point(-80.35 + 0.01, 8.8))  # due east is ENP


@pytest.mark.parametrize("name", list(PROVIDER_GRIDS))
def test_centroid_owners_partition_the_basin_union(name: str) -> None:
    _, owners, closed, interior = _ownership(name)
    hits = np.sum([m.astype(int) for m in owners.values()], axis=0)
    shared = np.sum([m.astype(int) for m in closed.values()], axis=0) >= 2
    assert hits.max() == 1
    # Every centre inside the union of all basins, including every centre on a
    # boundary two basins share, has exactly one centroid owner.
    assert np.all(hits[interior] == 1)
    assert np.any(shared & interior)
    # An owner always holds the centre in its closure: none outside every basin.
    for basin_id, mask in owners.items():
        assert not np.any(mask & ~closed[basin_id]), basin_id
    # Corners where a shared edge meets the union's outer boundary own nothing
    # under the half-open rule (e.g. 40N 99W, 40N 6W, 0N 20E).
    assert set(np.unique(hits[shared & ~interior])) <= {0, 1}


def test_oisst_centres_on_the_sloped_na_enp_divide_go_to_na() -> None:
    grid, owners, closed, _ = _ownership("oisst")
    on_divide = closed["NA"] & closed["ENP"]
    lon = normalize_longitude(grid.lons)
    centres = sorted((float(grid.lats[i]), float(lon[j])) for i, j in zip(*np.nonzero(on_divide)))
    # Eleven centres sit on sloped segments (one, 10.875N 84.375W, up to float
    # rounding); each has dlon / dlat < 0, so both nudge readings agree here.
    assert len(centres) == 11
    assert {(10.875, -84.375), (12.625, -85.625), (18.125, -96.125)} <= set(centres)
    assert np.all(owners["NA"][on_divide]) and not np.any(owners["ENP"][on_divide])
    lats, lons = np.array(centres).T
    assert np.all(centre_in_basin("NA", lats, lons))
    assert not np.any(centre_in_basin("ENP", lats, lons))


def test_centre_in_basin_normalizes_and_validates() -> None:
    assert bool(centre_in_basin("ENP", 10.0, 210.0)) and bool(centre_in_basin("ENP", 10.0, -150.0))
    assert bool(centre_in_basin("ENP", 10.0, 180.0))  # 180 -> -180: the eastern side
    assert centre_in_basin("SP", [-10.0, 10.0], [180.0, 180.0]).tolist() == [True, False]
    with pytest.raises(ValueError, match="lat shape"):
        centre_in_basin("NA", [1.0, 2.0], [1.0])
    with pytest.raises(ValueError, match="finite"):
        centre_in_basin("NA", [np.nan], [0.0])
    with pytest.raises(ValueError, match="finite"):
        centre_in_basin("NA", [0.0], [np.inf])
    with pytest.raises(ValueError, match="unknown basin id"):
        centre_in_basin("XX", [0.0], [0.0])


def test_full_containment_excludes_straddling_cells() -> None:
    grid = _integer_grid()
    water = _all_water(grid)
    full = cell_area_m2(grid)
    con = {
        b: _cells(basin_weights(grid, b, water, CONTAINMENT)) for b in ("ENP", "WNP", "SP", "NA")
    }
    base = {b: _cells(basin_weights(grid, b, water, BASELINE)) for b in ("ENP", "WNP", "SP", "NA")}

    interior = _index(grid, 20.0, -150.0)
    assert con["ENP"][interior] == pytest.approx(full[interior], rel=1e-15)
    equator = _index(grid, 0.0, -150.0)  # straddles ENP / SP
    assert equator in base["ENP"] and equator not in con["ENP"]
    divide = _index(grid, 30.0, -99.0)  # cut by the NA/ENP divide
    assert divide in base["NA"] and divide in base["ENP"]
    assert divide not in con["NA"] and divide not in con["ENP"]
    # Split footprint at 180: both pieces inside SP -> contained with the full area.
    sp_seam = _index(grid, -10.0, 180.0)
    assert con["SP"][sp_seam] == pytest.approx(full[sp_seam], rel=1e-15)
    assert base["SP"][sp_seam] == pytest.approx(full[sp_seam], rel=1e-12)
    # North of the equator the two pieces fall in WNP and ENP: neither contains it.
    seam = _index(grid, 10.0, 180.0)
    assert seam not in con["ENP"] and seam not in con["WNP"]
    assert base["ENP"][seam] == pytest.approx(full[seam] / 2.0, rel=1e-12)
    assert base["WNP"][seam] == pytest.approx(full[seam] / 2.0, rel=1e-12)
    for basin, cells in con.items():
        for cell in cells:
            assert base[basin][cell] == pytest.approx(full[cell], rel=1e-12)


def test_cells_touching_only_an_edge_are_not_candidates() -> None:
    grid = _offset_grid()
    enp = _cells(basin_weights(grid, "ENP", _all_water(grid), BASELINE))
    assert _index(grid, 0.5, -150.5) in enp
    assert _index(grid, -0.5, -150.5) not in enp  # footprint [-1, 0] touches lat 0 only


def test_native_latitude_order_is_respected() -> None:
    ascending = _offset_grid(lon0=0.5)
    descending = _offset_grid(lon0=0.5, descending=True)
    a = _cells(basin_weights(ascending, "NA", _all_water(ascending), BASELINE))
    d = _cells(basin_weights(descending, "NA", _all_water(descending), BASELINE))
    nlat = ascending.shape[0]
    assert {(nlat - 1 - i, j): w for (i, j), w in a.items()} == pytest.approx(d, rel=1e-12)


def test_no_water_gives_empty_weights() -> None:
    grid = _offset_grid()
    for variant in config.CROSSWALK_VARIANTS:
        weights = basin_weights(grid, "NA", np.zeros(grid.shape, dtype=bool), variant)
        assert weights.rows.size == weights.cols.size == weights.weights_m2.size == 0
        assert weights.rows.dtype == np.int64 and weights.weights_m2.dtype == np.float64
        assert weights.dropped_components == ()


def test_basin_weights_rejects_invalid_input() -> None:
    grid = _offset_grid()
    water = _all_water(grid)
    with pytest.raises(ValueError, match="unknown crosswalk variant"):
        basin_weights(grid, "NA", water, "nearest")
    with pytest.raises(ValueError, match="unknown basin id"):
        basin_weights(grid, "XX", water, BASELINE)
    with pytest.raises(ValueError, match="boolean array of shape"):
        basin_weights(grid, "NA", water[:, :-1], BASELINE)
    with pytest.raises(ValueError, match="boolean array of shape"):
        basin_weights(grid, "NA", water.astype(float), BASELINE)
    with pytest.raises(ValueError, match="boolean array of shape"):
        basin_weights(grid, "NA", np.ma.masked_array(water.astype(float)), BASELINE)


def test_masked_water_entries_are_never_water() -> None:
    grid = _offset_grid()
    water = _all_water(grid)
    fully_masked = np.ma.masked_array(water, mask=np.ones(grid.shape, dtype=bool))
    for variant in config.CROSSWALK_VARIANTS:
        assert basin_weights(grid, "ENP", fully_masked, variant).rows.size == 0
    cell = _index(grid, 20.5, -150.5)
    mask = np.zeros(grid.shape, dtype=bool)
    mask[cell] = True
    partly = _cells(basin_weights(grid, "ENP", np.ma.masked_array(water, mask=mask), BASELINE))
    as_land = water.copy()
    as_land[cell] = False
    assert cell not in partly
    assert partly == _cells(basin_weights(grid, "ENP", as_land, BASELINE))
    unmasked = np.ma.masked_array(water, mask=np.zeros(grid.shape, dtype=bool))
    assert _cells(basin_weights(grid, "ENP", unmasked, BASELINE)) == _cells(
        basin_weights(grid, "ENP", water, BASELINE)
    )


def test_module_constants_follow_the_specification() -> None:
    assert geometry.SPACING_TOL_DEG == 1e-6
    assert geometry.CENTROID_NUDGE_EAST_DEG == 1e-7
    assert geometry.CENTROID_NUDGE_NORTH_DEG == 1e-12
    assert geometry.AREA_MODELS == ("spherical", "wgs84-ellipsoidal")
    assert geometry.BASELINE_AREA_MODEL == "spherical"
    assert DroppedComponent(1.0, 2.0, 3.0, 4) == DroppedComponent(1.0, 2.0, 3.0, 4)
