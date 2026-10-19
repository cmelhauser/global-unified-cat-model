"""Tests for the H01 frozen static-support ledger (synthetic grids; no data access).

The two reanalysis paths stand on coarse global grids (ERA5-like with
descending latitudes, MERRA-2-like from -180 degrees). Land around one ERA5
cell at the Gibraltar corner of NA leaves an isolated sliver of NA water below
100 000 km^2, so the ERA5 freeze lists a dropped component (rule 3).
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
from collections.abc import Callable
from datetime import date, timedelta
from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

from scripts.h01 import config, geometry, ledger, pipeline, records
from scripts.h01.records import AssetRecord

ERA5, MERRA2, OISST = config.PATH_ERA5, config.PATH_MERRA2, config.PATH_OISST
BASELINE = (config.BASELINE_CROSSWALK, geometry.BASELINE_AREA_MODEL)
VERSION = "H01-BASIN-MASK-LEDGER-synthetic"
DATE = "2026-10-05"
GRIDS = {
    ERA5: (np.arange(90.0, -90.1, -5.0), np.arange(0.0, 360.0, 5.0)),
    MERRA2: (np.arange(-90.0, 90.1, 5.0), np.arange(-180.0, 180.0, 7.5)),
}
GIBRALTAR_LAND = ((35.0, 350.0), (35.0, 355.0), (40.0, 350.0))  # ERA5 (lat, lon)
DOIS = {ERA5: "10.24381/cds.f17050d7", MERRA2: "10.5067/ME5QX6Q5IGGU"}


def oisst_days(count: int, **changes: str) -> list[tuple[date, AssetRecord]]:
    """``count`` consecutive synthetic OISST day records from 1982-01-01."""
    days = []
    for k in range(count):
        day = date(1982, 1, 1) + timedelta(days=k)
        name = f"oisst-avhrr-v02r01.{day:%Y%m%d}.nc"
        rec = dataclasses.replace(
            source(ERA5, name), record_id=f"oisst-{day:%Y%m%d}", h01_role=records.H01_ROLES[0]
        )
        days.append((day, dataclasses.replace(rec, **changes)))
    return days


def static_fields(path: str) -> tuple[NDArray[np.float64], ...]:
    """(lats, lons, land_sea_mask or FROCEAN, surface geopotential) of a synthetic path."""
    lats, lons = GRIDS[path]
    land = np.zeros((lats.size, lons.size))
    land[np.abs(lats) > 80.0] = 1.0
    if path == ERA5:
        for lat, lon in GIBRALTAR_LAND:
            land[lat == lats, lon == lons] = 1.0
    field = land if path == ERA5 else 1.0 - land
    return lats, lons, field, np.zeros_like(field)


def source(path: str, name: str | None = None) -> AssetRecord:
    """Build a verified static-file source record for the ERA5 or MERRA-2 path."""
    filename = name or f"{path.split('-')[0]}-static.bin"
    data = filename.encode()
    return AssetRecord(
        record_id=filename.removesuffix(".bin"),
        h01_role=records.H01_ROLES[1 if path == ERA5 else 2],
        collection_id="synthetic static fields",
        doi=DOIS[path],
        request_payload=None,
        payload_sha256=None,
        as_of_utc="2025-03-01T10:00:00Z/2025-03-01T11:00:00Z",
        vintage_evidence="synthetic vintage evidence",
        asset_id=None,
        filename=filename,
        asset_sha256=hashlib.sha256(data).hexdigest(),
        byte_size=len(data),
        retention_path=f"/approved/{filename}",
        verified_by="synthetic-verifier",
        verified_at_utc="2025-03-02T00:00:00Z",
        disposition="verified",
    )


@pytest.fixture(scope="module")
def parts() -> dict[str, pipeline.PathStatic]:
    return {path: pipeline.reanalysis_static(path, static_fields(path)) for path in GRIDS}


@pytest.fixture(scope="module")
def sources() -> dict[str, AssetRecord]:
    return {path: source(path) for path in ledger.FROZEN_PATHS}


@pytest.fixture(scope="module")
def document(
    parts: dict[str, pipeline.PathStatic], sources: dict[str, AssetRecord]
) -> dict[str, Any]:
    """Build a ledger document from ``parts`` and ``sources`` and parse it back from its bytes."""
    return json.loads(
        ledger.ledger_bytes(ledger.ledger_document(VERSION, DATE, parts.values(), sources))
    )


def test_the_ledger_freezes_both_reanalysis_paths(
    parts: dict[str, pipeline.PathStatic],
    sources: dict[str, AssetRecord],
    document: dict[str, Any],
) -> None:
    assert ledger.FROZEN_PATHS == (ERA5, MERRA2)
    data = ledger.ledger_bytes(document)
    assert data == records.canonical_payload(document) + b"\n"
    assert {k: document[k] for k in ("format", "ledger_id", "ledger_version", "ledger_date")} == {
        "format": "H01-LEDGER-STATIC-SUPPORT-v1",
        "ledger_id": "H01-BASIN-MASK-LEDGER",
        "ledger_version": VERSION,
        "ledger_date": DATE,
    }
    assert document["config_version"] == config.CONFIG_VERSION
    assert document["configuration_digest"] == config.configuration_digest()
    # The geometry reference row: the immutable vertex table and its digest.
    table = document["vertex_table"]
    assert [b["basin_id"] for b in table["basins"]] == [b.basin_id for b in config.BASINS]
    assert table["basins"][0]["parts"][0][0] == list(config.BASINS[0].parts[0][0])
    assert [e["ring"] for e in table["exclusions"]] == [
        [list(v) for v in e.ring] for e in config.EXCLUSIONS
    ]
    assert document["vertex_table_sha256"] == records.payload_sha256(table)
    assert document["vertex_table_sha256"] == ledger.vertex_table_sha256()
    for path in ledger.FROZEN_PATHS:
        entry, part, rec = document["paths"][path], parts[path], sources[path]
        assert entry["source"] == {
            "record_id": rec.record_id,
            "doi": rec.doi,
            "filename": rec.filename,
            "asset_sha256": rec.asset_sha256,
        }
        assert entry["static_support_sha256"] == ledger.support_sha256(part)
        assert entry["grid_shape"] == [GRIDS[path][0].size, GRIDS[path][1].size]
        assert entry["n_water_cells"] == int(part.water.sum())
        assert entry["support"] == [pipeline.plain_record(r) for r in part.records]
        # The Stage B gate's dropped-component list, per basin (rule 3).
        assert entry["dropped_components"] == {
            basin: [
                dataclasses.asdict(c) for c in part.weights[(basin, *BASELINE)].dropped_components
            ]
            for basin in config.REPORTING_BASIN_IDS
        }
    [sliver] = document["paths"][ERA5]["dropped_components"]["NA"]
    assert sliver["n_cells"] == 1 and sliver["area_km2"] < config.INLAND_COMPONENT_MIN_AREA_KM2
    assert all(not c for c in document["paths"][MERRA2]["dropped_components"].values())


def test_a_ledger_parses_to_its_freeze(
    parts: dict[str, pipeline.PathStatic],
    sources: dict[str, AssetRecord],
    document: dict[str, Any],
) -> None:
    frozen = ledger.parse_ledger(ledger.ledger_bytes(document))
    assert frozen.ledger_version == VERSION
    assert frozen.sources == {p: (sources[p].record_id, sources[p].asset_sha256) for p in sources}
    assert frozen.support_sha256 == {p: ledger.support_sha256(parts[p]) for p in sources}
    frozen.check_sources(sources)
    frozen.check_support(parts)


def test_another_static_field_record_is_a_stop(
    sources: dict[str, AssetRecord], document: dict[str, Any]
) -> None:
    frozen = ledger.parse_ledger(ledger.ledger_bytes(document))
    other = source(ERA5, "era5-static-redownload.bin")
    with pytest.raises(ValueError, match="froze the era5-monthly-200/850 static support from rec"):
        frozen.check_sources({**sources, ERA5: other})
    repacked = dataclasses.replace(sources[MERRA2], asset_sha256="0" * 64)
    with pytest.raises(ValueError, match="new ledger version requiring review"):
        frozen.check_sources({**sources, MERRA2: repacked})


def _weights(
    part: pipeline.PathStatic, change: Callable[[geometry.BasinWeights], geometry.BasinWeights]
) -> pipeline.PathStatic:
    """``part`` with one basin weight set (NA, baseline crosswalk) changed."""
    key = ("NA", *BASELINE)
    return dataclasses.replace(part, weights={**part.weights, key: change(part.weights[key])})


def _variants(part: pipeline.PathStatic) -> dict[str, pipeline.PathStatic]:
    """Every way a path's static support can differ from ``part``."""
    grid = part.grid
    flipped = part.water.copy()
    flipped[5, 5] = ~flipped[5, 5]
    moved = geometry.RegularGrid.from_centers(grid.lats, grid.lons + 1e-9)
    renamed = {(b, v, f"{a}-renamed"): w for (b, v, a), w in part.weights.items()}
    lake = geometry.DroppedComponent(1.0, 2.0, 3.0, 1)
    return {
        "path": dataclasses.replace(part, path=OISST),
        "grid": dataclasses.replace(part, grid=moved),
        "water set": dataclasses.replace(part, water=flipped),
        "weight key": dataclasses.replace(part, weights=renamed),
        "weight": _weights(
            part, lambda w: dataclasses.replace(w, weights_m2=w.weights_m2 * 1.0000000001)
        ),
        "cell": _weights(part, lambda w: dataclasses.replace(w, cols=w.cols[::-1].copy())),
        "row": _weights(part, lambda w: dataclasses.replace(w, rows=w.rows.astype(np.int32))),
        "component": _weights(
            part,
            lambda w: dataclasses.replace(w, dropped_components=(*w.dropped_components, lake)),
        ),
    }


