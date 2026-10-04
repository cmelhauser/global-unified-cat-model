"""H01 request, asset, and derived-artifact records (manifest section 4).

Implements the section 4 "Request-payload and checksum recording format": one
immutable JSON record per request, per delivered asset, and per derived
artifact, written to the approved retention location outside Git. The
integrity algorithm is SHA-256 (owner-confirmed 2026-09-15). Nothing here
requests, downloads, or reads provider data: callers hand in payloads and
local files, and every check raises ``ValueError`` rather than repairing.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import tempfile
from collections.abc import Mapping
from dataclasses import dataclass, fields, replace
from datetime import datetime
from pathlib import Path
from typing import Any

from scripts.h01 import config

# Section 4 `h01_role` values; each must match a section 1 register row (RONI
# was added to the register under R2(b) on 2026-10-03).
H01_ROLES: tuple[str, ...] = (
    "OISST context/diagnostic",
    "ERA5 final reference",
    "MERRA-2 structural sensitivity",
    "RONI regime label",
)
DISPOSITIONS: tuple[str, ...] = ("verified", "mismatch", "unresolved")
# Dispositions that record a verification act ("verification is a recorded
# act, not an assumption"), so they need a verifier identity and a UTC time.
_VERIFICATION_OUTCOMES: tuple[str, ...] = ("verified", "mismatch")

_SHA256_HEX = re.compile(r"[0-9a-f]{64}")
# A record ID names its own file, `<record_id>.json`, so it is restricted to a
# single safe path component of at most 255 bytes with the suffix.
_RECORD_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,249}")
_DOI = re.compile(r"10\.[0-9]+(?:\.[0-9]+)*/\S+", re.ASCII)
_UTC_TIMESTAMP = re.compile(
    r"([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2})(?:\.([0-9]{1,6}))?Z"
)


@dataclass(frozen=True)
class AssetRecord:
    """One section 4 record: a request, a delivered asset, or a derived artifact.

    The first sixteen fields are exactly the section 4 table. A request record
    written before submission leaves the asset fields ``None``; a derived
    artifact also names its parent ``record_id`` values, the transform ID that
    produced it, and (when one applies) the ledger version. ``as_of_utc`` holds
    one UTC timestamp or a ``submission/response`` pair of them.
    """

    record_id: str
    h01_role: str
    collection_id: str
    doi: str | None
    request_payload: Mapping[str, object] | None
    payload_sha256: str | None
    as_of_utc: str | None
    vintage_evidence: str | None
    asset_id: str | None
    filename: str | None
    asset_sha256: str | None
    byte_size: int | None
    retention_path: str | None
    verified_by: str | None
    verified_at_utc: str | None
    disposition: str
    derived_from: tuple[str, ...] = ()
    transform_id: str | None = None
    ledger_version: str | None = None


RECORD_FIELDS: tuple[str, ...] = tuple(f.name for f in fields(AssetRecord))


def _plain(value: object, where: str) -> object:
    """Return ``value`` as plain JSON data (dict, list, scalar) or raise."""
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int):
        return int(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"{where}: non-finite number {value!r} is not JSON")
        return float(value)
    if isinstance(value, Mapping):
        plain: dict[str, object] = {}
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{where}: key {key!r} is not a string")
            plain[key] = _plain(item, f"{where}.{key}")
        return plain
    if isinstance(value, (list, tuple)):
        return [_plain(item, f"{where}[{index}]") for index, item in enumerate(value)]
    raise ValueError(f"{where}: {type(value).__name__} is not JSON data")


def canonical_payload(payload: Mapping[str, object]) -> bytes:
    """Return the canonical bytes of a request payload (section 4 `payload_sha256`).

    Sorted keys, compact separators, ASCII escapes (hence valid UTF-8), and no
    non-finite numbers: the same canonical form as ``config.canonical_json``.
    Tuples serialize as JSON arrays; any non-JSON value raises.
    """
    if not isinstance(payload, Mapping):
        raise ValueError(f"payload must be a mapping, not {type(payload).__name__}")
    text = json.dumps(
        _plain(payload, "payload"),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
        allow_nan=False,
    )
    return text.encode("utf-8")


def payload_sha256(payload: Mapping[str, object]) -> str:
    """Return the SHA-256 hex digest of :func:`canonical_payload`."""
    return hashlib.sha256(canonical_payload(payload)).hexdigest()


def sha256_file(path: str | os.PathLike[str], chunk_size: int = 1 << 20) -> tuple[str, int]:
    """Return the streamed SHA-256 hex digest and exact byte size of a file.

    Section 4 `asset_sha256`/`byte_size`: the provider-native bytes are hashed
    unmodified, one chunk at a time, so no asset is held in memory.
    """
    if isinstance(chunk_size, bool) or not isinstance(chunk_size, int) or chunk_size <= 0:
        raise ValueError(f"chunk_size must be a positive integer: {chunk_size!r}")
    file_path = Path(path)
    if not file_path.is_file():
        raise ValueError(f"not a regular file: {file_path}")
    digest = hashlib.sha256()
    size = 0
    with file_path.open("rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
            size += len(chunk)
    return digest.hexdigest(), size


def _check_text(name: str, value: object) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string: {value!r}")


def _check_optional_text(name: str, value: object) -> None:
    if value is not None:
        _check_text(name, value)


def _check_record_id(name: str, value: object) -> None:
    if not isinstance(value, str) or _RECORD_ID.fullmatch(value) is None:
        raise ValueError(
            f"{name} must be 1-250 characters of [A-Za-z0-9._-] starting with a "
            f"letter or digit: {value!r}"
        )


def _check_sha256(name: str, value: object) -> None:
    if not isinstance(value, str) or _SHA256_HEX.fullmatch(value) is None:
        raise ValueError(f"{name} must be 64 lowercase hex digits: {value!r}")


def _parse_utc(name: str, value: object) -> datetime:
    """Parse ``YYYY-MM-DDTHH:MM:SS[.ffffff]Z`` (UTC only) into a naive datetime."""
    match = _UTC_TIMESTAMP.fullmatch(value) if isinstance(value, str) else None
    if match is None:
        raise ValueError(f"{name} must be a UTC timestamp YYYY-MM-DDTHH:MM:SS[.ffffff]Z: {value!r}")
    try:
        moment = datetime.strptime(match.group(1), "%Y-%m-%dT%H:%M:%S")
    except ValueError as exc:
        raise ValueError(f"{name} is not a valid calendar time: {value!r}") from exc
    return moment.replace(microsecond=int((match.group(2) or "").ljust(6, "0")))


def _check_as_of(value: object) -> None:
    """`as_of_utc`: one UTC timestamp, or ``submission/response`` in time order."""
    parts = value.split("/", 1) if isinstance(value, str) else [value]
    moments = [_parse_utc("as_of_utc", part) for part in parts]
    if moments[0] > moments[-1]:
        raise ValueError(f"as_of_utc submission is after the provider response: {value!r}")


def _check_derived(rec: AssetRecord) -> None:
    """Derived artifacts name their parents and a registered transform ID."""
    if not isinstance(rec.derived_from, tuple):
        raise ValueError("derived_from must be a tuple of parent record_id values")
    if not rec.derived_from and rec.transform_id is None and rec.ledger_version is None:
        return
    if not rec.derived_from:
        raise ValueError("a derived record must name its parent record_id values")
    for parent in rec.derived_from:
        _check_record_id("derived_from", parent)
    if len(set(rec.derived_from)) != len(rec.derived_from):
        raise ValueError(f"derived_from repeats a parent: {rec.derived_from!r}")
    if rec.record_id in rec.derived_from:
        raise ValueError(f"record {rec.record_id} names itself as a parent")
    if rec.transform_id not in config.TRANSFORM_IDS:
        raise ValueError(
            f"a derived record must name a registered transform id "
            f"{config.TRANSFORM_IDS}: {rec.transform_id!r}"
        )
    _check_optional_text("ledger_version", rec.ledger_version)


def validate_record(rec: AssetRecord) -> None:
    """Raise ``ValueError`` unless ``rec`` satisfies the section 4 field rules."""
    if not isinstance(rec, AssetRecord):
        raise ValueError(f"not an AssetRecord: {type(rec).__name__}")
    _check_record_id("record_id", rec.record_id)
    if rec.h01_role not in H01_ROLES:
        raise ValueError(f"h01_role must be one of {H01_ROLES}: {rec.h01_role!r}")
    _check_text("collection_id", rec.collection_id)
    if rec.doi is not None and (not isinstance(rec.doi, str) or not _DOI.fullmatch(rec.doi)):
        raise ValueError(f"doi must look like 10.<registrant>/<suffix>: {rec.doi!r}")
    if rec.request_payload is None:
        if rec.payload_sha256 is not None:
            raise ValueError("payload_sha256 is set but there is no request_payload to bind")
    else:
        _check_sha256("payload_sha256", rec.payload_sha256)
        if rec.payload_sha256 != payload_sha256(rec.request_payload):
            raise ValueError("payload_sha256 does not match the canonical request_payload")
    if rec.as_of_utc is not None:
        _check_as_of(rec.as_of_utc)
    _check_optional_text("vintage_evidence", rec.vintage_evidence)
    _check_optional_text("asset_id", rec.asset_id)
    if rec.filename is not None:
        _check_text("filename", rec.filename)
        if "/" in rec.filename or "\x00" in rec.filename or rec.filename in (".", ".."):
            raise ValueError(f"filename must be a provider-native file name: {rec.filename!r}")
    if rec.asset_sha256 is not None:
        _check_sha256("asset_sha256", rec.asset_sha256)
    if rec.byte_size is not None and (
        isinstance(rec.byte_size, bool) or not isinstance(rec.byte_size, int) or rec.byte_size < 0
    ):
        raise ValueError(f"byte_size must be a non-negative integer: {rec.byte_size!r}")
    if rec.retention_path is not None:
        _check_text("retention_path", rec.retention_path)
        if not Path(rec.retention_path).is_absolute():
            raise ValueError(f"retention_path must be absolute: {rec.retention_path!r}")
    _check_optional_text("verified_by", rec.verified_by)
    if rec.verified_at_utc is not None:
        _parse_utc("verified_at_utc", rec.verified_at_utc)
    if rec.disposition not in DISPOSITIONS:
        raise ValueError(f"disposition must be one of {DISPOSITIONS}: {rec.disposition!r}")
    if rec.disposition in _VERIFICATION_OUTCOMES and (
        rec.verified_by is None or rec.verified_at_utc is None
    ):
        raise ValueError(
            f"disposition {rec.disposition!r} records a verification act and needs "
            "verified_by and verified_at_utc"
        )
    _check_derived(rec)


def record_to_dict(rec: AssetRecord) -> dict[str, object]:
    """Return the record as plain JSON data keyed by :data:`RECORD_FIELDS`."""
    data: dict[str, object] = {name: getattr(rec, name) for name in RECORD_FIELDS}
    data["request_payload"] = _plain(rec.request_payload, "request_payload")
    data["derived_from"] = list(rec.derived_from)
    return data


def record_from_dict(data: Mapping[str, object]) -> AssetRecord:
    """Build and validate a record from exactly the :data:`RECORD_FIELDS` keys."""
    if not isinstance(data, Mapping):
        raise ValueError(f"record data must be a mapping, not {type(data).__name__}")
    missing = [name for name in RECORD_FIELDS if name not in data]
    unexpected = sorted(str(key) for key in data if key not in RECORD_FIELDS)
    if missing or unexpected:
        raise ValueError(
            f"record fields differ from the section 4 format: missing {missing}, "
            f"unexpected {unexpected}"
        )
    values: dict[str, Any] = {name: data[name] for name in RECORD_FIELDS}
    if isinstance(values["derived_from"], list):
        values["derived_from"] = tuple(values["derived_from"])
    rec = AssetRecord(**values)
    validate_record(rec)
    return rec


def _record_bytes(rec: AssetRecord) -> bytes:
    return canonical_payload(record_to_dict(rec)) + b"\n"


def assert_outside_repository(
    path: str | os.PathLike[str], repo_root: str | os.PathLike[str]
) -> None:
    """Raise ``ValueError`` if ``path`` is, or lies inside, ``repo_root``.

    Raw assets and records never enter Git (section 4). Both paths are
    resolved (symlinks followed), then every existing ancestor of ``path`` is
    compared with the repository root by file identity, so a case-variant or
    other alias of the root on the same volume is also caught.
    """
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise ValueError(f"repository root is not an existing directory: {root}")
    root_stat = root.stat()
    target = Path(path).resolve()
    for candidate in (target, *target.parents):
        try:
            candidate_stat = candidate.stat()
        except (FileNotFoundError, NotADirectoryError):
            continue
        if os.path.samestat(candidate_stat, root_stat):
            raise ValueError(
                f"{target} is inside the repository {root}; raw assets and records never enter Git"
            )


def write_record(
    rec: AssetRecord, records_dir: str | os.PathLike[str], repo_root: str | os.PathLike[str]
) -> Path:
    """Write ``<record_id>.json`` (canonical JSON + newline) once; return its path.

    Section 4: the record is validated first; the records directory and the
    record's ``retention_path`` must lie outside the repository; the directory
    must already exist (it is the owner-approved location, never created
    here). The record is written to a temporary file and hard-linked into
    place, which is atomic and refuses to overwrite: a record is immutable once
    written. The written file is made read-only.
    """
    validate_record(rec)
    assert_outside_repository(records_dir, repo_root)
    if rec.retention_path is not None:
        assert_outside_repository(rec.retention_path, repo_root)
    directory = Path(records_dir).resolve()
    if not directory.is_dir():
        raise ValueError(f"records directory is not an existing directory: {directory}")
    target = directory / f"{rec.record_id}.json"
    descriptor, temporary = tempfile.mkstemp(dir=directory, prefix=".record-", suffix=".tmp")
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(_record_bytes(rec))
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, 0o400)
        try:
            os.link(temporary, target)
        except FileExistsError as exc:
            raise ValueError(
                f"record {rec.record_id} already exists at {target}; records are "
                "immutable once written"
            ) from exc
    finally:
        os.unlink(temporary)
    return target


def _reject_constant(name: str) -> object:
    raise ValueError(f"non-finite JSON constant {name} in a record")


def read_record(path: str | os.PathLike[str]) -> AssetRecord:
    """Read and validate a written record, requiring its exact canonical bytes.

    The file name must be ``<record_id>.json`` and the bytes must equal what
    :func:`write_record` would write, so an edited record is detected.
    """
    file_path = Path(path)
    data = file_path.read_bytes()
    try:
        parsed = json.loads(data.decode("utf-8"), parse_constant=_reject_constant)
    except ValueError as exc:
        raise ValueError(f"{file_path} is not a JSON record: {exc}") from exc
    if not isinstance(parsed, dict):
        raise ValueError(f"{file_path} does not hold a JSON object")
    rec = record_from_dict(parsed)
    if file_path.name != f"{rec.record_id}.json":
        raise ValueError(f"{file_path} does not hold record {rec.record_id}")
    if data != _record_bytes(rec):
        raise ValueError(f"{file_path} is not in canonical record form")
    return rec


def verify_asset(
    rec: AssetRecord,
    path: str | os.PathLike[str],
    *,
    verified_by: str | None = None,
    verified_at_utc: str | None = None,
) -> AssetRecord:
    """Re-hash ``path`` against ``rec``; return a ``verified`` or ``mismatch`` copy.

    Section 4: the file must carry the recorded provider-native ``filename``
    ("no renaming before hashing") and match ``asset_sha256`` and
    ``byte_size`` exactly; anything else is a ``mismatch``. A record that is
    already a ``mismatch`` is refused, because a mismatch is a stop, never a
    retry-and-overwrite. ``verified_by``/``verified_at_utc`` replace the
    record's values when given; the result must carry both.
    """
    validate_record(rec)
    if rec.disposition == "mismatch":
        raise ValueError(
            f"record {rec.record_id} is a recorded mismatch: a mismatch is a stop, not a retry"
        )
    if rec.filename is None or rec.asset_sha256 is None or rec.byte_size is None:
        raise ValueError(
            f"record {rec.record_id} needs filename, asset_sha256, and byte_size to verify"
        )
    verified = replace(
        rec,
        verified_by=rec.verified_by if verified_by is None else verified_by,
        verified_at_utc=rec.verified_at_utc if verified_at_utc is None else verified_at_utc,
        disposition="verified",
    )
    validate_record(verified)
    digest, size = sha256_file(path)
    if Path(path).name == rec.filename and digest == rec.asset_sha256 and size == rec.byte_size:
        return verified
    return replace(verified, disposition="mismatch")
