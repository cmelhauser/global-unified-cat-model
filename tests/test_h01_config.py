"""Tests for the frozen H01 configuration (synthetic; no data access)."""

from __future__ import annotations

import hashlib
import json
import re
from itertools import combinations

import pytest
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from scripts.h01 import config, ledger


def _basin_geometry(basin: config.Basin) -> Polygon:
    exclusions = {e.exclusion_id: Polygon(e.ring) for e in config.EXCLUSIONS}
    geom = unary_union([Polygon(part) for part in basin.parts])
    for exclusion_id in basin.exclusions:
        geom = geom.difference(exclusions[exclusion_id])
    return geom


def test_seed_tables_match_manifest_digests() -> None:
    config.verify_seed_tables()


def test_seed_table_drift_is_detected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(config.SEED_TABLE_DIGESTS, "block-bootstrap", "0" * 64)
    with pytest.raises(RuntimeError, match="block-bootstrap seed table digest drifted"):
        config.verify_seed_tables()


def test_manifest_test_vectors() -> None:
    assert f"{config.stratum_seed('block-bootstrap', 'NA', 'DJF', 'T1'):032x}" == (
        "cb2f3a0bf0b563a88bf6f4e4887c3219"
    )
    assert f"{config.stratum_seed('block-permutation', 'NA', 'DJF', 'T1'):032x}" == (
        "6bc52e6e12e40544b8ed9b9514ef9a21"
    )


def test_unknown_seed_kind_is_rejected() -> None:
    with pytest.raises(ValueError, match="unknown seed kind"):
        config.seed_label("bootstrap", "NA", "DJF", "T1")


def test_configuration_digest_is_sha256_of_canonical_json() -> None:
    text = config.canonical_json()
    assert json.loads(text)["config_version"] == config.CONFIG_VERSION
    assert config.configuration_digest() == hashlib.sha256(text.encode("utf-8")).hexdigest()
    assert config.canonical_json() == text


def test_reporting_basins_and_flags() -> None:
    assert config.REPORTING_BASIN_IDS == ("NA", "ENP", "WNP", "NI", "SI", "SP", "SA", "MED")
    assert set(config.CIRCULARITY_FLAG_BASINS) <= set(config.REPORTING_BASIN_IDS)
    assert len(config.REPORTING_BASIN_IDS) * 4 * 2 * 2 == config.PRIMARY_FAMILY_SIZE


def test_basin_polygons_are_valid_and_disjoint() -> None:
    geoms = {b.basin_id: _basin_geometry(b) for b in config.BASINS}
    for geom in geoms.values():
        assert geom.is_valid
        assert geom.area > 0
    for first, second in combinations(geoms, 2):
        assert geoms[first].intersection(geoms[second]).area < 1e-9


def test_exclusions_lie_inside_their_hosts() -> None:
    hosts = {b.basin_id: b for b in config.BASINS}
    for exclusion in config.EXCLUSIONS:
        ring = Polygon(exclusion.ring)
        host = unary_union([Polygon(p) for p in hosts[exclusion.host_basin].parts])
        assert ring.is_valid
        assert ring.difference(host).area < 1e-9
        assert exclusion.exclusion_id in hosts[exclusion.host_basin].exclusions
        assert all(0 <= edge < len(exclusion.ring) for edge in exclusion.cut_edges)


# --- Manifest values bound by the configuration digest (integration reviews 1 and 3) ----
# Raised as strict xfails by the review; resolved 2026-10-04 by transcribing the accepted
# manifest's own values into config.py (no new scientific choice).


# --- The frozen geometry against manifest A1 (final review round 1) ---------------------
# Transcribed here from the accepted manifest's "Selected basin geometry" table and its
# corrected land-path divides (section 3), independently of config.py, so a mistyped
# vertex in config.py cannot carry through the geometry tests that read config.

NA_ENP_DIVIDE_TEXT = """
(0.0N, 75.0W) -> (7.5N, 76.8W) -> (8.5N, 77.7W) -> (8.8N, 78.3W) ->
(9.2N, 78.9W) -> (9.2N, 79.7W) -> (8.4N, 81.0W) -> (9.0N, 82.8W) -> (9.9N, 83.7W) ->
(12.5N, 85.5W) -> (14.5N, 87.5W) -> (15.0N, 90.5W) -> (17.0N, 93.5W) ->
(18.5N, 97.0W) -> (20.0N, 99.0W) -> (40.0N, 99.0W)
"""
NI_WNP_DIVIDE_TEXT = """
(30.0N, 100.0E) -> (14.0N, 99.0E) -> (10.2N, 98.85E) -> (9.0N, 98.9E) ->
(7.0N, 100.3E) ->
(4.0N, 101.5E) -> (1.5N, 103.9E), then the Singapore Strait cut south along
104.0E to the equator
"""
# The vertex table of H01-CONFIG-v1, checked against the manifest by the tests below; any
# change to a basin, divide, or exclusion vertex is a ledger and manifest revision.
VERTEX_TABLE_SHA256 = "56fc78d1513d4ab724a8d79f1bca405850f4773d332d728ccd49ffc3bad4d369"