def test_the_support_digest_covers_the_grid_water_set_weights_and_components(
    parts: dict[str, pipeline.PathStatic],
) -> None:
    part = parts[MERRA2]
    digest = ledger.support_sha256(part)
    assert digest == ledger.support_sha256(
        pipeline.reanalysis_static(MERRA2, static_fields(MERRA2))
    )
    changed = {name: ledger.support_sha256(v) for name, v in _variants(part).items()}
    assert digest not in changed.values()
    assert len(set(changed.values())) == len(changed)


@pytest.mark.parametrize("change", ["water set", "weight", "component"])
def test_a_changed_water_set_weight_or_component_is_a_stop(
    parts: dict[str, pipeline.PathStatic], document: dict[str, Any], change: str
) -> None:
    frozen = ledger.parse_ledger(ledger.ledger_bytes(document))
    changed = {**parts, ERA5: _variants(parts[ERA5])[change]}
    with pytest.raises(ValueError, match=r"static support has SHA-256 .* that ledger .* froze"):
        frozen.check_support(changed)


def test_support_digests_name_every_path(parts: dict[str, pipeline.PathStatic]) -> None:
    oisst = dataclasses.replace(parts[ERA5], path=OISST)
    static = pipeline.StaticSupport.from_paths({**parts, OISST: oisst})
    assert ledger.support_digests(static) == {
        path: ledger.support_sha256(part)
        for path, part in ((OISST, oisst), (ERA5, parts[ERA5]), (MERRA2, parts[MERRA2]))
    }


