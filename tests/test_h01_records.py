"""Tests for the H01 section 4 records (synthetic; files in tmp_path only)."""

from __future__ import annotations

import hashlib
import json
import os
import stat
from collections import OrderedDict
from dataclasses import fields, replace
from pathlib import Path
from types import MappingProxyType

import numpy as np
import pytest

from scripts.h01 import config, records

# Shaped like the manifest's unsubmitted ERA5 winds payload; synthetic only.
WIND_PAYLOAD: dict[str, object] = {
    "product_type": ["monthly_averaged_reanalysis"],
    "variable": ["u_component_of_wind", "v_component_of_wind"],
    "pressure_level": ["200", "850"],
    "year": [str(year) for year in range(1982, 2025)],
    "month": [f"{month:02d}" for month in range(1, 13)],
    "time": ["00:00"],
    "data_format": "grib",
}
ASSET_BYTES = b"synthetic provider-native bytes\x00\x01\x02" * 37
ASSET_SHA256 = hashlib.sha256(ASSET_BYTES).hexdigest()
VERIFIER = "theonlymuffinbot"
VERIFIED_AT = "2025-03-01T12:00:00Z"


def _record(**changes: object) -> records.AssetRecord:
    base = records.AssetRecord(
        record_id="era5-winds-0001",
        h01_role="ERA5 final reference",
        collection_id="reanalysis-era5-pressure-levels-monthly-means",
        doi="10.24381/cds.6860a573",
        request_payload=WIND_PAYLOAD,
        payload_sha256=records.payload_sha256(WIND_PAYLOAD),
        as_of_utc="2025-03-01T10:00:00Z/2025-03-01T11:30:00.5Z",
        vintage_evidence="expver 0001 on every field",
        asset_id="synthetic-asset-0001",
        filename="synthetic.grib",
        asset_sha256=ASSET_SHA256,
        byte_size=len(ASSET_BYTES),
        retention_path="/nonexistent-h01-retention/synthetic.grib",
        verified_by=None,
        verified_at_utc=None,
        disposition="unresolved",
    )
    return replace(base, **changes)  # type: ignore[arg-type]


def _derived(**changes: object) -> records.AssetRecord:
    base = _record(
        record_id="oisst-monthly-198201",
        h01_role="OISST context/diagnostic",
        collection_id="NOAA 0.25-degree Daily OISST v2.1",
        doi="10.25921/RE9P-PT57",
        request_payload=None,
        payload_sha256=None,
        as_of_utc="2025-03-02T00:00:00Z",
        filename="oisst-monthly-198201.npy",
        derived_from=("oisst-day-19820101", "oisst-day-19820102"),
        transform_id="H01-T-OISST-D2M-v1",
        ledger_version=None,
    )
    return replace(base, **changes)  # type: ignore[arg-type]


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    (root / "data").mkdir(parents=True)
    return root


@pytest.fixture
def retention(tmp_path: Path) -> Path:
    root = tmp_path / "retention"
    (root / "records").mkdir(parents=True)
    return root


# --- canonical payload ----------------------------------------------------------------


def test_canonical_payload_is_sorted_compact_and_order_independent() -> None:
    first = {"b": 1, "a": [1, 2.5, None, True], "c": {"z": "x", "y": False}}
    second = OrderedDict([("c", {"y": False, "z": "x"}), ("a", (1, 2.5, None, True)), ("b", 1)])
    expected = b'{"a":[1,2.5,null,true],"b":1,"c":{"y":false,"z":"x"}}'
    assert records.canonical_payload(first) == expected
    assert records.canonical_payload(second) == expected
    assert records.payload_sha256(first) == hashlib.sha256(expected).hexdigest()


