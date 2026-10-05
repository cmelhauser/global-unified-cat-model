"""Tests for the frozen H01 configuration (synthetic; no data access)."""

from __future__ import annotations

import hashlib
import json
from itertools import combinations

import pytest
from shapely.geometry import Polygon
from shapely.ops import unary_union

from scripts.h01 import config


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


# --- Owner decisions pending (integration review round 1) -------------------------------
# Each test states the manifest value and fails until config.py, which only a reviewed
# manifest revision may change, records it; strict, so a fix turns the marker into a
# failure that asks for its removal.


@pytest.mark.xfail(
    strict=True,
    reason="owner decision: the BAY_OF_BISCAY ring ends at 0.5 W; manifest A1 says west of 0",
)
def test_med_excludes_the_bay_of_biscay_west_of_0_degrees() -> None:
    # Manifest A1, MED row: "excluding 40--46 N west of 0 (the Bay of Biscay)".
    [biscay] = [e for e in config.EXCLUSIONS if e.exclusion_id == "BAY_OF_BISCAY"]
    lons = [lon for lon, _ in biscay.ring]
    lats = [lat for _, lat in biscay.ring]
    assert (min(lons), max(lons), min(lats), max(lats)) == (-6.0, 0.0, 40.0, 46.0)


@pytest.mark.xfail(
    strict=True,
    reason="owner decision: the association measures are not in the configuration digest",
)
def test_configuration_digest_binds_the_association_measures() -> None:
    # R5: the digest covers every frozen value, the family included; P5 defines the
    # primary family with Pearson, and the pre-registration fixes Spearman robustness.
    text = config.canonical_json().lower()
    assert "pearson" in text and "spearman" in text


# --- Owner decisions pending (integration review round 3) -------------------------------
# R5 Stage A: the digest is "SHA-256 of a canonical JSON of every frozen value (basins,
# divides, seeds, thresholds, transforms, family, null)". These frozen method choices live
# only as code in pipeline.py, inference.py, and geometry.py, outside the digest.


@pytest.mark.xfail(
    strict=True,
    reason="owner decision: the P5-d procedure (Benjamini--Yekutieli) is not in the digest",
)
def test_configuration_digest_binds_the_multiplicity_procedure() -> None:
    # P5: 128 tests "at q = 0.05 under Benjamini--Yekutieli". The digest binds q and the
    # family size but not the procedure.
    assert "yekutieli" in config.canonical_json().lower()


@pytest.mark.xfail(
    strict=True,
    reason="owner decision: the P4 interval method and generator are not in the digest",
)
def test_configuration_digest_binds_the_interval_method_and_generator() -> None:
    # P4: "95% percentile interval computed on the Fisher z scale and back-transformed;
    # generator PCG64". The digest binds the level and replicate counts only.
    text = config.canonical_json().lower()
    assert "fisher" in text and "percentile" in text and "pcg64" in text


@pytest.mark.xfail(
    strict=True,
    reason="owner decision: the conventions B area sensitivity is not in the digest",
)
def test_configuration_digest_binds_the_area_sensitivity() -> None:
    # Conventions B: "WGS84 ellipsoidal area as a declared sensitivity"; the code uses the
    # EPSG:7030 ellipsoid (a = 6 378 137 m, 1/f = 298.257223563).
    text = config.canonical_json().lower()
    assert "wgs84" in text and "298.257223563" in text