@pytest.mark.parametrize(
    ("version", "date", "message"),
    [
        ("", DATE, "ledger_version must be a non-empty string"),
        ("  ", DATE, "ledger_version must be a non-empty string"),
        (None, DATE, "ledger_version must be a non-empty string"),
        (VERSION, "2026-13-01", "ledger_date must be a YYYY-MM-DD date"),
        (VERSION, "20261005", "ledger_date must be a YYYY-MM-DD date"),
        (VERSION, None, "ledger_date must be a YYYY-MM-DD date"),
    ],
)
def test_the_ledger_identity_is_checked(
    parts: dict[str, pipeline.PathStatic],
    sources: dict[str, AssetRecord],
    version: Any,
    date: Any,
    message: str,
) -> None:
    with pytest.raises(ValueError, match=message):
        ledger.check_identity(version, date)
    with pytest.raises(ValueError, match=message):
        ledger.ledger_document(version, date, parts.values(), sources)


def test_a_ledger_freezes_exactly_the_reanalysis_paths_until_the_oisst_days_are_given(
    parts: dict[str, pipeline.PathStatic], sources: dict[str, AssetRecord]
) -> None:
    oisst = dataclasses.replace(parts[ERA5], path=OISST)
    with pytest.raises(ValueError, match="got static supports of"):
        ledger.ledger_document(VERSION, DATE, [parts[ERA5]], sources)
    with pytest.raises(ValueError, match="got static supports of"):
        ledger.ledger_document(VERSION, DATE, [*parts.values(), oisst], sources)
    with pytest.raises(ValueError, match="got static-field records of"):
        ledger.ledger_document(VERSION, DATE, parts.values(), {ERA5: sources[ERA5]})
    with pytest.raises(ValueError, match="got static supports of"):
        ledger.ledger_document(VERSION, DATE, parts.values(), sources, oisst_days(3))
    with pytest.raises(ValueError, match="got static-field records of"):
        ledger.ledger_document(
            VERSION,
            DATE,
            [*parts.values(), oisst],
            {**sources, OISST: sources[ERA5]},
            oisst_days(3),
        )