def _manifest_vertices(text: str) -> tuple[tuple[float, float], ...]:
    """``(lon, lat)`` pairs of the manifest's ``(latN, lonW)`` notation, in order."""
    found = re.findall(r"\(([0-9.]+)([NS]), ([0-9.]+)([EW])\)", text)
    return tuple(
        (float(lon) * (-1 if ew == "W" else 1), float(lat) * (-1 if ns == "S" else 1))
        for lat, ns, lon, ew in found
    )


NA_ENP = _manifest_vertices(NA_ENP_DIVIDE_TEXT)
# "then the Singapore Strait cut south along 104.0E to the equator"
NI_WNP = (*_manifest_vertices(NI_WNP_DIVIDE_TEXT), (104.0, 1.5), (104.0, 0.0))


def _box(west: float, south: float, east: float, north: float) -> Polygon:
    return Polygon([(west, south), (east, south), (east, north), (west, north)])


# Manifest A1, basin by basin (parts before exclusions). WNP's divide starts at 30 N;
# north of it the basin's west edge is closed along 100 E to the 40-degree cap (land).
MANIFEST_PARTS: dict[str, list[Polygon]] = {
    # 0--40 N east of the divide; east limit 20 E for 0--30 N, 6 W for 30--40 N.
    "NA": [Polygon([(20.0, 0.0), (20.0, 30.0), (-6.0, 30.0), (-6.0, 40.0), *NA_ENP[::-1]])],
    "ENP": [Polygon([(-180.0, 0.0), *NA_ENP, (-180.0, 40.0)])],  # 180 to the divide
    "WNP": [Polygon([(180.0, 0.0), (180.0, 40.0), (100.0, 40.0), *NI_WNP])],
    "NI": [Polygon([(40.0, 0.0), *NI_WNP[::-1], (40.0, 30.0)])],  # 0--30 N, 40 E to divide
    "SI": [_box(20.0, -40.0, 135.0, 0.0)],
    "SP": [_box(135.0, -40.0, 180.0, 0.0), _box(-180.0, -40.0, -120.0, 0.0)],
    "SA": [_box(-68.0, -40.0, 20.0, 0.0)],
    "MED": [_box(-6.0, 30.0, 37.0, 46.0)],
    "SEP": [_box(-120.0, -40.0, -68.0, 0.0)],
}
MANIFEST_EXCLUSIONS = {
    "NI": ("RED_SEA", "PERSIAN_GULF"),
    "MED": ("BAY_OF_BISCAY", "BLACK_SEA_MARMARA_AZOV"),
}


def test_the_land_path_divides_are_the_manifests_corrected_lists() -> None:
    # Section 3: the divides as corrected by the 2026-10-02 coastline check, which added
    # (9.2N, 78.9W) to NA/ENP and (9.0N, 98.9E) to NI/WNP.
    assert len(NA_ENP) == 16 and len(NI_WNP) == 9
    assert config.NA_ENP_DIVIDE == NA_ENP
    assert config.NI_WNP_DIVIDE == NI_WNP


def test_every_basin_is_the_manifests_polygon() -> None:
    basins = {b.basin_id: b for b in config.BASINS}
    assert list(basins) == list(MANIFEST_PARTS)
    for basin_id, expected in MANIFEST_PARTS.items():
        basin = basins[basin_id]
        assert len(basin.parts) == len(expected), basin_id
        for part, polygon in zip(basin.parts, expected):
            assert Polygon(part).equals(polygon), basin_id
        assert basin.exclusions == MANIFEST_EXCLUSIONS.get(basin_id, ())
        assert basin.reporting == (basin_id != "SEP")


def test_the_basins_keep_the_latitude_caps_and_share_their_edges() -> None:
    # A1: a 40-degree cap (MED 30--46 N); NI 0--30 N; the southern basins 0--40 S.
    caps = {"MED": (30.0, 46.0), "NI": (0.0, 30.0)}
    for basin in config.BASINS:
        _, south, _, north = unary_union([Polygon(p) for p in basin.parts]).bounds
        if basin.basin_id in caps:
            assert (south, north) == caps[basin.basin_id]
        elif basin.basin_id in ("NA", "ENP", "WNP"):
            assert (south, north) == (0.0, 40.0)
        else:
            assert (south, north) == (-40.0, 0.0)
    parts = {b.basin_id: [Polygon(p) for p in b.parts] for b in config.BASINS}

    def tiling(ids: tuple[str, ...]) -> tuple[Polygon, float]:
        polygons = [p for basin_id in ids for p in parts[basin_id]]
        return unary_union(polygons), sum(p.area for p in polygons)

    # South: SA | SI at 20 E, SI | SP at 135 E, SP | SEP at 120 W, SEP | SA at 68 W tile
    # the whole 0--40 S band with no gap and no overlap.
    south, total = tiling(("SI", "SP", "SA", "SEP"))
    band = _box(-180.0, -40.0, 180.0, 0.0)
    assert south.symmetric_difference(band).area < 1e-9 and total == pytest.approx(band.area)
    # North: NA, ENP, WNP, and NI meet on the divides and MED meets NA on 6 W; only the
    # land of 20--40 E below 30 N and of 37--100 E above it is in no basin.
    north, total = tiling(("NA", "ENP", "WNP", "NI", "MED"))
    expected = (
        unary_union([_box(-180.0, 0.0, 180.0, 40.0), _box(-6.0, 30.0, 37.0, 46.0)])
        .difference(_box(20.0, 0.0, 40.0, 30.0))
        .difference(_box(37.0, 30.0, 100.0, 40.0))
    )
    assert north.symmetric_difference(expected).area < 1e-9
    assert total == pytest.approx(expected.area, rel=1e-12)


