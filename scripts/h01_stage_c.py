"""H01 Stage C preparation and verification: request records, fetch lists, checks.

Stage C (R5) is the owner's retrieval of the OISST daily files, the ERA5 wind
file, and the MERRA-2 monthly granules into the approved retention location.
This module is what an AI prepares *before* the owner runs anything:

* a section 4 request record for every request, written before submission
  (:func:`request_records`, :func:`write_requests`);
* a plain list of ``URL DESTINATION`` pairs for the owner's fetch script
  (:func:`fetch_list`), so the owner reviews exactly which files are asked for.

After the owner's downloads it also verifies what was retained: it hashes every
file, checks it with the bound readers, and writes the section 4 asset records
(:func:`verify_kind`, :func:`verify_era5`). It also compares the Stage C ledger
1.1.0 with ledger 1.0.0 (``compare-ledgers``) and writes the Stage C ledger plan
(``plan``). It makes no network request and reads
no credential. The MERRA-2 request
records name the owner's Earthdata bearer token without recording it, as the
Stage B records did. The module is not part of the bound H01 source set
(:data:`scripts.h01.runner.SOURCE_GLOBS`): it prepares records and lists, and
runs none of the analysis.
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import numpy as np

from scripts._logging import get_logger
from scripts.h01 import config, ledger, pipeline, readers, records, runner
from scripts.h01.records import AssetRecord
from scripts.h01.temporal import Month

logger = get_logger("h01.stage_c")

APPROVED_ROOT = Path("/Volumes/WD/gucm-h01")
ASSETS = Path("assets") / "stage-c"

OISST_ROLE, ERA5_ROLE, MERRA2_ROLE, _RONI_ROLE = records.H01_ROLES
OISST_COLLECTION = "NOAA 0.25-degree Daily OISST, Version 2.1"
OISST_BASE = (
    "https://www.ncei.noaa.gov/data/sea-surface-temperature-optimum-interpolation/v2.1/access/avhrr"
)
ERA5_COLLECTION = "reanalysis-era5-pressure-levels-monthly-means"
MERRA2_COLLECTION = "M2IMNPASM 5.12.4"
MERRA2_BASE = "https://data.gesdisc.earthdata.nasa.gov/data/MERRA2_MONTHLY/M2IMNPASM.5.12.4"
MERRA2_AUTH = "Earthdata Login bearer token (owner's; never recorded)"

ERA5_REQUEST_ID = "era5-winds-request-v1"
ERA5_RECORD_ID = "era5-winds-v1"
KINDS = ("oisst", "merra2")
VERIFIER = "theonlymuffinbot"
OISST_SHAPE = (720, 1440)
MERRA2_SHAPE = (361, 576)


def oisst_days() -> tuple[date, ...]:
    """Every UTC day of the study period: one final OISST file each."""
    first, last = pipeline.study_days()
    return tuple(first + timedelta(days=k) for k in range((last - first).days + 1))


def oisst_filename(day: date) -> str:
    """The final-file name of section 1: ``oisst-avhrr-v02r01.YYYYMMDD.nc``."""
    return f"oisst-avhrr-v02r01.{day:%Y%m%d}.nc"


def oisst_url(day: date) -> str:
    """The NCEI HTTPS address of a day's file (the directory is the day's month)."""
    return f"{OISST_BASE}/{day:%Y%m}/{oisst_filename(day)}"


def merra2_filename(month: Month) -> str:
    """The granule name of section 1, with the production stream of its month."""
    return f"MERRA2_{runner.merra2_stream(month)}.instM_3d_asm_Np.{month[0]:04d}{month[1]:02d}.nc4"


def merra2_url(month: Month) -> str:
    """The GES DISC HTTPS address of a month's granule (the directory is its year)."""
    return f"{MERRA2_BASE}/{month[0]:04d}/{merra2_filename(month)}"


def era5_request() -> dict[str, object]:
    """Request payload 1 of section 1: monthly winds at 200/850 hPa for the study period."""
    years = range(config.STUDY_START[0], config.STUDY_END[0] + 1)
    return {
        "dataset": ERA5_COLLECTION,
        "request": {
            "product_type": ["monthly_averaged_reanalysis"],
            "variable": ["u_component_of_wind", "v_component_of_wind"],
            "pressure_level": ["200", "850"],
            "year": [f"{year:04d}" for year in years],
            "month": [f"{month:02d}" for month in range(1, 13)],
            "time": ["00:00"],
            "data_format": "grib",
            "download_format": "unarchived",
        },
    }


