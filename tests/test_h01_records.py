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
RESPONSE_AT = "2025-03-01T11:30:00.5Z"
VERIFIER = "theonlymuffinbot"
VERIFIED_AT = "2025-03-01T12:00:00Z"
SECOND_VERIFIER = "synthetic-second-verifier"
LATER = "2026-01-01T00:00:00Z"
NO_ASSET: dict[str, object] = {
    "asset_id": None,
    "filename": None,
    "asset_sha256": None,
    "byte_size": None,
    "retention_path": None,
}


def _record(**changes: object) -> records.AssetRecord:
    base = records.AssetRecord(
        record_id="era5-winds-0001",
        h01_role="ERA5 final reference",
        collection_id="reanalysis-era5-pressure-levels-monthly-means",
        doi="10.24381/cds.6860a573",
        request_payload=WIND_PAYLOAD,
        payload_sha256=records.payload_sha256(WIND_PAYLOAD),
        as_of_utc=f"2025-03-01T10:00:00Z/{RESPONSE_AT}",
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


def _verified() -> dict[str, object]:
    return {"disposition": "verified", "verified_by": VERIFIER, "verified_at_utc": VERIFIED_AT}


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Create an empty repository root with a ``data`` directory under ``tmp_path``."""
    root = tmp_path / "repo"
    (root / "data").mkdir(parents=True)
    return root


@pytest.fixture
def retention(tmp_path: Path) -> Path:
    """The approved retention location (synthetic), with a records directory."""
    root = tmp_path / "retention"
    (root / "records").mkdir(parents=True)
    return root


def _retained(retention: Path, **changes: object) -> records.AssetRecord:
    return _record(**{"retention_path": str(retention / "synthetic.grib"), **changes})


def _write(rec: records.AssetRecord, retention: Path, repo: Path) -> Path:
    return records.write_record(rec, retention / "records", repo, approved_root=retention)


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


def test_canonical_payload_accepts_a_shared_non_cyclic_container() -> None:
    shared = ["200", "850"]
    payload = {"a": shared, "b": {"c": shared}, "d": (shared, shared)}
    expected = b'{"a":["200","850"],"b":{"c":["200","850"]},"d":[["200","850"],["200","850"]]}'
    assert records.canonical_payload(payload) == expected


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


def test_canonical_payload_rejects_cycles() -> None:
    cyclic_map: dict[str, object] = {}
    cyclic_map["self"] = cyclic_map
    with pytest.raises(ValueError, match=r"payload\.self: a container that contains itself"):
        records.canonical_payload(cyclic_map)
    cyclic_list: list[object] = []
    cyclic_list.append(cyclic_list)
    with pytest.raises(ValueError, match=r"payload\.x\[0\]: a container that contains itself"):
        records.canonical_payload({"x": cyclic_list})


def _deeply_nested(depth: int) -> object:
    nested: object = "leaf"
    for _ in range(depth):
        nested = [nested]
    return nested


def test_canonical_payload_rejects_excessive_nesting() -> None:
    with pytest.raises(ValueError, match="payload is nested too deeply to be JSON data"):
        records.canonical_payload({"x": _deeply_nested(5000)})


def test_record_to_dict_rejects_excessive_nesting() -> None:
    rec = _record(request_payload={"x": _deeply_nested(5000)})
    with pytest.raises(ValueError, match="request_payload is nested too deeply"):
        records.record_to_dict(rec)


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


def test_sha256_file_reports_an_unreadable_file_as_value_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = tmp_path / "asset.bin"
    path.write_bytes(b"x")

    def refuse(self: Path, *args: object, **kwargs: object) -> object:
        raise PermissionError(13, "synthetic permission failure", str(self))

    monkeypatch.setattr(Path, "open", refuse)
    with pytest.raises(ValueError, match=r"cannot read .*synthetic permission failure"):
        records.sha256_file(path)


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
    assert records.H01_ROLES == (
        "OISST context/diagnostic",
        "ERA5 final reference",
        "MERRA-2 structural sensitivity",
        records.RONI_ROLE,
    )


def test_record_is_frozen() -> None:
    rec = _record()
    with pytest.raises(AttributeError):
        rec.disposition = "verified"  # type: ignore[misc]


@pytest.mark.parametrize(
    "changes",
    [
        {},
        _verified(),
        {**_verified(), "disposition": "mismatch"},
        {**_verified(), "verified_at_utc": "2025-03-01T12:00:00.123456Z"},
        {**_verified(), "verified_at_utc": RESPONSE_AT},
        {"as_of_utc": "2025-03-01T10:00:00Z/2025-03-01T10:00:00Z"},
        {"vintage_evidence": None, "asset_id": None, "retention_path": None},
        {"doi": None, "h01_role": records.RONI_ROLE, "collection_id": "NOAA CPC RONI table"},
        {"doi": "10.5067/2E096JV59PK7", "h01_role": "MERRA-2 structural sensitivity"},
        {"h01_role": "OISST context/diagnostic", "doi": "10.25921/RE9P-PT57"},
        {"request_payload": {}, "payload_sha256": records.payload_sha256({})},
        {"request_payload": None, "payload_sha256": None},
        {**NO_ASSET},
        {**NO_ASSET, "as_of_utc": "2025-03-01T10:00:00Z"},
        {**NO_ASSET, "as_of_utc": None},
        {"byte_size": 0, "filename": "oisst-avhrr-v02r01.19820101.nc"},
        {"record_id": "a" * 250},
        {"record_id": "0.era5_winds-a"},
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
    # A derived artifact has no provider submission/response, so either form or
    # none is accepted; its output may be bound without an asset yet.
    records.validate_record(_derived(as_of_utc=None))
    records.validate_record(_derived(as_of_utc="2025-03-02T00:00:00Z/2025-03-02T00:00:01Z"))
    records.validate_record(_derived(**NO_ASSET))
    records.validate_record(_derived(as_of_utc=None, **_verified()))
    records.validate_record(_derived(**{**_verified(), "verified_at_utc": "2025-03-02T00:00:00Z"}))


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
        ({"record_id": "a" * 251}, "record_id must be 1-250"),
        ({"record_id": 7}, "record_id must be 1-250"),
        ({"record_id": "ERA5-winds-0001"}, "record_id must be 1-250 .* lowercase"),
        ({"record_id": "A" * 250}, "record_id must be 1-250"),
        ({"h01_role": "ERA5 reference context"}, "h01_role must be one of"),
        ({"h01_role": "era5 final reference"}, "h01_role must be one of"),
        ({"collection_id": ""}, "collection_id must be a non-empty string"),
        ({"collection_id": "   "}, "collection_id must be a non-empty string"),
        ({"collection_id": None}, "collection_id must be a non-empty string"),
        ({"doi": ""}, "doi must look like"),
        ({"doi": "doi:10.24381/cds.6860a573"}, "doi must look like"),
        ({"doi": "10.24381"}, "doi must look like"),
        ({"doi": 10.24381}, "doi must look like"),
        ({"doi": None}, "doi is required for h01_role 'ERA5 final reference'"),
        (
            {"doi": None, "h01_role": "OISST context/diagnostic"},
            "doi is required for h01_role 'OISST context/diagnostic'",
        ),
        (
            {"doi": None, "h01_role": "MERRA-2 structural sensitivity"},
            "doi is required for h01_role 'MERRA-2 structural sensitivity'",
        ),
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
        ({"as_of_utc": "2025-03-01T10:00:00Z"}, "must be the UTC 'submission/response' pair"),
        ({"as_of_utc": None}, "must be the UTC 'submission/response' pair"),
        (
            {"as_of_utc": None, "request_payload": None, "payload_sha256": None},
            "must be the UTC 'submission/response' pair",
        ),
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
    "changes",
    [
        {"verified_by": VERIFIER, "verified_at_utc": VERIFIED_AT},
        {"verified_by": VERIFIER},
        {"verified_at_utc": VERIFIED_AT},
    ],
)
def test_unresolved_record_carries_no_verification_act(changes: dict[str, object]) -> None:
    with pytest.raises(ValueError, match="'unresolved' records no verification act"):
        records.validate_record(_record(**changes))


@pytest.mark.parametrize("disposition", ["verified", "mismatch"])
@pytest.mark.parametrize(
    "missing",
    [
        dict(NO_ASSET),
        {"retention_path": None},
    ],
)
def test_verification_outcome_needs_the_checked_values(
    disposition: str, missing: dict[str, object]
) -> None:
    rec = _record(**{**_verified(), "disposition": disposition, **missing})
    with pytest.raises(
        ValueError, match="needs filename, asset_sha256, byte_size, and retention_path"
    ):
        records.validate_record(rec)


@pytest.mark.parametrize(
    "missing",
    [("filename",), ("asset_sha256",), ("byte_size",), ("filename", "byte_size")],
)
def test_partial_asset_groups_are_rejected(missing: tuple[str, ...]) -> None:
    rec = _record(**dict.fromkeys(missing))
    with pytest.raises(ValueError, match="recorded together or not at all"):
        records.validate_record(rec)


def test_retention_path_needs_the_asset_fields() -> None:
    rec = _record(**{**NO_ASSET, "retention_path": "/nonexistent-h01-retention/x.grib"})
    with pytest.raises(ValueError, match="retention_path names a retained file"):
        records.validate_record(rec)


def test_a_record_must_bind_something() -> None:
    rec = _record(request_payload=None, payload_sha256=None, **NO_ASSET)
    with pytest.raises(ValueError, match="binds none"):
        records.validate_record(rec)


@pytest.mark.parametrize(
    ("record", "message"),
    [
        (
            _record(**{**_verified(), "verified_at_utc": "1999-01-01T00:00:00Z"}),
            "verified_at_utc 1999-01-01T00:00:00Z is before the last as_of_utc time",
        ),
        (
            _record(**{**_verified(), "verified_at_utc": "2025-03-01T11:30:00.4Z"}),
            "is before the last as_of_utc time",
        ),
        (
            _derived(**{**_verified(), "verified_at_utc": "2025-03-01T23:59:59Z"}),
            "is before the last as_of_utc time 2025-03-02T00:00:00Z",
        ),
    ],
)
def test_verification_cannot_predate_delivery(record: records.AssetRecord, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        records.validate_record(record)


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
        ({"derived_from": ("OISST-day-19820101",)}, "derived_from must be 1-250"),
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


def test_symlink_loop_is_a_value_error(tmp_path: Path, repo: Path) -> None:
    loop = tmp_path / "loop"
    loop.symlink_to(loop)
    with pytest.raises(ValueError, match="cannot resolve path"):
        records.assert_outside_repository(loop / "record.json", repo)


def test_unexaminable_ancestor_is_a_value_error(
    tmp_path: Path, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    real_stat = Path.stat

    def guarded(self: Path, *args: object, **kwargs: object) -> os.stat_result:
        if self.name == "locked":
            raise PermissionError(13, "synthetic permission failure", str(self))
        return real_stat(self, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(Path, "stat", guarded)
    with pytest.raises(ValueError, match=r"cannot examine .*locked"):
        records.assert_outside_repository(tmp_path / "locked" / "record.json", repo)


def _linked_worktree(main: Path) -> Path:
    """A main working tree at ``main`` with a linked worktree inside it; return the worktree.

    The layout this project runs code from: ``<repo>/.claude/worktrees/<name>``,
    whose ``.git`` is a file naming its gitdir under the main ``.git``.
    """
    gitdir = main / ".git" / "worktrees" / "wt"
    gitdir.mkdir(parents=True)
    (main / "docs").mkdir()
    worktree = main / ".claude" / "worktrees" / "wt"
    (worktree / "docs").mkdir(parents=True)
    (worktree / ".git").write_text(f"gitdir: {gitdir}\n")
    return worktree


def test_main_working_tree_of_a_linked_worktree_is_refused(tmp_path: Path) -> None:
    # Final review round 2: code run from a linked worktree (Stage D runs the
    # frozen code at its bound revision) has that worktree as ``repo_root``;
    # the main working tree is a repository path all the same.
    main = tmp_path / "main"
    worktree = _linked_worktree(main)
    for inside in (
        main,
        main / "docs",
        main / "docs" / "x",
        main / "new" / "deeper" / "record.json",
        main / ".git" / "x",
        worktree / ".." / ".." / ".." / "docs" / "x",
    ):
        with pytest.raises(ValueError, match=r"is inside the Git working tree .*main;"):
            records.assert_outside_repository(inside, worktree)
    with pytest.raises(ValueError, match="is inside the repository"):
        records.assert_outside_repository(worktree / "docs" / "x", worktree)
    retention = tmp_path / "retention"
    retention.mkdir()
    records.assert_outside_repository(retention / "records", worktree)
    records.assert_outside_repository(tmp_path, worktree)


def test_any_other_git_working_tree_is_refused(tmp_path: Path, repo: Path) -> None:
    other = tmp_path / "other-checkout"
    (other / "data").mkdir(parents=True)
    (other / ".git").write_text("gitdir: /elsewhere/.git/worktrees/other\n")
    with pytest.raises(ValueError, match="is inside the Git working tree"):
        records.assert_outside_repository(other / "data" / "record.json", repo)
    link = tmp_path / "looks-outside-git"
    link.symlink_to(other / "data", target_is_directory=True)
    with pytest.raises(ValueError, match="is inside the Git working tree"):
        records.assert_outside_repository(link / "record.json", repo)
    retention = tmp_path / "retention"
    retention.mkdir()
    with pytest.raises(ValueError, match="is inside the Git working tree"):
        records.write_record(
            _retained(retention),
            other / "data",
            repo,
            approved_root=tmp_path,
        )
    assert list((other / "data").iterdir()) == []


def test_unexaminable_git_entry_is_a_value_error(
    tmp_path: Path, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    real_lstat = os.lstat

    def guarded(path: str | os.PathLike[str], *args: object, **kwargs: object) -> os.stat_result:
        if Path(path).parent.name == "locked" and Path(path).name == ".git":
            raise PermissionError(13, "synthetic permission failure", os.fspath(path))
        return real_lstat(path, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(os, "lstat", guarded)
    with pytest.raises(ValueError, match=r"cannot examine .*locked"):
        records.assert_outside_repository(tmp_path / "locked" / "record.json", repo)


# --- file-identity containment --------------------------------------------------------


def test_is_inside_compares_by_file_identity(tmp_path: Path, retention: Path) -> None:
    held = retention / "records"
    assert records.is_inside(held, retention)
    assert records.is_inside(str(held / "new" / "record.json"), str(held))
    assert records.is_inside(held, held)
    assert not records.is_inside(retention, held)
    assert not records.is_inside(tmp_path / "retention-sibling", retention)
    # A missing directory holds nothing; a file holds only itself.
    assert not records.is_inside(held, tmp_path / "missing")
    assert not records.is_inside(held, tmp_path / "missing" / "deeper")
    note = retention / "note.txt"
    note.write_text("x")
    assert records.is_inside(note, note)
    assert not records.is_inside(held, note)
    assert not records.is_inside(held, note / "below")
    # An alias of the directory (here a symlink) is the directory.
    alias = tmp_path / "alias"
    alias.symlink_to(retention, target_is_directory=True)
    assert records.is_inside(held / "record.json", alias)
    variant = tmp_path / "RETENTION"
    # Case-insensitive volume (the approved one): the variant is the directory.
    assert records.is_inside(held, variant) == variant.exists()


def test_is_inside_an_unexaminable_directory_is_a_value_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    real_stat = Path.stat

    def guarded(self: Path, *args: object, **kwargs: object) -> os.stat_result:
        if self.name == "locked":
            raise PermissionError(13, "synthetic permission failure", str(self))
        return real_stat(self, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(Path, "stat", guarded)
    with pytest.raises(ValueError, match=r"cannot examine .*locked"):
        records.is_inside(tmp_path / "x", tmp_path / "locked")


# --- approved retention location ------------------------------------------------------


def test_paths_under_the_approved_location_pass(retention: Path) -> None:
    records.assert_in_retention_location(retention, retention)
    records.assert_in_retention_location(retention / "records", retention)
    records.assert_in_retention_location(str(retention / "new" / "f.grib"), str(retention))
    records.assert_in_retention_location(retention / "records" / ".." / "f.grib", retention)
    records.assert_in_retention_location(retention / "f.grib", retention, allow_root=False)


def test_symlinked_approved_location_is_resolved(tmp_path: Path, retention: Path) -> None:
    link = tmp_path / "retention-link"
    link.symlink_to(retention, target_is_directory=True)
    records.assert_in_retention_location(retention / "f.grib", link)
    records.assert_in_retention_location(link / "f.grib", retention)


@pytest.mark.parametrize(
    "outside",
    [
        Path("/etc/f.grib"),
        Path("/nonexistent-h01-retention/f.grib"),
    ],
)
def test_paths_outside_the_approved_location_are_refused(retention: Path, outside: Path) -> None:
    with pytest.raises(ValueError, match="is not under the approved retention location"):
        records.assert_in_retention_location(outside, retention)


def test_escapes_from_the_approved_location_are_refused(tmp_path: Path, retention: Path) -> None:
    (tmp_path / "outside").mkdir()
    (retention / "escape").symlink_to(tmp_path / "outside", target_is_directory=True)
    for escaping in (
        retention / "escape" / "f.grib",
        retention / ".." / "outside" / "f.grib",
        tmp_path,
    ):
        with pytest.raises(ValueError, match="is not under the approved retention location"):
            records.assert_in_retention_location(escaping, retention)


def test_the_location_itself_is_refused_when_a_path_inside_is_required(retention: Path) -> None:
    with pytest.raises(ValueError, match="is not under the approved retention location"):
        records.assert_in_retention_location(retention, retention, allow_root=False)


def test_approved_location_must_exist(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="approved retention location is not an existing"):
        records.assert_in_retention_location(tmp_path / "x", tmp_path / "absent")


# --- writing and reading --------------------------------------------------------------


def test_write_record_writes_canonical_json_once(retention: Path, repo: Path) -> None:
    rec = _retained(retention)
    path = _write(rec, retention, repo)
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


def test_write_record_into_the_approved_location_itself(retention: Path, repo: Path) -> None:
    path = records.write_record(_retained(retention), retention, repo, approved_root=retention)
    assert path == (retention / "era5-winds-0001.json").resolve()


def test_write_record_refuses_to_overwrite(retention: Path, repo: Path) -> None:
    rec = _retained(retention)
    path = _write(rec, retention, repo)
    original = path.read_bytes()
    changed = _retained(retention, vintage_evidence="something else")
    with pytest.raises(ValueError, match=r"already exists .* immutable once written"):
        _write(changed, retention, repo)
    with pytest.raises(ValueError, match="already exists"):
        _write(rec, retention, repo)
    assert path.read_bytes() == original
    assert sorted(p.name for p in path.parent.iterdir()) == ["era5-winds-0001.json"]


def test_write_record_refuses_a_case_variant_record_id(retention: Path, repo: Path) -> None:
    _write(_retained(retention), retention, repo)
    with pytest.raises(ValueError, match=r"record_id must be 1-250 .* lowercase"):
        _write(_retained(retention, record_id="ERA5-WINDS-0001"), retention, repo)
    assert sorted(p.name for p in (retention / "records").iterdir()) == ["era5-winds-0001.json"]


def test_write_record_refuses_directory_inside_repository(retention: Path, repo: Path) -> None:
    with pytest.raises(ValueError, match="is inside the repository"):
        records.write_record(_retained(retention), repo / "data", repo, approved_root=retention)
    assert list((repo / "data").iterdir()) == []


def test_write_record_refuses_retention_path_inside_repository(retention: Path, repo: Path) -> None:
    rec = _record(retention_path=str(repo / "data" / "synthetic.grib"))
    with pytest.raises(ValueError, match="is inside the repository"):
        _write(rec, retention, repo)
    assert list((retention / "records").iterdir()) == []


def test_write_record_refuses_directory_outside_approved_location(
    tmp_path: Path, retention: Path, repo: Path
) -> None:
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    with pytest.raises(ValueError, match="is not under the approved retention location"):
        records.write_record(_retained(retention), elsewhere, repo, approved_root=retention)
    assert list(elsewhere.iterdir()) == []


@pytest.mark.parametrize(
    "retention_path",
    ["/nonexistent-h01-retention/synthetic.grib", "/etc/synthetic.grib", "{retention}"],
)
def test_write_record_refuses_retention_path_outside_approved_location(
    retention: Path, repo: Path, retention_path: str
) -> None:
    rec = _record(retention_path=retention_path.format(retention=retention))
    with pytest.raises(ValueError, match="is not under the approved retention location"):
        _write(rec, retention, repo)
    assert list((retention / "records").iterdir()) == []


def test_write_record_validates_before_writing(retention: Path, repo: Path) -> None:
    with pytest.raises(ValueError, match="disposition must be one of"):
        _write(_retained(retention, disposition="ok"), retention, repo)
    assert list((retention / "records").iterdir()) == []


def test_write_record_needs_an_existing_directory(retention: Path, repo: Path) -> None:
    with pytest.raises(ValueError, match="records directory is not an existing directory"):
        records.write_record(
            _retained(retention), retention / "absent", repo, approved_root=retention
        )
    assert not (retention / "absent").exists()


def test_write_record_without_retention_path(retention: Path, repo: Path) -> None:
    rec = _record(**NO_ASSET)
    path = records.write_record(
        rec, str(retention / "records"), str(repo), approved_root=str(retention)
    )
    assert records.read_record(path) == rec


def test_failed_link_leaves_no_partial_record(
    retention: Path, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def refuse(src: str, dst: object) -> None:
        raise PermissionError("synthetic link failure")

    monkeypatch.setattr(records.os, "link", refuse)
    with pytest.raises(PermissionError, match="synthetic link failure"):
        _write(_retained(retention), retention, repo)
    assert list((retention / "records").iterdir()) == []


def test_read_record_round_trips(retention: Path, repo: Path) -> None:
    rec = _retained(
        retention,
        request_payload=MappingProxyType({"variable": ("u", "v"), "level": 200.0}),
        payload_sha256=records.payload_sha256({"variable": ["u", "v"], "level": 200.0}),
        **_verified(),
    )
    path = _write(rec, retention, repo)
    loaded = records.read_record(path)
    assert loaded.request_payload == {"variable": ["u", "v"], "level": 200.0}
    assert loaded.payload_sha256 == rec.payload_sha256
    assert records.record_to_dict(loaded) == records.record_to_dict(rec)


def test_read_record_round_trips_derived(retention: Path, repo: Path) -> None:
    rec = _derived(
        ledger_version="H01-LEDGER-1.0.0", retention_path=str(retention / "oisst-198201.npy")
    )
    path = _write(rec, retention, repo)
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


def test_read_record_reports_unreadable_paths_as_value_errors(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match=r"cannot read record .*nope\.json"):
        records.read_record(tmp_path / "nope.json")
    with pytest.raises(ValueError, match="cannot read record"):
        records.read_record(tmp_path)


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
def asset(retention: Path) -> Path:
    """A synthetic delivered file at its retention path, under its native name."""
    path = retention / "synthetic.grib"
    path.write_bytes(ASSET_BYTES)
    return path


def _at(asset: Path, **changes: object) -> records.AssetRecord:
    return _record(**{"retention_path": str(asset), **changes})


def test_verify_asset_match_returns_verified_copy(asset: Path) -> None:
    rec = _at(asset)
    result = records.verify_asset(rec, asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)
    assert result.disposition == "verified"
    assert (result.verified_by, result.verified_at_utc) == (VERIFIER, VERIFIED_AT)
    assert result == replace(rec, **_verified())  # type: ignore[arg-type]
    assert rec.disposition == "unresolved"
    records.validate_record(result)


def test_verify_asset_records_each_new_act(asset: Path) -> None:
    first = records.verify_asset(
        _at(asset), str(asset), verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
    )
    again = records.verify_asset(first, asset, verified_by=SECOND_VERIFIER, verified_at_utc=LATER)
    assert (again.disposition, again.verified_by, again.verified_at_utc) == (
        "verified",
        SECOND_VERIFIER,
        LATER,
    )
    assert (first.verified_by, first.verified_at_utc) == (VERIFIER, VERIFIED_AT)


def test_verify_asset_accepts_another_spelling_of_the_retention_path(
    asset: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(asset.parent)
    result = records.verify_asset(
        _at(asset), "synthetic.grib", verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
    )
    assert result.disposition == "verified"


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
        _at(asset, **changes), asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
    )
    assert result.disposition == "mismatch"
    assert (result.verified_by, result.verified_at_utc) == (VERIFIER, VERIFIED_AT)
    records.validate_record(result)


def test_verify_asset_records_a_later_mismatch_as_its_own_act(asset: Path) -> None:
    rec = records.verify_asset(_at(asset), asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)
    asset.write_bytes(ASSET_BYTES[:-1] + b"\xff")
    result = records.verify_asset(rec, asset, verified_by=SECOND_VERIFIER, verified_at_utc=LATER)
    assert (result.disposition, result.verified_by, result.verified_at_utc) == (
        "mismatch",
        SECOND_VERIFIER,
        LATER,
    )


def test_verify_asset_refuses_a_recorded_mismatch(asset: Path) -> None:
    rec = _at(asset, **{**_verified(), "disposition": "mismatch"})
    with pytest.raises(ValueError, match="a mismatch is a stop, not a retry"):
        records.verify_asset(rec, asset, verified_by=SECOND_VERIFIER, verified_at_utc=LATER)


@pytest.mark.parametrize("missing", [dict(NO_ASSET), {"retention_path": None}])
def test_verify_asset_needs_a_retained_asset(asset: Path, missing: dict[str, object]) -> None:
    rec = _at(asset, **missing)
    with pytest.raises(ValueError, match="has no retained asset to verify"):
        records.verify_asset(rec, asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)


@pytest.mark.parametrize(
    ("verified_by", "verified_at_utc", "message"),
    [
        (None, None, "needs verified_by and verified_at_utc"),
        (VERIFIER, None, "needs verified_by and verified_at_utc"),
        (None, VERIFIED_AT, "needs verified_by and verified_at_utc"),
        ("", VERIFIED_AT, "verified_by must be a non-empty string"),
        (VERIFIER, "now", "verified_at_utc must be a UTC timestamp"),
        (VERIFIER, "2025-03-01T11:00:00Z", "is before the last as_of_utc time"),
    ],
)
def test_verify_asset_needs_a_valid_verifier_and_time(
    asset: Path, verified_by: object, verified_at_utc: object, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        records.verify_asset(
            _at(asset),
            asset,
            verified_by=verified_by,  # type: ignore[arg-type]
            verified_at_utc=verified_at_utc,  # type: ignore[arg-type]
        )


def test_verify_asset_validates_the_input_record(asset: Path) -> None:
    with pytest.raises(ValueError, match="h01_role must be one of"):
        records.verify_asset(
            _at(asset, h01_role="unknown"),
            asset,
            verified_by=VERIFIER,
            verified_at_utc=VERIFIED_AT,
        )


def test_verify_asset_requires_a_file(retention: Path) -> None:
    missing = retention / "synthetic.grib"
    with pytest.raises(ValueError, match="not a regular file"):
        records.verify_asset(
            _at(missing), missing, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
        )


def test_verify_asset_refuses_a_copy_elsewhere(tmp_path: Path, asset: Path) -> None:
    copy = tmp_path / "elsewhere" / "synthetic.grib"
    copy.parent.mkdir()
    copy.write_bytes(ASSET_BYTES)
    with pytest.raises(ValueError, match="is not the recorded retention_path"):
        records.verify_asset(_at(asset), copy, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)


def test_verify_asset_refuses_a_symlink_named_like_the_asset(retention: Path) -> None:
    renamed = retention / "renamed.bin"
    renamed.write_bytes(ASSET_BYTES)
    link = retention / "sub" / "synthetic.grib"
    link.parent.mkdir()
    link.symlink_to(renamed)
    with pytest.raises(ValueError, match="refusing to verify through a symbolic link"):
        records.verify_asset(_at(link), link, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)


def test_verify_asset_refuses_a_symlinked_retention_path(retention: Path, asset: Path) -> None:
    link = retention / "sub" / "synthetic.grib"
    link.parent.mkdir()
    link.symlink_to(asset)
    with pytest.raises(ValueError, match="refusing to verify through a symbolic link"):
        records.verify_asset(_at(link), asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT)


def test_written_and_verified_records_stay_outside_git(
    asset: Path, retention: Path, repo: Path
) -> None:
    verified = records.verify_asset(
        _at(asset), asset, verified_by=VERIFIER, verified_at_utc=VERIFIED_AT
    )
    path = _write(verified, retention, repo)
    assert records.read_record(path).disposition == "verified"
    assert os.path.commonpath([path, repo.resolve()]) != str(repo.resolve())