def _edit(document: dict[str, Any], keys: tuple[Any, ...], value: object) -> dict[str, Any]:
    """A deep copy of ``document`` with ``document[keys...]`` set (or, for ``...``, deleted)."""
    edited = json.loads(json.dumps(document))
    target = edited
    for key in keys[:-1]:
        target = target[key]
    if value is ...:
        del target[keys[-1]]
    else:
        target[keys[-1]] = value
    return edited


EDITS: list[tuple[tuple[Any, ...], object, str]] = [
    (("format",), "H01-LEDGER-STATIC-SUPPORT-v0", "format is not this configuration's"),
    (("ledger_id",), ..., "ledger_id is not this configuration's"),
    (("config_version",), "H01-CONFIG-v0", "config_version is not this configuration's"),
    (("configuration_digest",), "0" * 64, "configuration_digest is not this configuration's"),
    (("vertex_table", "basins", 0, "name"), "Atlantic", "vertex_table is not this config"),
    (("vertex_table_sha256",), "0" * 64, "vertex_table_sha256 is not this configuration's"),
    (("ledger_version",), "", "ledger_version is not a non-empty string"),
    (("ledger_version",), ..., "ledger_version is not a non-empty string"),
    (("paths",), [], "must freeze exactly"),
    (("paths", ERA5), ..., "must freeze exactly"),
    (("paths", "other-path"), {}, "must freeze exactly"),
    (("paths", ERA5, "source"), "era5", f"{ERA5}.source.record_id is not a non-empty"),
    (("paths", ERA5, "source", "record_id"), 7, "source.record_id is not a non-empty string"),
    (("paths", MERRA2, "source", "asset_sha256"), "0" * 63, "asset_sha256 is not a SHA-256"),
    (("paths", MERRA2, "static_support_sha256"), ..., "static_support_sha256 is not a non-empty"),
    (("paths", ERA5, "static_support_sha256"), "F" * 64, "static_support_sha256 is not a SHA-256"),
]


@pytest.mark.parametrize(("keys", "value", "message"), EDITS, ids=[m for *_, m in EDITS])
def test_a_ledger_of_another_configuration_or_shape_is_a_stop(
    document: dict[str, Any], keys: tuple[Any, ...], value: object, message: str
) -> None:
    edited = ledger.ledger_bytes(_edit(document, keys, value))
    with pytest.raises(ValueError, match=message):
        ledger.parse_ledger(edited)