def _request(
    record_id: str, role: str, collection: str, doi: str, payload: dict[str, object]
) -> AssetRecord:
    """An unresolved request record: the payload and its hash, with no file yet."""
    return AssetRecord(
        record_id=record_id,
        h01_role=role,
        collection_id=collection,
        doi=doi,
        request_payload=payload,
        payload_sha256=records.payload_sha256(payload),
        as_of_utc=None,
        vintage_evidence=None,
        asset_id=None,
        filename=None,
        asset_sha256=None,
        byte_size=None,
        retention_path=None,
        verified_by=None,
        verified_at_utc=None,
        disposition="unresolved",
    )


def oisst_record_id(day: date) -> str:
    """The asset record ID of a day's file; its request record adds ``-request-v1``."""
    return f"oisst-{day:%Y%m%d}"


def merra2_record_id(month: Month) -> str:
    """The asset record ID of a month's granule; its request record adds ``-request-v1``."""
    return f"merra2-{month[0]:04d}{month[1]:02d}"


def request_records() -> dict[str, AssetRecord]:
    """Every Stage C request record by ID: 15 706 OISST days, 516 MERRA-2 months, one ERA5.

    The ERA5 request is the owner's single CDS request; if the CDS refuses it
    as too large, a split is a new payload and so new records written first.
    """
    out: dict[str, AssetRecord] = {}
    for day in oisst_days():
        rid = f"{oisst_record_id(day)}-request-v1"
        payload: dict[str, object] = {"method": "GET", "url": oisst_url(day)}
        out[rid] = _request(rid, OISST_ROLE, OISST_COLLECTION, config.DOI_OISST, payload)
    out[ERA5_REQUEST_ID] = _request(
        ERA5_REQUEST_ID,
        ERA5_ROLE,
        ERA5_COLLECTION,
        config.DOI_ERA5_PRESSURE_LEVELS_MONTHLY,
        era5_request(),
    )
    for month in pipeline.STUDY_MONTHS:
        rid = f"{merra2_record_id(month)}-request-v1"
        payload = {"auth": MERRA2_AUTH, "method": "GET", "url": merra2_url(month)}
        out[rid] = _request(
            rid, MERRA2_ROLE, MERRA2_COLLECTION, config.DOI_MERRA2_M2IMNPASM, payload
        )
    return out


def write_requests(
    records_dir: Path, repo_root: Path, *, approved_root: Path = APPROVED_ROOT
) -> tuple[int, int]:
    """Write every request record once; return ``(written, already_there)``.

    A record that exists must equal the one prepared here, so a rerun after an
    interruption is safe and a changed payload is a stop (a changed payload is a
    new ``record_id``, never an overwrite).
    """
    written = existing = 0
    for rid, rec in request_records().items():
        target = records_dir / f"{rid}.json"
        if target.exists():
            if records.read_record(target) != rec:
                raise ValueError(f"{target} exists and differs from the prepared request")
            existing += 1
            continue
        records.write_record(rec, records_dir, repo_root, approved_root=approved_root)
        written += 1
    return written, existing


def fetch_destination(kind: str, assets_root: Path, name: str) -> Path:
    """Where the fetch list puts a file: a folder per month (OISST) or year (MERRA-2)."""
    stamp = name.split(".")[-2]
    return assets_root / kind / (stamp[:6] if kind == "oisst" else stamp[:4]) / name


def fetch_list(kind: str, assets_root: Path) -> list[str]:
    """``URL DESTINATION`` lines for the owner's fetch script, one file per line.

    Destinations lie under ``assets_root`` (the approved location's
    ``assets/stage-c`` directory) in a folder per month (OISST) or year
    (MERRA-2).
    """
    if kind == "oisst":
        return [
            f"{oisst_url(day)} {fetch_destination(kind, assets_root, oisst_filename(day))}"
            for day in oisst_days()
        ]
    if kind == "merra2":
        return [
            f"{merra2_url(m)} {fetch_destination(kind, assets_root, merra2_filename(m))}"
            for m in pipeline.STUDY_MONTHS
        ]
    raise ValueError(f"kind must be one of {KINDS}: {kind!r}")


# --- After the owner's downloads: verify and record ----------------------------------------


def read_log(path: Path) -> dict[str, tuple[str, str]]:
    """The fetch script's log: destination to the ``(start, end)`` UTC times of its download.

    A file fetched again (after a bad one was deleted) has several lines; the last one is
    the download of the file that is retained.
    """
    times: dict[str, tuple[str, str]] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        fields = line.split(" ")
        if len(fields) != 3:
            raise ValueError(f"{path.name} line {number} is not 'DESTINATION START END'")
        times[fields[0]] = (fields[1], fields[2])
    return times