def test_canonical_payload_matches_config_convention_and_escapes_unicode() -> None:
    payload = {"name": "Niño 3.4 — 😀", "big": 1e15, "n": np.float64(0.1)}
    raw = records.canonical_payload(payload)
    raw.decode("ascii")
    assert raw == json.dumps(
        {"name": "Niño 3.4 — 😀", "big": 1e15, "n": 0.1},
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    assert json.loads(raw) == {"name": "Niño 3.4 — 😀", "big": 1e15, "n": 0.1}


def test_canonical_payload_accepts_non_dict_mappings_and_int_subclasses() -> None:
    proxy = MappingProxyType({"inner": MappingProxyType({"k": 1})})
    assert records.canonical_payload(proxy) == b'{"inner":{"k":1}}'
    assert records.canonical_payload({"flag": True, "n": 3}) == b'{"flag":true,"n":3}'


def test_era5_shaped_payload_digest_is_stable() -> None:
    reordered = dict(reversed(list(WIND_PAYLOAD.items())))
    assert records.payload_sha256(reordered) == records.payload_sha256(WIND_PAYLOAD)
    changed = {**WIND_PAYLOAD, "pressure_level": ["200"]}
    assert records.payload_sha256(changed) != records.payload_sha256(WIND_PAYLOAD)


@pytest.mark.parametrize(
    ("payload", "message"),
    [
        ({"x": float("nan")}, r"payload\.x: non-finite"),
        ({"x": [1, float("inf")]}, r"payload\.x\[1\]: non-finite"),
        ({"x": {1: "a"}}, r"payload\.x: key 1 is not a string"),
        ({"x": {"a", "b"}}, r"payload\.x: set is not JSON data"),
        ({"x": b"bytes"}, r"payload\.x: bytes is not JSON data"),
        ({"x": np.int64(3)}, r"payload\.x: int64 is not JSON data"),
    ],
)
def test_canonical_payload_rejects_non_json(payload: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        records.canonical_payload(payload)


def test_canonical_payload_rejects_non_mapping() -> None:
    with pytest.raises(ValueError, match="payload must be a mapping, not list"):
        records.canonical_payload([("a", 1)])  # type: ignore[arg-type]


# --- file digests ---------------------------------------------------------------------


@pytest.mark.parametrize("chunk_size", [1, 7, 64, 1 << 20])
def test_sha256_file_streams_exact_digest_and_size(tmp_path: Path, chunk_size: int) -> None:
    path = tmp_path / "asset.bin"
    path.write_bytes(ASSET_BYTES)
    assert records.sha256_file(path, chunk_size=chunk_size) == (ASSET_SHA256, len(ASSET_BYTES))


def test_sha256_file_of_empty_file(tmp_path: Path) -> None:
    path = tmp_path / "empty.bin"
    path.write_bytes(b"")
    assert records.sha256_file(str(path)) == (hashlib.sha256(b"").hexdigest(), 0)


@pytest.mark.parametrize("chunk_size", [0, -1, True, 1.5])
def test_sha256_file_rejects_bad_chunk_size(tmp_path: Path, chunk_size: object) -> None:
    path = tmp_path / "asset.bin"
    path.write_bytes(b"x")
    with pytest.raises(ValueError, match="chunk_size must be a positive integer"):
        records.sha256_file(path, chunk_size=chunk_size)  # type: ignore[arg-type]


def test_sha256_file_rejects_missing_file_and_directory(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="not a regular file"):
        records.sha256_file(tmp_path / "missing.bin")
    with pytest.raises(ValueError, match="not a regular file"):
        records.sha256_file(tmp_path)


# --- record shape and validation ------------------------------------------------------


def test_record_fields_are_exactly_the_manifest_fields() -> None:
    assert [f.name for f in fields(records.AssetRecord)] == [
        "record_id",
        "h01_role",
        "collection_id",
        "doi",
        "request_payload",
        "payload_sha256",
        "as_of_utc",
        "vintage_evidence",
        "asset_id",
        "filename",
        "asset_sha256",
        "byte_size",
        "retention_path",
        "verified_by",
        "verified_at_utc",
        "disposition",
        "derived_from",
        "transform_id",
        "ledger_version",
    ]
    assert list(records.RECORD_FIELDS) == [f.name for f in fields(records.AssetRecord)]
    assert records.DISPOSITIONS == ("verified", "mismatch", "unresolved")
    assert len(records.H01_ROLES) == 4


def test_record_is_frozen() -> None:
    rec = _record()
    with pytest.raises(AttributeError):
        rec.disposition = "verified"  # type: ignore[misc]


@pytest.mark.parametrize(
    "changes",
    [
        {},
        {"disposition": "verified", "verified_by": VERIFIER, "verified_at_utc": VERIFIED_AT},
        {"disposition": "mismatch", "verified_by": VERIFIER, "verified_at_utc": VERIFIED_AT},
        {"verified_by": VERIFIER, "verified_at_utc": "2025-03-01T12:00:00.123456Z"},
        {"as_of_utc": "2025-03-01T10:00:00Z"},
        {"as_of_utc": "2025-03-01T10:00:00Z/2025-03-01T10:00:00Z"},
        {"as_of_utc": None, "vintage_evidence": None},
        {"doi": None, "h01_role": "RONI regime label", "collection_id": "NOAA CPC RONI table"},
        {"doi": "10.5067/2E096JV59PK7", "h01_role": "MERRA-2 structural sensitivity"},
        {"h01_role": "OISST context/diagnostic", "doi": "10.25921/RE9P-PT57"},
        {"request_payload": {}, "payload_sha256": records.payload_sha256({})},
        {
            "asset_id": None,
            "filename": None,
            "asset_sha256": None,
            "byte_size": None,
            "retention_path": None,
        },
        {"byte_size": 0, "filename": "oisst-avhrr-v02r01.19820101.nc"},
        {"record_id": "A" * 250},
    ],
)
def test_valid_records_pass(changes: dict[str, object]) -> None:
    records.validate_record(_record(**changes))


def test_valid_derived_records_pass() -> None:
    records.validate_record(_derived())
    records.validate_record(
        _derived(
            derived_from=("era5-winds-0001",),
            transform_id="H01-T-SHEAR-v1",
            ledger_version="H01-LEDGER-1.0.0",
        )
    )
    for transform_id in config.TRANSFORM_IDS:
        records.validate_record(_derived(transform_id=transform_id))


def test_validate_rejects_non_record() -> None:
    with pytest.raises(ValueError, match="not an AssetRecord: dict"):
        records.validate_record({"record_id": "x"})  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"record_id": ""}, "record_id must be 1-250"),
        ({"record_id": "../escape"}, "record_id must be 1-250"),
        ({"record_id": ".hidden"}, "record_id must be 1-250"),
        ({"record_id": "a/b"}, "record_id must be 1-250"),
        ({"record_id": "with space"}, "record_id must be 1-250"),
        ({"record_id": "A" * 251}, "record_id must be 1-250"),
        ({"record_id": 7}, "record_id must be 1-250"),
        ({"h01_role": "ERA5 reference context"}, "h01_role must be one of"),
        ({"h01_role": "era5 final reference"}, "h01_role must be one of"),
        ({"collection_id": ""}, "collection_id must be a non-empty string"),
        ({"collection_id": "   "}, "collection_id must be a non-empty string"),
        ({"collection_id": None}, "collection_id must be a non-empty string"),
        ({"doi": ""}, "doi must look like"),
        ({"doi": "doi:10.24381/cds.6860a573"}, "doi must look like"),
        ({"doi": "10.24381"}, "doi must look like"),
        ({"doi": 10.24381}, "doi must look like"),
        ({"payload_sha256": None}, "payload_sha256 must be 64 lowercase hex"),
        ({"payload_sha256": "A" * 64}, "payload_sha256 must be 64 lowercase hex"),
        ({"payload_sha256": "0" * 64}, "payload_sha256 does not match"),
        (
            {"request_payload": {**WIND_PAYLOAD, "area": [40, -180, 0, 180]}},
            "payload_sha256 does not match",
        ),
        ({"request_payload": None}, "payload_sha256 is set but there is no request_payload"),
        ({"request_payload": ["x"]}, "payload must be a mapping"),
        ({"as_of_utc": "2025-03-01 10:00:00Z"}, "as_of_utc must be a UTC timestamp"),
        ({"as_of_utc": "2025-03-01T10:00:00+00:00"}, "as_of_utc must be a UTC timestamp"),
        ({"as_of_utc": "2025-03-01T10:00:00"}, "as_of_utc must be a UTC timestamp"),
        ({"as_of_utc": "2025-03-01T10:00:00.1234567Z"}, "as_of_utc must be a UTC timestamp"),
        ({"as_of_utc": "2025-02-30T10:00:00Z"}, "as_of_utc is not a valid calendar time"),
        ({"as_of_utc": "2025-03-01T24:00:00Z"}, "as_of_utc is not a valid calendar time"),
        ({"as_of_utc": "2025-03-01T10:00:00Z/"}, "as_of_utc must be a UTC timestamp"),
        (
            {"as_of_utc": "2025-03-01T10:00:00Z/2025-03-01T11:00:00Z/2025-03-01T12:00:00Z"},
            "as_of_utc must be a UTC timestamp",
        ),
        (
            {"as_of_utc": "2025-03-01T10:00:00.5Z/2025-03-01T10:00:00.25Z"},
            "submission is after the provider response",
        ),
        ({"as_of_utc": 20250301}, "as_of_utc must be a UTC timestamp"),
        ({"vintage_evidence": ""}, "vintage_evidence must be a non-empty string"),
        ({"asset_id": ""}, "asset_id must be a non-empty string"),
        ({"filename": ""}, "filename must be a non-empty string"),
        ({"filename": "dir/file.grib"}, "filename must be a provider-native file name"),
        ({"filename": ".."}, "filename must be a provider-native file name"),
        ({"filename": "."}, "filename must be a provider-native file name"),
        ({"filename": "a\x00b"}, "filename must be a provider-native file name"),
        ({"asset_sha256": ASSET_SHA256.upper()}, "asset_sha256 must be 64 lowercase hex"),
        ({"asset_sha256": ASSET_SHA256[:-1]}, "asset_sha256 must be 64 lowercase hex"),
        ({"asset_sha256": "g" * 64}, "asset_sha256 must be 64 lowercase hex"),
        ({"asset_sha256": ASSET_SHA256 + "\n"}, "asset_sha256 must be 64 lowercase hex"),
        ({"byte_size": -1}, "byte_size must be a non-negative integer"),
        ({"byte_size": True}, "byte_size must be a non-negative integer"),
        ({"byte_size": 10.0}, "byte_size must be a non-negative integer"),
        ({"retention_path": ""}, "retention_path must be a non-empty string"),
        ({"retention_path": "relative/synthetic.grib"}, "retention_path must be absolute"),
        ({"verified_by": ""}, "verified_by must be a non-empty string"),
        ({"verified_at_utc": "yesterday"}, "verified_at_utc must be a UTC timestamp"),
        ({"disposition": "pending"}, "disposition must be one of"),
        ({"disposition": "Verified"}, "disposition must be one of"),
        (
            {"disposition": "verified", "verified_at_utc": VERIFIED_AT},
            "needs verified_by and verified_at_utc",
        ),
        (
            {"disposition": "mismatch", "verified_by": VERIFIER},
            "needs verified_by and verified_at_utc",
        ),
    ],
)
def test_invalid_records_are_rejected(changes: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        records.validate_record(_record(**changes))


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"derived_from": ["oisst-day-19820101"]}, "derived_from must be a tuple"),
        ({"derived_from": ()}, "must name its parent record_id values"),
        (
            {"derived_from": (), "transform_id": None, "ledger_version": "H01-LEDGER-1.0.0"},
            "must name its parent record_id values",
        ),
        ({"transform_id": None}, "must name a registered transform id"),
        ({"transform_id": "H01-T-OISST-D2M-v2"}, "must name a registered transform id"),
        ({"transform_id": config.NULL_ID}, "must name a registered transform id"),
        ({"derived_from": ("../parent",)}, "derived_from must be 1-250"),
        ({"derived_from": (None,)}, "derived_from must be 1-250"),
        ({"derived_from": ("p-1", "p-2", "p-1")}, "derived_from repeats a parent"),
        ({"derived_from": ("oisst-monthly-198201",)}, "names itself as a parent"),
        ({"ledger_version": ""}, "ledger_version must be a non-empty string"),
    ],
)
def test_invalid_derived_records_are_rejected(changes: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        records.validate_record(_derived(**changes))


def test_transform_id_alone_marks_a_record_as_derived() -> None:
    with pytest.raises(ValueError, match="must name its parent record_id values"):
        records.validate_record(_record(transform_id="H01-T-SHEAR-v1"))


# --- repository guard -----------------------------------------------------------------


def test_paths_inside_the_repository_are_refused(repo: Path) -> None:
    for inside in (
        repo,
        repo / "data",
        repo / "data" / "asset.nc",
        repo / "new" / "deeper" / "record.json",
        repo / "data" / ".." / "data" / "x.json",
        str(repo / "data"),
    ):
        with pytest.raises(ValueError, match="is inside the repository"):
            records.assert_outside_repository(inside, repo)


def test_path_through_a_file_inside_the_repository_is_refused(repo: Path) -> None:
    (repo / "file.txt").write_text("x")
    with pytest.raises(ValueError, match="is inside the repository"):
        records.assert_outside_repository(repo / "file.txt" / "sub", repo)


def test_paths_outside_the_repository_pass(tmp_path: Path, repo: Path, retention: Path) -> None:
    sibling = tmp_path / "repo-records"
    sibling.mkdir()
    records.assert_outside_repository(sibling, repo)
    records.assert_outside_repository(sibling / "missing" / "record.json", repo)
    records.assert_outside_repository(retention / "records", repo)
    records.assert_outside_repository(tmp_path, repo)
    records.assert_outside_repository(repo / ".." / "repo-records", repo)


def test_symlink_into_the_repository_is_refused(tmp_path: Path, repo: Path) -> None:
    link = tmp_path / "looks-outside"
    link.symlink_to(repo / "data", target_is_directory=True)
    with pytest.raises(ValueError, match="is inside the repository"):
        records.assert_outside_repository(link / "record.json", repo)


def test_symlinked_repository_root_is_resolved(tmp_path: Path, repo: Path) -> None:
    root_link = tmp_path / "repo-link"
    root_link.symlink_to(repo, target_is_directory=True)
    with pytest.raises(ValueError, match="is inside the repository"):
        records.assert_outside_repository(repo / "data", root_link)


def test_case_variant_alias_follows_filesystem_identity(tmp_path: Path, repo: Path) -> None:
    alias = tmp_path / "REPO" / "data" / "record.json"
    if (tmp_path / "REPO").exists():  # case-insensitive volume: the alias is the repository
        with pytest.raises(ValueError, match="is inside the repository"):
            records.assert_outside_repository(alias, repo)
    else:  # case-sensitive volume: a different, non-existent location
        records.assert_outside_repository(alias, repo)


def test_repository_root_must_exist(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="repository root is not an existing directory"):
        records.assert_outside_repository(tmp_path / "x", tmp_path / "no-repo")
    not_a_dir = tmp_path / "file"
    not_a_dir.write_text("x")
    with pytest.raises(ValueError, match="repository root is not an existing directory"):
        records.assert_outside_repository(tmp_path / "x", not_a_dir)


# --- writing and reading --------------------------------------------------------------


def test_write_record_writes_canonical_json_once(retention: Path, repo: Path) -> None:
    rec = _record(retention_path=str(retention / "synthetic.grib"))
    path = records.write_record(rec, retention / "records", repo)
    assert path == (retention / "records" / "era5-winds-0001.json").resolve()
    raw = path.read_bytes()
    assert raw.endswith(b"\n")
    assert raw.count(b"\n") == 1
    assert raw[:-1] == records.canonical_payload(records.record_to_dict(rec))
    data = json.loads(raw)
    assert list(data) == sorted(records.RECORD_FIELDS)
    assert data["payload_sha256"] == records.payload_sha256(data["request_payload"])
    assert stat.S_IMODE(path.stat().st_mode) == 0o400
    assert sorted(p.name for p in path.parent.iterdir()) == ["era5-winds-0001.json"]


def test_write_record_refuses_to_overwrite(retention: Path, repo: Path) -> None:
    rec = _record()
    path = records.write_record(rec, retention / "records", repo)
    original = path.read_bytes()
    changed = _record(vintage_evidence="something else")
    with pytest.raises(ValueError, match=r"already exists .* immutable once written"):
        records.write_record(changed, retention / "records", repo)
    with pytest.raises(ValueError, match="already exists"):
        records.write_record(rec, retention / "records", repo)
    assert path.read_bytes() == original
    assert sorted(p.name for p in path.parent.iterdir()) == ["era5-winds-0001.json"]


def test_write_record_refuses_directory_inside_repository(repo: Path) -> None:
    with pytest.raises(ValueError, match="is inside the repository"):
        records.write_record(_record(), repo / "data", repo)
    assert list((repo / "data").iterdir()) == []


def test_write_record_refuses_retention_path_inside_repository(retention: Path, repo: Path) -> None:
    rec = _record(retention_path=str(repo / "data" / "synthetic.grib"))
    with pytest.raises(ValueError, match="is inside the repository"):
        records.write_record(rec, retention / "records", repo)
    assert list((retention / "records").iterdir()) == []


def test_write_record_validates_before_writing(retention: Path, repo: Path) -> None:
    with pytest.raises(ValueError, match="disposition must be one of"):
        records.write_record(_record(disposition="ok"), retention / "records", repo)
    assert list((retention / "records").iterdir()) == []


def test_write_record_needs_an_existing_directory(retention: Path, repo: Path) -> None:
    with pytest.raises(ValueError, match="records directory is not an existing directory"):
        records.write_record(_record(), retention / "absent", repo)
    assert not (retention / "absent").exists()


def test_write_record_without_retention_path(retention: Path, repo: Path) -> None:
    rec = _record(
        asset_id=None, filename=None, asset_sha256=None, byte_size=None, retention_path=None
    )
    path = records.write_record(rec, str(retention / "records"), str(repo))
    assert records.read_record(path) == rec


def test_failed_link_leaves_no_partial_record(
    retention: Path, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def refuse(src: str, dst: object) -> None:
        raise PermissionError("synthetic link failure")

    monkeypatch.setattr(records.os, "link", refuse)
    with pytest.raises(PermissionError, match="synthetic link failure"):
        records.write_record(_record(), retention / "records", repo)
    assert list((retention / "records").iterdir()) == []


def test_read_record_round_trips(retention: Path, repo: Path) -> None:
    rec = _record(
        request_payload=MappingProxyType({"variable": ("u", "v"), "level": 200.0}),
        payload_sha256=records.payload_sha256({"variable": ["u", "v"], "level": 200.0}),
        disposition="verified",
        verified_by=VERIFIER,
        verified_at_utc=VERIFIED_AT,
    )
    path = records.write_record(rec, retention / "records", repo)
    loaded = records.read_record(path)
    assert loaded.request_payload == {"variable": ["u", "v"], "level": 200.0}
    assert loaded.payload_sha256 == rec.payload_sha256
    assert records.record_to_dict(loaded) == records.record_to_dict(rec)


def test_read_record_round_trips_derived(retention: Path, repo: Path) -> None:
    rec = _derived(ledger_version="H01-LEDGER-1.0.0")
    path = records.write_record(rec, retention / "records", repo)
    loaded = records.read_record(path)
    assert loaded == rec
    assert loaded.derived_from == ("oisst-day-19820101", "oisst-day-19820102")


def _write_raw(directory: Path, name: str, raw: bytes) -> Path:
    path = directory / name
    path.write_bytes(raw)
    return path


def test_read_record_rejects_edited_or_malformed_files(tmp_path: Path) -> None:
    rec = _record()
    canonical = records.canonical_payload(records.record_to_dict(rec)) + b"\n"
    good = _write_raw(tmp_path, "era5-winds-0001.json", canonical)
    assert records.read_record(good) == rec

    pretty = json.dumps(records.record_to_dict(rec), sort_keys=True, indent=1).encode()
    edited = _write_raw(tmp_path, "pretty", pretty)
    with pytest.raises(ValueError, match="does not hold record era5-winds-0001"):
        records.read_record(edited)
    renamed = _write_raw(tmp_path, "era5-winds-0001.json", pretty)
    with pytest.raises(ValueError, match="not in canonical record form"):
        records.read_record(renamed)
    no_newline = _write_raw(tmp_path, "era5-winds-0001.json", canonical[:-1])
    with pytest.raises(ValueError, match="not in canonical record form"):
        records.read_record(no_newline)

    cases = [
        (b"not json", "is not a JSON record"),
        (b"\xff\xfe", "is not a JSON record"),
        (b'{"x": NaN}', "non-finite JSON constant NaN"),
        (b"[1, 2]", "does not hold a JSON object"),
        (b"{}", "record fields differ from the section 4 format"),
    ]
    for raw, message in cases:
        bad = _write_raw(tmp_path, "bad.json", raw)
        with pytest.raises(ValueError, match=message):
            records.read_record(bad)


def test_record_from_dict_requires_exact_fields() -> None:
    data = records.record_to_dict(_record())
    assert records.record_from_dict(data) == _record()
    missing = {k: v for k, v in data.items() if k != "ledger_version"}
    with pytest.raises(ValueError, match=r"missing \['ledger_version'\], unexpected \[\]"):
        records.record_from_dict(missing)
    with pytest.raises(ValueError, match=r"missing \[\], unexpected \['extra'\]"):
        records.record_from_dict({**data, "extra": 1})
    with pytest.raises(ValueError, match="record data must be a mapping, not list"):
        records.record_from_dict([])  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="derived_from must be a tuple"):
        records.record_from_dict({**data, "derived_from": "p-1"})
    with pytest.raises(ValueError, match="byte_size must be a non-negative integer"):
        records.record_from_dict({**data, "byte_size": "42"})


# --- verification ---------------------------------------------------------------------


@pytest.fixture
def asset(tmp_path: Path) -> Path:
    path = tmp_path / "delivered" / "synthetic.grib"
    path.parent.mkdir()
    path.write_bytes(ASSET_BYTES)
    return path


def test_verify_asset_match_returns_verified_copy(asset: Path) -> None:
    rec = _record()
    result = records.verify_asset(rec, asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)
    assert result.disposition == "verified"
    assert (result.verified_by, result.verified_at_utc) == (VERIFIER, VERIFIED_AT)
    assert result == replace(
        rec, disposition="verified", verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
    )
    assert rec.disposition == "unresolved"
    records.validate_record(result)


def test_verify_asset_uses_recorded_verifier_and_reverifies(asset: Path) -> None:
    rec = _record(verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)
    result = records.verify_asset(rec, str(asset))
    assert result.disposition == "verified"
    later = "2026-01-01T00:00:00Z"
    again = records.verify_asset(result, asset, verified_at_utc=later)
    assert (again.disposition, again.verified_by, again.verified_at_utc) == (
        "verified",
        VERIFIER,
        later,
    )


@pytest.mark.parametrize(
    "changes",
    [
        {"asset_sha256": hashlib.sha256(b"other").hexdigest()},
        {"byte_size": len(ASSET_BYTES) + 1},
        {"filename": "renamed.grib"},
    ],
)
def test_verify_asset_mismatch(asset: Path, changes: dict[str, object]) -> None:
    result = records.verify_asset(
        _record(**changes), asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
    )
    assert result.disposition == "mismatch"
    assert (result.verified_by, result.verified_at_utc) == (VERIFIER, VERIFIED_AT)
    records.validate_record(result)


def test_verify_asset_detects_changed_bytes(asset: Path) -> None:
    rec = records.verify_asset(_record(), asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)
    asset.write_bytes(ASSET_BYTES[:-1] + b"\xff")
    assert records.verify_asset(rec, asset).disposition == "mismatch"


def test_verify_asset_refuses_a_recorded_mismatch(asset: Path) -> None:
    rec = _record(disposition="mismatch", verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)
    with pytest.raises(ValueError, match="a mismatch is a stop, not a retry"):
        records.verify_asset(rec, asset)


@pytest.mark.parametrize("missing", ["filename", "asset_sha256", "byte_size"])
def test_verify_asset_needs_expected_values(asset: Path, missing: str) -> None:
    rec = _record(**{missing: None})
    with pytest.raises(ValueError, match="needs filename, asset_sha256, and byte_size"):
        records.verify_asset(rec, asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)


def test_verify_asset_needs_a_verifier_and_time(asset: Path) -> None:
    with pytest.raises(ValueError, match="needs verified_by and verified_at_utc"):
        records.verify_asset(_record(), asset)
    with pytest.raises(ValueError, match="needs verified_by and verified_at_utc"):
        records.verify_asset(_record(), asset, verified_by=VERIFIER)
    with pytest.raises(ValueError, match="verified_at_utc must be a UTC timestamp"):
        records.verify_asset(_record(), asset, verified_by=VERIFIER, verified_at_utc="now")


def test_verify_asset_validates_the_input_record(asset: Path) -> None:
    with pytest.raises(ValueError, match="h01_role must be one of"):
        records.verify_asset(_record(h01_role="unknown"), asset)


def test_verify_asset_requires_a_file(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="not a regular file"):
        records.verify_asset(
            _record(),
            tmp_path / "synthetic.grib",
            verified_by=VERIFIER,
            verified_at_utc=VERIFIED_AT,
        )


def test_written_and_verified_records_stay_outside_git(
    asset: Path, retention: Path, repo: Path
) -> None:
    verified = records.verify_asset(
        _record(retention_path=str(asset)), asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
    )
    path = records.write_record(verified, retention / "records", repo)
    assert records.read_record(path).disposition == "verified"
    assert os.path.commonpath([path, repo.resolve()]) != str(repo.resolve())
