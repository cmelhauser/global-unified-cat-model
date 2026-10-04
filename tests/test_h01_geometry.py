"""Tests for H01 basin geometry, footprints, areas, and crosswalk weights (synthetic)."""

from __future__ import annotations

import dataclasses
import math
import time
from itertools import pairwise

import numpy as np
import pytest
import shapely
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
    normalize_longitude,
    spherical_area_m2,
)

R2 = EARTH_RADIUS_M**2
SPHERE_M2 = 4.0 * math.pi * R2
BASELINE, CENTROID, CONTAINMENT = config.CROSSWALK_VARIANTS


def _rect_m2(west: float, south: float, east: float, north: float) -> float:
    dsin = math.sin(math.radians(north)) - math.sin(math.radians(south))
    return R2 * math.radians(east - west) * dsin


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
    for i, j in [(0, 0), (90, 180), (45, 10), (180, 359), (100, 0)]:
        pieces = cell_footprint(grid, i, j)
        assert sum(spherical_area_m2(p) for p in pieces) == pytest.approx(areas[i, j], rel=1e-12)
    np.testing.assert_array_equal(areas[:, 0], areas[:, 123])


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
        assert weights.dropped_components == ()
        assert np.all(weights.weights_m2 > 0.0)
        assert weights.rows.dtype == np.int64 and weights.cols.dtype == np.int64
        assert weights.weights_m2.dtype == np.float64
        assert not weights.weights_m2.flags.writeable
        flat = weights.rows * grid.shape[1] + weights.cols
        assert np.all(np.diff(flat) > 0)  # unique, row-major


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


def test_fractional_weights_never_exceed_cell_area_and_basins_do_not_overlap() -> None:
    grid = _integer_grid()
    water = _all_water(grid)
    total = np.zeros(grid.shape)
    centroid_hits = np.zeros(grid.shape, dtype=int)
    for basin in config.BASINS:
        base = basin_weights(grid, basin.basin_id, water, BASELINE)
        np.add.at(total, (base.rows, base.cols), base.weights_m2)
        cen = basin_weights(grid, basin.basin_id, water, CENTROID)
        np.add.at(centroid_hits, (cen.rows, cen.cols), 1)
    assert np.all(total <= cell_area_m2(grid) * (1.0 + 1e-12))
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


def test_variants_share_the_kept_water_set() -> None:
    grid = _integer_grid()
    water = _lake_mask(grid, [(-20.0, 60.0)])
    water[_index(grid, -10.0, 70.0)] = False  # a land cell inside the basin
    base = _cells(basin_weights(grid, "SI", water, BASELINE))
    cen = _cells(basin_weights(grid, "SI", water, CENTROID))
    con = _cells(basin_weights(grid, "SI", water, CONTAINMENT))
    assert set(cen) <= set(base) and set(con) <= set(base)
    for cell in [_index(grid, -20.0, 60.0), _index(grid, -10.0, 70.0)]:
        assert cell not in base and cell not in cen and cell not in con
    full = cell_area_m2(grid)
    for (i, j), w in {**cen, **con}.items():
        assert w == pytest.approx(full[i, j], rel=1e-15)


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


def test_module_constants_follow_the_specification() -> None:
    assert geometry.SPACING_TOL_DEG == 1e-6
    assert geometry.CENTROID_NUDGE_DEG == 1e-7
    assert DroppedComponent(1.0, 2.0, 3.0, 4) == DroppedComponent(1.0, 2.0, 3.0, 4)