MTIME_NOTE = (
    "; as_of_utc is the retained file's modification time (when its download finished), "
    "used as both times, because its fetch-log line was lost"
)


def file_time(path: Path) -> str:
    """A file's modification time in UTC (``Z``): when the fetch script finished writing it.

    The fetch script makes each file read-only before renaming it, so nothing writes to
    a retained file after its download; this is the fallback for a file whose fetch-log
    line is lost.
    """
    moment = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def _now() -> str:
    """The current UTC time as an ISO 8601 string with a ``Z`` suffix."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def inspect_oisst(path: Path, day: date) -> str:
    """Read a retained OISST file with the bound reader; return the vintage evidence."""
    data = readers.read_oisst_day(path)
    if data.day != day:
        raise ValueError(f"{path.name} holds {data.day}, not {day}")
    if data.sst.shape != OISST_SHAPE:
        raise ValueError(f"{path.name} is on a {data.sst.shape} grid, not {OISST_SHAPE}")
    return (
        f"final file {path.name} (not a preliminary file); the bound reader read sst, err, and "
        f"ice for {day} on the {OISST_SHAPE[0]} x {OISST_SHAPE[1]} grid, "
        f"{int(np.isfinite(data.sst).sum())} finite sst cells"
    )


def inspect_merra2(path: Path, month: Month) -> str:
    """Read a retained MERRA-2 granule with the bound reader; return the vintage evidence."""
    data = readers.read_merra2_month(path)
    if data.month != month:
        raise ValueError(f"{path.name} holds {data.month}, not {month}")
    if data.u200.shape != MERRA2_SHAPE:
        raise ValueError(f"{path.name} is on a {data.u200.shape} grid, not {MERRA2_SHAPE}")
    stream = runner.merra2_stream(month)
    return (
        f"M2IMNPASM 5.12.4 granule of production stream {stream} for {month[0]:04d}-"
        f"{month[1]:02d} (the stream the section 1 asset rule gives that month); the bound reader "
        f"read U and V at 200 and 850 hPa on the {MERRA2_SHAPE[0]} x {MERRA2_SHAPE[1]} grid"
    )


def asset_record(
    request: AssetRecord, record_id: str, retained: Path, evidence: str, as_of: str
) -> AssetRecord:
    """The section 4 asset record of one retained file, from its request record and its hash.

    The file's SHA-256 and size are those of the provider-native bytes, as retained
    (nothing here writes to the file; the readers only read it). The record is ``unresolved`` here; the
    verification act (:func:`records.verify_asset`) makes it ``verified``.
    """
    digest, size = records.sha256_file(retained)
    return replace(
        request,
        record_id=record_id,
        as_of_utc=as_of,
        vintage_evidence=evidence,
        asset_id=f"{request.collection_id}:{retained.name}",
        filename=retained.name,
        asset_sha256=digest,
        byte_size=size,
        retention_path=str(retained),
    )


@dataclass(frozen=True)
class Verified:
    """The result of :func:`verify_kind`: records written, records already there, files missing."""

    written: int
    existing: int
    missing: tuple[str, ...]


def _check_existing(target: Path, retained: Path, expected: AssetRecord | None = None) -> None:
    """A record that exists must describe the retained file as it is now (and ``expected``)."""
    held = records.read_record(target)
    digest, _ = records.sha256_file(retained)
    same = (held.disposition, held.retention_path, held.asset_sha256) == (
        "verified",
        str(retained),
        digest,
    )
    if expected is not None:
        same = same and (held.as_of_utc, held.vintage_evidence) == (
            expected.as_of_utc,
            expected.vintage_evidence,
        )
    if not same:
        raise ValueError(f"{target} exists and describes another file or other times")


def _write_verified(
    rec: AssetRecord, retained: Path, records_dir: Path, repo_root: Path, approved_root: Path
) -> bool:
    """Verify ``rec`` against its retained file and write it once; ``False`` if it was there."""
    target = records_dir / f"{rec.record_id}.json"
    if target.exists():
        _check_existing(target, retained, rec)
        return False
    verified = records.verify_asset(rec, retained, verified_by=VERIFIER, verified_at_utc=_now())
    if verified.disposition != "verified":
        raise ValueError(f"{rec.record_id}: {retained} does not match its own hash")
    records.write_record(verified, records_dir, repo_root, approved_root=approved_root)
    return True


def _items(kind: str) -> list[tuple[str, str, Callable[[Path], str]]]:
    """``(record ID, file name, inspector)`` of every expected file of a kind, in study order."""
    if kind == "oisst":
        return [
            (oisst_record_id(d), oisst_filename(d), lambda p, d=d: inspect_oisst(p, d))  # type: ignore[misc]
            for d in oisst_days()
        ]
    if kind == "merra2":
        return [
            (merra2_record_id(m), merra2_filename(m), lambda p, m=m: inspect_merra2(p, m))  # type: ignore[misc]
            for m in pipeline.STUDY_MONTHS
        ]
    raise ValueError(f"kind must be one of {KINDS}: {kind!r}")


def verify_kind(
    kind: str,
    assets_root: Path,
    records_dir: Path,
    log: Path | None,
    repo_root: Path,
    *,
    approved_root: Path = APPROVED_ROOT,
    mtime_if_unlogged: bool = False,
) -> Verified:
    """Hash, check, and record every retained file of a kind; list the files still missing.

    Each file needs a line in the fetch script's log (its download times), a
    request record, and a readable, correctly named, correctly dated body
    (:func:`inspect_oisst`, :func:`inspect_merra2`). With ``mtime_if_unlogged``
    a file with no log line (or no log at all) takes its modification time
    instead (:func:`file_time`), and its vintage evidence says so. Any failure
    raises: a mismatch is a stop, and no record of a file is written until it
    passes.
    """
    requests = request_records()
    times = read_log(log) if log is not None else {}
    written = existing = 0
    missing: list[str] = []
    for record_id, name, inspect in _items(kind):
        retained = fetch_destination(kind, assets_root, name)
        if not retained.exists():
            missing.append(name)
            continue
        target = records_dir / f"{record_id}.json"
        if target.exists():
            # Recorded already: only confirm the file is still the recorded one.
            _check_existing(target, retained)
            existing += 1
            continue
        request = requests[f"{record_id}-request-v1"]
        evidence = inspect(retained)
        if str(retained) in times:
            as_of = "/".join(times[str(retained)])
        elif mtime_if_unlogged:
            as_of = f"{file_time(retained)}/{file_time(retained)}"
            evidence += MTIME_NOTE
        else:
            raise ValueError(f"the fetch log has no line for {retained}")
        rec = asset_record(request, record_id, retained, evidence, as_of)
        written += int(_write_verified(rec, retained, records_dir, repo_root, approved_root))
    return Verified(written, existing, tuple(missing))


def verify_era5(
    retained: Path,
    submitted: str,
    completed: str,
    request_id: str,
    records_dir: Path,
    repo_root: Path,
    *,
    approved_root: Path = APPROVED_ROOT,
) -> bool:
    """Record the owner's ERA5 wind file; return whether the record was newly written.

    ``submitted`` and ``completed`` are the CDS job times in UTC and
    ``request_id`` the CDS request ID, read from the owner's "Your requests"
    page. The bound reader streams the whole file (every message must be
    ``expver`` 0001) and it must hold exactly the study months, in order.
    """
    months = [wind.month for wind in readers.iter_era5_winds(retained)]
    if months != list(pipeline.STUDY_MONTHS):
        raise ValueError(
            f"{retained.name} holds {len(months)} months, {months[:1]} .. {months[-1:]}; "
            f"the study period is {len(pipeline.STUDY_MONTHS)} months"
        )
    evidence = (
        f"expver 0001 (final ERA5) on every message (the bound reader refuses any other), class "
        f"ea, stream moda; u and v at 200 and 850 hPa for exactly the {len(months)} months "
        f"{months[0][0]}-{months[0][1]:02d} .. {months[-1][0]}-{months[-1][1]:02d}; CDS request "
        f"ID {request_id}"
    )
    request = request_records()[ERA5_REQUEST_ID]
    rec = asset_record(request, ERA5_RECORD_ID, retained, evidence, f"{submitted}/{completed}")
    return _write_verified(rec, retained, records_dir, repo_root, approved_root)


def write_plan(path: Path) -> None:
    """Write the Stage C ledger plan (JSON) for ledger 1.1.0 once, from the OISST records."""
    ledger_dir = APPROVED_ROOT / "ledger"
    plan = {
        "approved_root": str(APPROVED_ROOT),
        "records_dir": str(APPROVED_ROOT / "records"),
        "ledger_path": str(ledger_dir / "h01-basin-mask-ledger-1.1.0.json"),
        "ledger_version": "1.1.0",
        "ledger_date": _now()[:10],
        "era5_invariants": "era5-invariants-v1",
        "merra2_constants": "merra2-constants-v1",
        "oisst": [oisst_record_id(day) for day in oisst_days()],
    }
    with path.open("x", encoding="utf-8") as handle:  # written once: an existing plan is a stop
        handle.write(json.dumps(plan, indent=1) + "\n")


def compare_ledgers(old: Path, new: Path) -> list[str]:
    """What differs between the Stage B ledger and the Stage C ledger, apart from what must.

    The new ledger adds the OISST path and carries its own version and date; everything
    else, the configuration digest, the vertex table, and the ERA5 and MERRA-2 entries,
    must be equal by value. An empty list means the Stage C freeze changed nothing the
    Stage B gate recorded.
    """
    before = json.loads(old.read_text(encoding="utf-8"))
    after = json.loads(new.read_text(encoding="utf-8"))
    differences = [
        f"{key} differs"
        for key in sorted(set(before) | set(after))
        if key not in ("paths", "ledger_version", "ledger_date")
        and before.get(key) != after.get(key)
    ]
    for path in ledger.FROZEN_PATHS:
        if before["paths"].get(path) != after["paths"].get(path):
            differences.append(f"the {path} entry differs")
    if sorted(after["paths"]) != sorted(ledger.ALL_PATHS):
        differences.append("the new ledger does not freeze all three paths")
    return differences


def main(argv: Sequence[str] | None = None) -> int:
    """Command line: prepare records and fetch lists, verify what was fetched, compare ledgers, plan."""
    parser = argparse.ArgumentParser(description="H01 Stage C preparation and verification")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("requests", help="write every request record, once, to the records directory")
    listing = sub.add_parser("list", help="print URL DESTINATION lines for the fetch script")
    listing.add_argument("kind", choices=KINDS)
    check = sub.add_parser("verify", help="hash, check, and record every retained file of a kind")
    check.add_argument("kind", choices=KINDS)
    check.add_argument("log", type=Path, nargs="?", help="the fetch script's log of download times")
    check.add_argument(
        "--mtime-if-unlogged",
        action="store_true",
        help="give a file with no log line its modification time, and say so in its record",
    )
    era5 = sub.add_parser("verify-era5", help="record the owner's ERA5 wind file")
    era5.add_argument("file", type=Path)
    era5.add_argument("--submitted", required=True, help="CDS job submission, UTC")
    era5.add_argument("--completed", required=True, help="CDS job completion, UTC")
    era5.add_argument("--request-id", required=True, help="the CDS request ID")
    compare = sub.add_parser("compare-ledgers", help="check ledger 1.1.0 against ledger 1.0.0")
    compare.add_argument("old", type=Path)
    compare.add_argument("new", type=Path)
    plan = sub.add_parser("plan", help="write the Stage C ledger plan JSON")
    plan.add_argument("out", type=Path)
    args = parser.parse_args(argv)
    records_dir = APPROVED_ROOT / "records"
    if args.command == "requests":
        written, existing = write_requests(
            records_dir, runner.REPO_ROOT, approved_root=APPROVED_ROOT
        )
        logger.info(
            "H01 Stage C request records: %d written, %d already present", written, existing
        )
    elif args.command == "list":
        for line in fetch_list(args.kind, APPROVED_ROOT / ASSETS):
            print(line)
    elif args.command == "verify":
        result = verify_kind(
            args.kind,
            APPROVED_ROOT / ASSETS,
            records_dir,
            args.log,
            runner.REPO_ROOT,
            approved_root=APPROVED_ROOT,
            mtime_if_unlogged=args.mtime_if_unlogged,
        )
        logger.info(
            "H01 Stage C %s: %d records written, %d already present, %d files missing",
            args.kind,
            result.written,
            result.existing,
            len(result.missing),
        )
        return 0 if not result.missing else 1
    elif args.command == "verify-era5":
        new = verify_era5(
            args.file,
            args.submitted,
            args.completed,
            args.request_id,
            records_dir,
            runner.REPO_ROOT,
            approved_root=APPROVED_ROOT,
        )
        logger.info(
            "H01 Stage C ERA5 record %s: %s", ERA5_RECORD_ID, "written" if new else "present"
        )
    elif args.command == "compare-ledgers":
        differences = compare_ledgers(args.old, args.new)
        for line in differences:
            logger.error("H01 ledgers differ: %s", line)
        logger.info("H01 ledgers compared: %d differences", len(differences))
        return 1 if differences else 0
    else:
        write_plan(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
