"""H01 Stage C preparation: request records and owner-run fetch lists.

Stage C (R5) is the owner's retrieval of the OISST daily files, the ERA5 wind
file, and the MERRA-2 monthly granules into the approved retention location.
This module is what an AI prepares *before* the owner runs anything:

* a section 4 request record for every request, written before submission
  (:func:`request_records`, :func:`write_requests`);
* a plain list of ``URL DESTINATION`` pairs for the owner's fetch script
  (:func:`fetch_list`), so the owner reviews exactly which files are asked for.

It makes no network request and reads no credential. The MERRA-2 request
records name the owner's Earthdata bearer token without recording it, as the
Stage B records did. The module is not part of the bound H01 source set
(:data:`scripts.h01.runner.SOURCE_GLOBS`): it prepares records and lists, and
runs none of the analysis.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from datetime import date, timedelta
from pathlib import Path

from scripts._logging import get_logger
from scripts.h01 import config, pipeline, records, runner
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
ERA5_ASSET_ID = "era5-winds-v1"
KINDS = ("oisst", "merra2")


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


def fetch_list(kind: str, assets_root: Path) -> list[str]:
    """``URL DESTINATION`` lines for the owner's fetch script, one file per line.

    Destinations lie under ``assets_root`` (the approved location's
    ``assets/stage-c`` directory) in a folder per month (OISST) or year
    (MERRA-2).
    """
    if kind == "oisst":
        return [
            f"{oisst_url(day)} {assets_root / 'oisst' / f'{day:%Y%m}' / oisst_filename(day)}"
            for day in oisst_days()
        ]
    if kind == "merra2":
        return [
            f"{merra2_url(m)} {assets_root / 'merra2' / f'{m[0]:04d}' / merra2_filename(m)}"
            for m in pipeline.STUDY_MONTHS
        ]
    raise ValueError(f"kind must be one of {KINDS}: {kind!r}")


def main(argv: Sequence[str] | None = None) -> int:
    """Command line: ``requests`` writes the request records; ``list KIND`` prints a fetch list."""
    parser = argparse.ArgumentParser(
        description="H01 Stage C preparation (no network, no credential)"
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("requests", help="write every request record, once, to the records directory")
    listing = sub.add_parser("list", help="print URL DESTINATION lines for the fetch script")
    listing.add_argument("kind", choices=KINDS)
    args = parser.parse_args(argv)
    if args.command == "requests":
        written, existing = write_requests(
            APPROVED_ROOT / "records", runner.REPO_ROOT, approved_root=APPROVED_ROOT
        )
        logger.info(
            "H01 Stage C request records: %d written, %d already present", written, existing
        )
        return 0
    for line in fetch_list(args.kind, APPROVED_ROOT / ASSETS):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