@pytest.mark.parametrize(
    ("data", "message"),
    [
        (b"\xff\n", "the ledger is not JSON"),
        (b"{not json\n", "the ledger is not JSON"),
        (b'{"format":NaN}\n', "the ledger is not JSON: non-finite JSON constant NaN"),
        (b"[]\n", "not a JSON object in canonical form"),
    ],
)
def test_a_ledger_that_is_not_a_json_object_is_a_stop(data: bytes, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        ledger.parse_ledger(data)


def test_a_ledger_not_in_canonical_form_is_a_stop(document: dict[str, Any]) -> None:
    for data in (
        json.dumps(document, indent=1).encode("ascii"),
        ledger.ledger_bytes(document).rstrip(b"\n"),
    ):
        with pytest.raises(ValueError, match="not a JSON object in canonical form"):
            ledger.parse_ledger(data)


def test_a_configuration_change_invalidates_the_ledger(
    document: dict[str, Any], monkeypatch: pytest.MonkeyPatch
) -> None:
    data = ledger.ledger_bytes(document)
    monkeypatch.setattr(config, "INLAND_COMPONENT_MIN_AREA_KM2", 50_000.0)
    with pytest.raises(ValueError, match="configuration_digest is not this configuration's"):
        ledger.parse_ledger(data)


# --- The Stage C ledger: all three paths (owner decision O1) --------------------------------


@pytest.fixture(scope="module")
def full_parts(parts: dict[str, pipeline.PathStatic]) -> dict[str, pipeline.PathStatic]:
    """Add an OISST path to ``parts`` so the document covers all three paths."""
    oisst = pipeline.reanalysis_static(ERA5, static_fields(ERA5))
    return {**parts, OISST: dataclasses.replace(oisst, path=OISST)}


@pytest.fixture(scope="module")
def full_document(
    full_parts: dict[str, pipeline.PathStatic], sources: dict[str, AssetRecord]
) -> dict[str, Any]:
    """Build and parse a ledger document that covers all three paths and the OISST days."""
    data = ledger.ledger_bytes(
        ledger.ledger_document(VERSION, DATE, full_parts.values(), sources, oisst_days(3))
    )
    return json.loads(data)


def test_the_oisst_source_is_one_digest_of_every_day_record_and_file() -> None:
    days = oisst_days(3)
    entry = ledger.oisst_source(days)
    assert entry["record_id"] == "oisst-days:1982-01-01..1982-01-03:3"
    assert entry["doi"] == config.DOI_OISST and entry["filename"] == "3 final daily files"
    # Any other, missing, added, or changed file changes the digest.
    digests = {
        str(ledger.oisst_source(variant)["asset_sha256"])
        for variant in (
            days,
            days[:2],
            oisst_days(4),
            days[1:],
            oisst_days(3, asset_sha256="0" * 64),
            [(d, dataclasses.replace(r, record_id=r.record_id + "x")) for d, r in days],
        )
    }
    assert len(digests) == 6
    with pytest.raises(ValueError, match="names no day"):
        ledger.oisst_source([])
    for unordered in (days[::-1], [days[0], days[0], days[2]]):
        with pytest.raises(ValueError, match="strictly increasing"):
            ledger.oisst_source(unordered)


def test_the_stage_c_ledger_freezes_all_three_paths(
    full_parts: dict[str, pipeline.PathStatic],
    sources: dict[str, AssetRecord],
    full_document: dict[str, Any],
) -> None:
    assert sorted(full_document["paths"]) == sorted(ledger.ALL_PATHS) == sorted(pipeline.PATHS)
    entry = full_document["paths"][OISST]
    assert entry["source"] == ledger.oisst_source(oisst_days(3))
    assert entry["static_support_sha256"] == ledger.support_sha256(full_parts[OISST])
    # The reanalysis entries are the Stage B ledger's, byte for byte.
    stage_b = json.loads(
        ledger.ledger_bytes(
            ledger.ledger_document(VERSION, DATE, [full_parts[ERA5], full_parts[MERRA2]], sources)
        )
    )
    assert all(full_document["paths"][p] == stage_b["paths"][p] for p in ledger.FROZEN_PATHS)
    assert {k: v for k, v in full_document.items() if k != "paths"} == {
        k: v for k, v in stage_b.items() if k != "paths"
    }


def test_a_stage_c_ledger_parses_checks_and_is_what_stage_d_needs(
    full_parts: dict[str, pipeline.PathStatic],
    sources: dict[str, AssetRecord],
    full_document: dict[str, Any],
    document: dict[str, Any],
) -> None:
    frozen = ledger.parse_ledger(ledger.ledger_bytes(full_document))
    assert set(frozen.support_sha256) == set(ledger.ALL_PATHS)
    frozen.require_all_paths()
    frozen.check_sources(sources)
    frozen.check_oisst_source(oisst_days(3))
    frozen.check_support(full_parts)
    frozen.check_support({OISST: full_parts[OISST]})
    # The Stage B ledger is not one Stage D runs under: it has no OISST support.
    stage_b = ledger.parse_ledger(ledger.ledger_bytes(document))
    with pytest.raises(ValueError, match="the OISST support is frozen at the Stage C gate"):
        stage_b.require_all_paths()
    with pytest.raises(ValueError, match="froze no oisst-daily static support"):
        stage_b.check_support({OISST: full_parts[OISST]})


def test_other_oisst_files_or_support_are_a_stop(
    full_parts: dict[str, pipeline.PathStatic], full_document: dict[str, Any]
) -> None:
    frozen = ledger.parse_ledger(ledger.ledger_bytes(full_document))
    for other in (oisst_days(4), oisst_days(3, asset_sha256="0" * 64)):
        with pytest.raises(ValueError, match=r"froze the OISST support from .* new ledger version"):
            frozen.check_oisst_source(other)
    changed = _variants(full_parts[OISST])["water set"]
    with pytest.raises(ValueError, match=r"oisst-daily static support has SHA-256 .* froze"):
        frozen.check_support({OISST: dataclasses.replace(changed, path=OISST)})