def _distance_to_cut(exclusion: config.Exclusion, lon: float, lat: float) -> float:
    ring = exclusion.ring
    point = Point(lon, lat)
    return min(
        LineString([ring[k], ring[(k + 1) % len(ring)]]).distance(point)
        for k in exclusion.cut_edges
    )


def test_the_marginal_sea_cuts_lie_where_the_manifest_puts_them() -> None:
    # A1: the Red Sea north of Bab-el-Mandeb (about 12.6 N, 43.4 E), the Persian Gulf
    # west of Hormuz (about 26.5 N, 56.4 E), and all water north-east of the Dardanelles
    # mouth (about 40.0 N, 26.2 E).
    cuts = {e.exclusion_id: e for e in config.EXCLUSIONS}
    red_sea = cuts["RED_SEA"]
    [bab_el_mandeb] = [
        (red_sea.ring[k], red_sea.ring[(k + 1) % len(red_sea.ring)])
        for k in red_sea.cut_edges
        if red_sea.ring[k][1] == red_sea.ring[(k + 1) % len(red_sea.ring)][1] == 12.6
    ]
    assert min(lon for lon, _ in bab_el_mandeb) < 43.4 < max(lon for lon, _ in bab_el_mandeb)
    assert _distance_to_cut(cuts["PERSIAN_GULF"], 56.4, 26.5) <= 0.15
    assert _distance_to_cut(cuts["BLACK_SEA_MARMARA_AZOV"], 26.2, 40.0) <= 0.15
    assert {e.exclusion_id: e.host_basin for e in config.EXCLUSIONS} == {
        "RED_SEA": "NI",
        "PERSIAN_GULF": "NI",
        "BAY_OF_BISCAY": "MED",
        "BLACK_SEA_MARMARA_AZOV": "MED",
    }


def test_the_vertex_table_is_pinned() -> None:
    # The Stage B ledger freezes this table and its digest (R5); the geometry tests above
    # check it against the manifest, and this pin makes any vertex change a visible edit.
    assert ledger.vertex_table_sha256() == VERTEX_TABLE_SHA256


def test_med_excludes_the_bay_of_biscay_west_of_0_degrees() -> None:
    # Manifest A1, MED row: "excluding 40--46 N west of 0 (the Bay of Biscay)".
    [biscay] = [e for e in config.EXCLUSIONS if e.exclusion_id == "BAY_OF_BISCAY"]
    lons = [lon for lon, _ in biscay.ring]
    lats = [lat for _, lat in biscay.ring]
    assert (min(lons), max(lons), min(lats), max(lats)) == (-6.0, 0.0, 40.0, 46.0)


def test_configuration_digest_binds_the_association_measures() -> None:
    # R5: the digest covers every frozen value, the family included; P5 defines the
    # primary family with Pearson, and the pre-registration fixes Spearman robustness.
    text = config.canonical_json().lower()
    assert "pearson" in text and "spearman" in text


# R5 Stage A: the digest is "SHA-256 of a canonical JSON of every frozen value (basins,
# divides, seeds, thresholds, transforms, family, null)".


def test_configuration_digest_binds_the_multiplicity_procedure() -> None:
    # P5: 128 tests "at q = 0.05 under Benjamini--Yekutieli". The digest binds q and the
    # family size but not the procedure.
    assert "yekutieli" in config.canonical_json().lower()


def test_configuration_digest_binds_the_interval_method_and_generator() -> None:
    # P4: "95% percentile interval computed on the Fisher z scale and back-transformed;
    # generator PCG64". The digest binds the level and replicate counts only.
    text = config.canonical_json().lower()
    assert "fisher" in text and "percentile" in text and "pcg64" in text


def test_configuration_digest_binds_the_area_sensitivity() -> None:
    # Conventions B: "WGS84 ellipsoidal area as a declared sensitivity"; the code uses the
    # EPSG:7030 ellipsoid (a = 6 378 137 m, 1/f = 298.257223563).
    text = config.canonical_json().lower()
    assert "wgs84" in text and "298.257223563" in text


def test_configuration_digest_binds_the_merra2_below_ground_fill() -> None:
    # H01-T-SHEAR-v1 and the section 3 source-support rows: "MERRA-2 marks below-ground
    # points as fill 1e15"; the readers take the value from config (final review round 1).
    support = config.as_dict()["support"]
    assert isinstance(support, dict)
    assert support["merra2_below_ground_fill"] == config.MERRA2_BELOW_GROUND_FILL == 1.0e15
