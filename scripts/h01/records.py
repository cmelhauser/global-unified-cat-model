"""H01 request, asset, and derived-artifact records (manifest section 4).

Implements the section 4 "Request-payload and checksum recording format": one
immutable JSON record per request, per delivered asset, and per derived
artifact, written to the approved retention location outside Git. The
integrity algorithm is SHA-256 (owner-confirmed 2026-09-15). Nothing here
requests or downloads data: callers hand in payloads and local files (this
module hashes the retained bytes), and every check raises ``ValueError``
rather than repairing.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import stat
import tempfile
from collections.abc import Mapping
from dataclasses import dataclass, fields, replace
from datetime import datetime
from pathlib import Path
from typing import Any

from scripts.h01 import config

# Section 4 lists the first three `h01_role` values verbatim. The RONI source
# has a section 1 terms row (added 2026-10-03 under R2(b), owner-confirmed
# 2026-10-04) but no section 4 role string; this one follows that row's
# heading, "RONI (regime label; ...)".
RONI_ROLE = "RONI regime label"
H01_ROLES: tuple[str, ...] = (
    "OISST context/diagnostic",
    "ERA5 final reference",
    "MERRA-2 structural sensitivity",
    RONI_ROLE,
)
DISPOSITIONS: tuple[str, ...] = ("verified", "mismatch", "unresolved")
# Dispositions that record a verification act ("verification is a recorded
# act, not an assumption"), so they need a verifier identity and a UTC time.
_VERIFICATION_OUTCOMES: tuple[str, ...] = ("verified", "mismatch")
# The values a verification compares; recorded together or not at all.
_ASSET_GROUP: tuple[str, ...] = ("filename", "asset_sha256", "byte_size")

_SHA256_HEX = re.compile(r"[0-9a-f]{64}")
# A record ID names its own file, `<record_id>.json`, so it is restricted to a
# single safe path component of at most 255 bytes with the suffix. Lowercase
# only: the approved volume is case-insensitive, so IDs differing only in case
# would name the same file.
_RECORD_ID = re.compile(r"[a-z0-9][a-z0-9._-]{0,249}")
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
    produced it, and (when one applies) the ledger version. ``as_of_utc`` is
    the ``submission/response`` UTC pair for a delivered provider asset; a
    request-only record may hold the submission time alone.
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


def _plain(value: object, where: str, enclosing: frozenset[int]) -> object:
    """Return ``value`` as plain JSON data (dict, list, scalar) or raise.

    ``enclosing`` holds the ids of the containers being converted, so a
    container that contains itself is refused instead of recursing forever.
    """
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int):
        return int(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"{where}: non-finite number {value!r} is not JSON")
        return float(value)
    if not isinstance(value, (Mapping, list, tuple)):
        raise ValueError(f"{where}: {type(value).__name__} is not JSON data")
    if id(value) in enclosing:
        raise ValueError(f"{where}: a container that contains itself is not JSON data")
    inner = enclosing | {id(value)}
    if isinstance(value, Mapping):
        plain: dict[str, object] = {}
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{where}: key {key!r} is not a string")
            plain[key] = _plain(item, f"{where}.{key}", inner)
        return plain
    return [_plain(item, f"{where}[{index}]", inner) for index, item in enumerate(value)]


def canonical_payload(payload: Mapping[str, object]) -> bytes:
    """Return the canonical bytes of a request payload (section 4 `payload_sha256`).

    Sorted keys, compact separators, ASCII escapes (hence valid UTF-8), and no
    non-finite numbers: the same canonical form as ``config.canonical_json``.
    Tuples serialize as JSON arrays; any non-JSON value raises.
    """
    if not isinstance(payload, Mapping):
        raise ValueError(f"payload must be a mapping, not {type(payload).__name__}")
    try:
        text = json.dumps(
            _plain(payload, "payload", frozenset()),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
            allow_nan=False,
        )
    except RecursionError as exc:
        raise ValueError("payload is nested too deeply to be JSON data") from exc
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
    digest = hashlib.sha256()
    size = 0
    try:
        if not file_path.is_file():
            raise ValueError(f"not a regular file: {file_path}")
        with file_path.open("rb") as handle:
            while chunk := handle.read(chunk_size):
                digest.update(chunk)
                size += len(chunk)
    except OSError as exc:
        raise ValueError(f"cannot read {file_path}: {exc}") from exc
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
            f"{name} must be 1-250 characters of [a-z0-9._-] starting with a "
            f"lowercase letter or digit: {value!r}"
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


def _parse_as_of(value: object) -> list[datetime]:
    """`as_of_utc`: one UTC timestamp, or ``submission/response`` in time order."""
    parts = value.split("/", 1) if isinstance(value, str) else [value]
    moments = [_parse_utc("as_of_utc", part) for part in parts]
    if moments[0] > moments[-1]:
        raise ValueError(f"as_of_utc submission is after the provider response: {value!r}")
    return moments


def _check_asset(rec: AssetRecord) -> bool:
    """Check the asset fields; return whether the record holds a delivered asset.

    `filename`, `asset_sha256`, and `byte_size` are what a verification
    compares, so they are recorded together or not at all; a `retention_path`
    names a retained file, so it needs them too.
    """
    present = [getattr(rec, name) is not None for name in _ASSET_GROUP]
    if any(present) != all(present):
        raise ValueError(
            "filename, asset_sha256, and byte_size are recorded together or not at all: "
            f"{rec.filename!r}, {rec.asset_sha256!r}, {rec.byte_size!r}"
        )
    if not all(present):
        if rec.retention_path is not None:
            raise ValueError(
                "retention_path names a retained file and needs filename, asset_sha256, "
                "and byte_size"
            )
        return False
    _check_text("filename", rec.filename)
    name = str(rec.filename)
    if "/" in name or "\x00" in name or name in (".", ".."):
        raise ValueError(f"filename must be a provider-native file name: {name!r}")
    _check_sha256("asset_sha256", rec.asset_sha256)
    if isinstance(rec.byte_size, bool) or not isinstance(rec.byte_size, int) or rec.byte_size < 0:
        raise ValueError(f"byte_size must be a non-negative integer: {rec.byte_size!r}")
    if rec.retention_path is not None:
        _check_text("retention_path", rec.retention_path)
        if not Path(rec.retention_path).is_absolute():
            raise ValueError(f"retention_path must be absolute: {rec.retention_path!r}")
    return True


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


def _check_verification(rec: AssetRecord, as_of: list[datetime] | None) -> None:
    """`disposition` and `verified_by`/`verified_at_utc`: a recorded act or none.

    ``unresolved`` records no act, so it carries no verifier or time. A
    ``verified`` or ``mismatch`` outcome names both, checks a retained file
    (a ``retention_path``, which :func:`_check_asset` ties to the asset
    fields), and is dated no earlier than the last ``as_of_utc`` time:
    nothing is verified before it is delivered.
    """
    _check_optional_text("verified_by", rec.verified_by)
    verified_at = (
        None if rec.verified_at_utc is None else _parse_utc("verified_at_utc", rec.verified_at_utc)
    )
    if rec.disposition not in DISPOSITIONS:
        raise ValueError(f"disposition must be one of {DISPOSITIONS}: {rec.disposition!r}")
    if rec.disposition not in _VERIFICATION_OUTCOMES:
        if rec.verified_by is not None or verified_at is not None:
            raise ValueError(
                "disposition 'unresolved' records no verification act, so verified_by "
                "and verified_at_utc must be None"
            )
        return
    if rec.verified_by is None or verified_at is None:
        raise ValueError(
            f"disposition {rec.disposition!r} records a verification act and needs "
            "verified_by and verified_at_utc"
        )
    if rec.retention_path is None:
        raise ValueError(
            f"disposition {rec.disposition!r} records a check of a retained file and needs "
            "filename, asset_sha256, byte_size, and retention_path"
        )
    if as_of is not None and verified_at < as_of[-1]:
        raise ValueError(
            f"verified_at_utc {rec.verified_at_utc} is before the last as_of_utc time "
            f"{rec.as_of_utc}"
        )


def validate_record(rec: AssetRecord) -> None:
    """Raise ``ValueError`` unless ``rec`` satisfies the section 4 field rules."""
    if not isinstance(rec, AssetRecord):
        raise ValueError(f"not an AssetRecord: {type(rec).__name__}")
    _check_record_id("record_id", rec.record_id)
    if rec.h01_role not in H01_ROLES:
        raise ValueError(f"h01_role must be one of {H01_ROLES}: {rec.h01_role!r}")
    _check_text("collection_id", rec.collection_id)
    if rec.doi is None:
        if rec.h01_role != RONI_ROLE:
            raise ValueError(
                f"doi is required for h01_role {rec.h01_role!r}: section 1 registers a DOI "
                "for every source except RONI"
            )
    elif not isinstance(rec.doi, str) or not _DOI.fullmatch(rec.doi):
        raise ValueError(f"doi must look like 10.<registrant>/<suffix>: {rec.doi!r}")
    if rec.request_payload is None:
        if rec.payload_sha256 is not None:
            raise ValueError("payload_sha256 is set but there is no request_payload to bind")
    else:
        _check_sha256("payload_sha256", rec.payload_sha256)
        if rec.payload_sha256 != payload_sha256(rec.request_payload):
            raise ValueError("payload_sha256 does not match the canonical request_payload")
    as_of = None if rec.as_of_utc is None else _parse_as_of(rec.as_of_utc)
    _check_optional_text("vintage_evidence", rec.vintage_evidence)
    _check_optional_text("asset_id", rec.asset_id)
    has_asset = _check_asset(rec)
    _check_derived(rec)
    if rec.request_payload is None and not has_asset and not rec.derived_from:
        raise ValueError(
            "a record binds a request payload, a delivered asset (filename, asset_sha256, "
            "byte_size), or a derived artifact; this one binds none"
        )
    if has_asset and not rec.derived_from and (as_of is None or len(as_of) != 2):
        raise ValueError(
            "as_of_utc of a delivered provider asset must be the UTC "
            f"'submission/response' pair: {rec.as_of_utc!r}"
        )
    _check_verification(rec, as_of)


def record_to_dict(rec: AssetRecord) -> dict[str, object]:
    """Return the record as plain JSON data keyed by :data:`RECORD_FIELDS`."""
    data: dict[str, object] = {name: getattr(rec, name) for name in RECORD_FIELDS}
    try:
        data["request_payload"] = _plain(rec.request_payload, "request_payload", frozenset())
    except RecursionError as exc:
        raise ValueError("request_payload is nested too deeply to be JSON data") from exc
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


def _resolve(path: str | os.PathLike[str], what: str) -> Path:
    """Return ``path`` with symlinks resolved, or raise ``ValueError``."""
    try:
        return Path(path).resolve()
    except (OSError, RuntimeError) as exc:  # RuntimeError: a symlink loop (Python < 3.13)
        raise ValueError(f"cannot resolve {what} {os.fspath(path)!r}: {exc}") from exc


def _existing_directory(path: str | os.PathLike[str], what: str) -> tuple[Path, os.stat_result]:
    """Return the resolved path and status of an existing directory, or raise."""
    resolved = _resolve(path, what)
    try:
        status = resolved.stat()
    except OSError as exc:
        raise ValueError(f"{what} is not an existing directory: {resolved}") from exc
    if not stat.S_ISDIR(status.st_mode):
        raise ValueError(f"{what} is not an existing directory: {resolved}")
    return resolved, status


def _lies_within(target: Path, root: os.stat_result, *, include_self: bool) -> bool:
    """Return whether an existing ancestor of ``target`` (or ``target``) is ``root``.

    Ancestors are compared by file identity, so a case-variant or other alias
    of ``root`` on the same volume also counts; missing components are
    skipped, and an ancestor that cannot be examined raises ``ValueError``.
    """
    candidates = (target, *target.parents) if include_self else tuple(target.parents)
    for candidate in candidates:
        try:
            candidate_stat = candidate.stat()
        except (FileNotFoundError, NotADirectoryError):
            continue
        except OSError as exc:
            raise ValueError(f"cannot examine {candidate}: {exc}") from exc
        if os.path.samestat(candidate_stat, root):
            return True
    return False


def is_inside(path: str | os.PathLike[str], directory: str | os.PathLike[str]) -> bool:
    """Return whether ``path`` is, or lies inside, ``directory``, by file identity.

    Both are resolved, then compared as :func:`assert_outside_repository`
    compares them, so a case-variant or other alias of ``directory`` also
    counts. A ``directory`` that does not exist holds nothing, so the answer
    is ``False``; one that cannot be examined raises ``ValueError``.
    """
    root = _resolve(directory, "directory")
    try:
        root_stat = root.stat()
    except (FileNotFoundError, NotADirectoryError):
        return False
    except OSError as exc:
        raise ValueError(f"cannot examine {root}: {exc}") from exc
    return _lies_within(_resolve(path, "path"), root_stat, include_self=True)


def _git_working_tree(target: Path) -> Path | None:
    """Return the nearest existing ancestor of ``target`` (or ``target``) holding ``.git``.

    A Git working tree has a ``.git`` entry at its top: a directory in the
    main working tree, a file in a linked worktree. Missing components are
    skipped; an ancestor that cannot be examined raises ``ValueError``.
    """
    for candidate in (target, *target.parents):
        try:
            os.lstat(candidate / ".git")
        except (FileNotFoundError, NotADirectoryError):
            continue
        except OSError as exc:
            raise ValueError(f"cannot examine {candidate}: {exc}") from exc
        return candidate
    return None


def assert_outside_repository(
    path: str | os.PathLike[str], repo_root: str | os.PathLike[str]
) -> None:
    """Raise ``ValueError`` if ``path`` is, or lies inside, ``repo_root`` or any Git working tree.

    Raw assets and records never enter Git (section 4), and a
    ``retention_path`` is "Never a repository path". Both paths are resolved
    (symlinks followed), then every existing ancestor of ``path`` is compared
    with the repository root by file identity, so a case-variant or other
    alias of the root on the same volume is also caught. ``repo_root`` is the
    checkout that runs the code, which may be a linked worktree (Stage D runs
    the frozen code at its bound revision); so every existing ancestor of
    ``path`` that holds a ``.git`` entry, the top of a Git working tree, is
    refused too. That covers the main working tree of a linked worktree and
    any other repository.
    """
    root, root_stat = _existing_directory(repo_root, "repository root")
    target = _resolve(path, "path")
    if _lies_within(target, root_stat, include_self=True):
        raise ValueError(
            f"{target} is inside the repository {root}; raw assets and records never enter Git"
        )
    tree = _git_working_tree(target)
    if tree is not None:
        raise ValueError(
            f"{target} is inside the Git working tree {tree}; raw assets and records never "
            "enter Git"
        )


def assert_in_retention_location(
    path: str | os.PathLike[str],
    approved_root: str | os.PathLike[str],
    *,
    allow_root: bool = True,
) -> None:
    """Raise ``ValueError`` unless ``path`` lies under the approved retention location.

    Section 4: records are "written to the approved retention location" and a
    ``retention_path`` is a "Path under the approved retention location". The
    location is an owner-recorded operational value that ``config`` does not
    hold, so the caller supplies it and nothing here re-types it. Paths are
    resolved and compared by file identity, as in
    :func:`assert_outside_repository`; ``allow_root=False`` also refuses the
    location itself, for a path that must name something inside it.
    """
    root, root_stat = _existing_directory(approved_root, "approved retention location")
    target = _resolve(path, "path")
    if not _lies_within(target, root_stat, include_self=allow_root):
        raise ValueError(f"{target} is not under the approved retention location {root}")


def write_record(
    rec: AssetRecord,
    records_dir: str | os.PathLike[str],
    repo_root: str | os.PathLike[str],
    *,
    approved_root: str | os.PathLike[str],
) -> Path:
    """Write ``<record_id>.json`` (canonical JSON + newline) once; return its path.

    Section 4: the record is validated first; the records directory and the
    record's ``retention_path`` must lie outside the repository and under the
    caller-supplied approved retention location (``retention_path`` strictly
    below it); the directory must already exist (it is the owner-approved
    location, never created here). The record is written to a temporary file
    and hard-linked into place, which is atomic and refuses to overwrite: a
    record is immutable once written, so a later status is a new record. The
    written file is made read-only.
    """
    validate_record(rec)
    assert_outside_repository(records_dir, repo_root)
    assert_in_retention_location(records_dir, approved_root)
    if rec.retention_path is not None:
        assert_outside_repository(rec.retention_path, repo_root)
        assert_in_retention_location(rec.retention_path, approved_root, allow_root=False)
    directory, _ = _existing_directory(records_dir, "records directory")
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
    try:
        data = file_path.read_bytes()
    except OSError as exc:
        raise ValueError(f"cannot read record {file_path}: {exc}") from exc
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
    verified_by: str,
    verified_at_utc: str,
) -> AssetRecord:
    """Re-hash the retained file; return a ``verified`` or ``mismatch`` copy.

    Section 4: verification is a recorded act, so the result always carries
    this act's ``verified_by`` and ``verified_at_utc``, never earlier values.
    ``path`` must be the record's ``retention_path`` itself, not a symlink and
    not another copy. The file must carry the recorded provider-native
    ``filename`` ("no renaming before hashing") and match ``asset_sha256`` and
    ``byte_size`` exactly; anything else is a ``mismatch``. A record that is
    already a ``mismatch`` is refused, because a mismatch is a stop, never a
    retry-and-overwrite.
    """
    validate_record(rec)
    if rec.disposition == "mismatch":
        raise ValueError(
            f"record {rec.record_id} is a recorded mismatch: a mismatch is a stop, not a retry"
        )
    if rec.retention_path is None:
        raise ValueError(
            f"record {rec.record_id} has no retained asset to verify: it needs filename, "
            "asset_sha256, byte_size, and retention_path"
        )
    verified = replace(
        rec, verified_by=verified_by, verified_at_utc=verified_at_utc, disposition="verified"
    )
    validate_record(verified)
    if os.path.islink(path) or os.path.islink(rec.retention_path):
        raise ValueError(
            f"refusing to verify through a symbolic link: {os.fspath(path)!r} "
            f"(retention_path {rec.retention_path!r})"
        )
    target = _resolve(path, "asset path")
    if target != _resolve(rec.retention_path, "retention_path"):
        raise ValueError(f"{target} is not the recorded retention_path {rec.retention_path}")
    digest, size = sha256_file(target)
    if target.name == rec.filename and digest == rec.asset_sha256 and size == rec.byte_size:
        return verified
    return replace(verified, disposition="mismatch")
