"""H01 ledger freezes (Stages B and C) and the Stage D runner on verified, retained assets (R5).

Under the accepted R5 staged plan only Stage A writes code. Stage B hashes the
two reanalysis static-field assets, then must "compute and freeze the static
water sets, components, weights, and vertex table; assign the ledger version
and digest"; Stage D runs "the frozen code at the bound revision and
configuration digest" and produces "results, plus output hashes"
(docs/GF4_DP_01_EXECUTION_MANIFEST.md, review round 1). This module holds the
entry points: the Stage B ledger freeze, the Stage C ledger freeze (added with
revision A.3), and the Stage D run, written and tested in Stage A on synthetic
fixtures only. It requests and downloads nothing and never uses a credential: it reads only
files the owner retained under the approved location, each named by a
section 4 record.

Stage B (:func:`freeze_ledger`) verifies the two static-field records as
operator step 1 does, computes each reanalysis path's static support, and
writes the ledger file (:mod:`scripts.h01.ledger`) once; its SHA-256 is the
ledger digest the Stage B gate records. The Stage C gate (:func:`freeze_stage_c_ledger`,
owner decision O1) verifies every OISST day as well, computes the OISST static
support from all of them, and writes a new ledger version that freezes all three
paths; Stage D runs under that one.

A Stage D run (:func:`run_stage_d`) follows the design-lock operator order
(steps 1--7, adopted unchanged under `E`; the four parts of a run are numbered
below) and the section 4 resource bounds:

1. Operator step 1 (:func:`verify_inputs`). The frozen ledger file matches the
   digest bound with its version, freezes all three paths, and names that
   version, the current configuration digest and vertex table, the plan's two
   static-field records, and its OISST files ("verify ... the ledger's
   source-support and geometry versions").
   Every input is a section 4 asset record of the role and collection (DOI)
   its input needs, with disposition ``verified`` and recorded vintage
   evidence, and its retained file still has the recorded name, size, and
   SHA-256 ("a mismatch is a stop"; "an unresolved vintage blocks
   execution"). OISST files carry the final name
   ``oisst-avhrr-v02r01.YYYYMMDD.nc``, one per study day; MERRA-2 granules
   carry ``MERRA2_<SVv>.instM_3d_asm_Np.YYYYMM.nc4`` with their month's
   production stream, one per study month (section 1 asset rules).
2. Static support. Each reanalysis path's is recomputed and must equal the
   ledger's frozen water set, components, and weights (rule 7), before OISST
   pass 1 reads a day; the OISST water set, which needs every study day, is
   then computed and must equal the ledger's too.
3. Basin-month records, one study month at a time
   (:func:`~scripts.h01.pipeline.month_support`). Each month is written to
   ``work/`` as a temporary file, renamed atomically, then given its SHA-256;
   a run resumes at the first month without a verified record. The records of
   each path are written as outputs and hashed in section 4 derived records,
   and ``work/`` is then deleted.
4. The analysis (:func:`~scripts.h01.pipeline.analyze`), its results file, and
   a run record with the SHA-256 and size of every output, written once.

Every directory lies outside the repository, and outside any Git working tree
(the code may run from a linked worktree), and under the approved retention
location, and nothing is overwritten that a record describes.

A run's identity (:func:`run_identity`) names its outputs, heads every
``work/`` and output file, and is the body of its run record. It binds the
code (the SHA-256 of every source file the run executes), the environment (the
SHA-256 of the repository's environment lock and the versions of the
libraries the run calls), the configuration digest, the ledger, the input
records and the SHA-256 of their files, and the replicate counts. A run
interrupted under one code or environment therefore never resumes under
another: its ``work/`` months belong to another run, which is a stop.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import itertools
import json
import math
import os
import platform
import re
import tempfile
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, fields, replace
from datetime import date, timedelta
from importlib import metadata
from pathlib import Path
from typing import Any, TypeVar, cast

import eccodes
import netCDF4
import shapely

from scripts._logging import get_logger
from scripts.h01 import config, ledger, pipeline, records
from scripts.h01.ledger import FrozenLedger
from scripts.h01.readers import (
    OisstDay,
    WindMonth,
    iter_era5_winds,
    read_era5_invariants,
    read_merra2_constants,
    read_merra2_month,
    read_oisst_day,
    read_roni,
)
from scripts.h01.records import AssetRecord
from scripts.h01.temporal import Month

REPO_ROOT = Path(__file__).resolve().parents[2]
RUN_FORMAT = "H01-STAGE-D-RUN-v1"
# The code a run executes, as globs under the repository holding this file: every
# module of this package and the shared modules it imports.
SOURCE_GLOBS = (
    "scripts/__init__.py",
    "scripts/_config.py",
    "scripts/_logging.py",
    "scripts/h01/*.py",
)
ENVIRONMENT_LOCK = Path("environment/osx-arm64-explicit.lock")  # the R5 Stage A lock

# Section 1 asset rules. A file without exactly the final OISST name is
# rejected, and so is a MERRA-2 granule outside its month's production stream:
# 100 (1982--1991), 200 (1992--2000), 300 (2001--2010), 400 (2011--2024), or
# 401 for the reprocessed months, accepted as the current record.
OISST_FINAL_NAME = re.compile(config.OISST_FINAL_FILENAME_PATTERN)
MERRA2_GRANULE_NAME = re.compile(config.MERRA2_GRANULE_FILENAME_PATTERN)
MERRA2_STREAMS: tuple[tuple[int, str], ...] = config.MERRA2_STREAMS
MERRA2_REPROCESSED_STREAM = config.MERRA2_REPROCESSED_STREAM
MERRA2_REPROCESSED_MONTHS: frozenset[Month] = frozenset(config.MERRA2_REPROCESSED_MONTHS)

OISST_ROLE, ERA5_ROLE, MERRA2_ROLE, RONI_ROLE = records.H01_ROLES


@dataclass(frozen=True)
class InputKind:
    """One kind of Stage D input: its section 4 role and section 1 collection DOI."""

    label: str
    role: str
    doi: str | None


OISST_DAY = InputKind("OISST daily file", OISST_ROLE, config.DOI_OISST)
ERA5_WINDS = InputKind(
    "ERA5 monthly-mean winds file", ERA5_ROLE, config.DOI_ERA5_PRESSURE_LEVELS_MONTHLY
)
ERA5_INVARIANTS = InputKind(
    "ERA5 invariant-field file", ERA5_ROLE, config.DOI_ERA5_SINGLE_LEVELS_MONTHLY
)
MERRA2_GRANULE = InputKind("MERRA-2 monthly granule", MERRA2_ROLE, config.DOI_MERRA2_M2IMNPASM)
MERRA2_CONSTANTS = InputKind("MERRA-2 constants file", MERRA2_ROLE, config.DOI_MERRA2_M2C0NXASM)
RONI_TABLE = InputKind("CPC RONI table", RONI_ROLE, None)

_WORK_NAME = re.compile(r"[0-9]{4}-[0-9]{2}\.json|\.h01-.*\.tmp")
_PATH_FIELDS = ("approved_root", "records_dir", "work_dir", "output_dir", "ledger_path")
_LIST_FIELDS = ("oisst", "era5_winds", "merra2_winds")

logger = get_logger("h01.runner")


@dataclass(frozen=True)
class StageDPlan:
    """What one Stage D run reads and writes.

    ``approved_root`` is the owner-approved retention location; every other
    path lies under it and outside the repository. ``ledger_version`` and
    ``ledger_sha256`` are the values bound at the Stage C gate for the frozen
    ledger file ``ledger_path`` (a ledger of all three paths). ``source_sha256`` is the digest of the H01
    sources (:func:`source_digest`) that the owner copies from the Stage A
    gate record into the plan: a run whose sources, on disk, differ from it
    does not start. The input fields name section 4 record IDs in
    ``records_dir``: every OISST day, the ERA5 wind files in month order, every
    MERRA-2 month, and one file each of the static fields and the RONI table.
    ``work_dir`` is deleted at the end of a run, so it holds nothing else.
    """

    approved_root: Path
    records_dir: Path
    work_dir: Path
    output_dir: Path
    ledger_path: Path
    ledger_version: str
    ledger_sha256: str
    source_sha256: str
    oisst: tuple[str, ...]
    era5_winds: tuple[str, ...]
    era5_invariants: str
    merra2_winds: tuple[str, ...]
    merra2_constants: str
    roni: str


@dataclass(frozen=True)
class StageBPlan:
    """What the Stage B ledger freeze reads and writes (R5 Stage B).

    ``approved_root`` is the owner-approved retention location; the records
    directory and the ledger file lie under it and outside the repository.
    ``era5_invariants`` and ``merra2_constants`` name the section 4 records
    of the two static-field assets in ``records_dir``. ``ledger_version`` and
    ``ledger_date`` (``YYYY-MM-DD``) are the ledger identity the owner assigns;
    ``ledger_path`` is written once.
    """

    approved_root: Path
    records_dir: Path
    ledger_path: Path
    ledger_version: str
    ledger_date: str
    era5_invariants: str
    merra2_constants: str


@dataclass(frozen=True)
class StageCPlan(StageBPlan):
    """What the Stage C ledger freeze reads and writes (R5 Stage C gate, owner decision O1).

    The :class:`StageBPlan` fields, and ``oisst``: the record IDs of every
    final OISST daily file, one per study day. ``ledger_version`` is a new
    version, since the Stage B ledger froze the two reanalysis paths only.
    """

    oisst: tuple[str, ...]


_PlanT = TypeVar("_PlanT", StageBPlan, StageCPlan, StageDPlan)


def _plan_from_json(text: str, kind: type[_PlanT]) -> _PlanT:
    data = json.loads(text)
    names = [f.name for f in fields(kind)]
    if not isinstance(data, dict) or sorted(data) != sorted(names):
        raise ValueError(f"a {kind.__name__} is a JSON object with exactly the fields {names}")
    values: dict[str, Any] = {}
    for name in names:
        value = data[name]
        items = value if name in _LIST_FIELDS else [value]
        if not isinstance(items, list) or not all(isinstance(i, str) and i for i in items):
            what = "a list of non-empty strings" if name in _LIST_FIELDS else "a non-empty string"
            raise ValueError(f"plan field {name!r} must be {what}")
        if name in _LIST_FIELDS:
            values[name] = tuple(value)
        elif name in _PATH_FIELDS:
            values[name] = Path(value)
        else:
            values[name] = value
    return kind(**values)


def plan_from_json(text: str) -> StageDPlan:
    """Parse a JSON object with exactly the :class:`StageDPlan` fields.

    Paths and IDs are non-empty strings; ``oisst``, ``era5_winds``, and
    ``merra2_winds`` are lists of them.
    """
    return _plan_from_json(text, StageDPlan)


def stage_b_plan_from_json(text: str) -> StageBPlan:
    """Parse a JSON object with exactly the :class:`StageBPlan` fields, all non-empty strings."""
    return _plan_from_json(text, StageBPlan)


def stage_c_plan_from_json(text: str) -> StageCPlan:
    """Parse a JSON object with exactly the :class:`StageCPlan` fields.

    The Stage B fields are non-empty strings, and ``oisst`` is a list of them.
    """
    return _plan_from_json(text, StageCPlan)


@dataclass(frozen=True)
class Readers:
    """The provider readers a run streams. Stage D uses the defaults, the bound readers."""

    oisst_day: Callable[[Path], OisstDay] = read_oisst_day
    era5_winds: Callable[[Path], Iterable[WindMonth]] = iter_era5_winds
    era5_invariants: Callable[[Path], pipeline.StaticFields] = read_era5_invariants
    merra2_month: Callable[[Path], WindMonth] = read_merra2_month
    merra2_constants: Callable[[Path], pipeline.StaticFields] = read_merra2_constants
    roni_table: Callable[[str], Mapping[tuple[int, str], float]] = read_roni


DEFAULT_READERS = Readers()


@dataclass(frozen=True)
class VerifiedInputs:
    """The input records that passed operator step 1, in stream order, and the ledger's freeze."""

    roni: AssetRecord
    era5_invariants: AssetRecord
    merra2_constants: AssetRecord
    era5_winds: tuple[AssetRecord, ...]
    merra2_winds: tuple[tuple[Month, AssetRecord], ...]
    oisst: tuple[tuple[date, AssetRecord], ...]
    ledger: FrozenLedger

    def record_ids(self) -> dict[str, list[str]]:
        """The input record IDs by plan field, as the run identity records them."""
        return {
            "oisst": [rec.record_id for _, rec in self.oisst],
            "era5_winds": [rec.record_id for rec in self.era5_winds],
            "era5_invariants": [self.era5_invariants.record_id],
            "merra2_winds": [rec.record_id for _, rec in self.merra2_winds],
            "merra2_constants": [self.merra2_constants.record_id],
            "roni": [self.roni.record_id],
        }

    def asset_sha256(self) -> str:
        """SHA-256 of the inputs' recorded file SHA-256s, by plan field in stream order."""
        return records.payload_sha256(
            {
                "oisst": [rec.asset_sha256 for _, rec in self.oisst],
                "era5_winds": [rec.asset_sha256 for rec in self.era5_winds],
                "era5_invariants": [self.era5_invariants.asset_sha256],
                "merra2_winds": [rec.asset_sha256 for _, rec in self.merra2_winds],
                "merra2_constants": [self.merra2_constants.asset_sha256],
                "roni": [self.roni.asset_sha256],
            }
        )

    def sources(self, path: str) -> tuple[AssetRecord, ...]:
        """The input records a path's basin-month records derive from."""
        return {
            config.PATH_OISST: tuple(rec for _, rec in self.oisst),
            config.PATH_ERA5: (*self.era5_winds, self.era5_invariants),
            config.PATH_MERRA2: (*(rec for _, rec in self.merra2_winds), self.merra2_constants),
        }[path]


@dataclass(frozen=True)
class StageDOutcome:
    """A completed run: its results, its run record, and every output file."""

    result: pipeline.PipelineResult
    run_record: Path
    outputs: tuple[Path, ...]


# --- Operator step 1 -------------------------------------------------------------------


def _retained(rec: AssetRecord) -> Path:
    return Path(str(rec.retention_path))


def _check_directory(name: str, directory: Path, approved_root: Path, repo_root: Path) -> None:
    """An existing directory outside the repository and under the approved location."""
    if not directory.is_dir():
        raise ValueError(f"{name} must be an existing directory: {directory}")
    records.assert_outside_repository(directory, repo_root)
    records.assert_in_retention_location(directory, approved_root)


def _check_below(path: Path, approved_root: Path, repo_root: Path) -> None:
    """A path outside the repository and strictly below the approved location."""
    records.assert_outside_repository(path, repo_root)
    records.assert_in_retention_location(path, approved_root, allow_root=False)


def _check_not_in_work(work_dir: Path, path: Path, what: str) -> None:
    """``work_dir`` is deleted at the end of a run, so it must not hold ``path``.

    ``path`` is compared with ``work_dir`` by name and, when ``work_dir``
    exists, by file identity (:func:`~scripts.h01.records.is_inside`), so a
    case-variant or other alias of a directory that holds ``path`` is refused
    too: the approved volume is case-insensitive.
    """
    if work_dir == path or work_dir in path.parents or records.is_inside(path, work_dir):
        raise ValueError(f"work_dir {work_dir} must not hold {what} {path}: it is deleted")


def _foreign_work(entries: Iterable[Path]) -> list[str]:
    """The names among ``entries`` that are not files the runner writes in ``work/``."""
    return sorted(entry.name for entry in entries if not _WORK_NAME.fullmatch(entry.name))


def _check_work_dir(work: Path) -> None:
    """A ``work_dir`` that already exists holds only files the runner writes there.

    It is deleted at the end of a run, and its cleanup refuses anything else
    (:func:`_remove_work`); so anything else stops the run before any field is
    read or any month is written into it.
    """
    if not work.exists():
        return
    if not work.is_dir():
        raise ValueError(f"work_dir {work} exists and is not a directory")
    foreign = _foreign_work(work.iterdir())
    if foreign:
        raise ValueError(
            f"work_dir {work} holds {foreign}, which the runner does not write; "
            "it is deleted at the end of a run, so it must hold nothing else"
        )


def _resolved(plan: StageDPlan, repo_root: Path) -> StageDPlan:
    """The plan with absolute paths, after checking every location (section 4).

    The approved location lies outside the repository. The records, output,
    and work directories and the ledger file lie outside the repository and
    under the approved location; the work directory lies strictly below it
    and holds no records, outputs, or ledger, since it is deleted. The records
    and output directories differ, since an output and its derived record
    share a file name.
    """
    plan = replace(
        plan,
        approved_root=Path(plan.approved_root).resolve(),
        records_dir=Path(plan.records_dir).resolve(),
        work_dir=Path(plan.work_dir).resolve(),
        output_dir=Path(plan.output_dir).resolve(),
        ledger_path=Path(plan.ledger_path).resolve(),
    )
    records.assert_outside_repository(plan.approved_root, repo_root)
    for name in ("records_dir", "output_dir"):
        _check_directory(name, getattr(plan, name), plan.approved_root, repo_root)
    if os.path.samefile(plan.records_dir, plan.output_dir):
        raise ValueError(
            f"records_dir and output_dir are both {plan.output_dir}: an output and its "
            "derived record share a file name, so they need separate directories"
        )
    for path in (plan.work_dir, plan.ledger_path):
        _check_below(path, plan.approved_root, repo_root)
    for what, other in (
        ("records_dir", plan.records_dir),
        ("output_dir", plan.output_dir),
        ("the ledger", plan.ledger_path),
    ):
        _check_not_in_work(plan.work_dir, other, what)
    return plan


def _check_ledger(plan: StageDPlan) -> FrozenLedger:
    """Operator step 1: the frozen ledger file, its bound digest, and its versions.

    The file must have the digest bound with its version, name that version,
    and be a ledger of the current configuration digest and vertex table that
    freezes all three paths (:func:`~scripts.h01.ledger.parse_ledger`).
    """
    data = plan.ledger_path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != plan.ledger_sha256:
        raise ValueError(
            f"ledger {plan.ledger_version!r}: {plan.ledger_path.name} has SHA-256 {digest}, "
            f"not the bound {plan.ledger_sha256}"
        )
    frozen = ledger.parse_ledger(data)
    if frozen.ledger_version != plan.ledger_version:
        raise ValueError(
            f"{plan.ledger_path.name} is ledger {frozen.ledger_version!r}, "
            f"not the bound {plan.ledger_version!r}"
        )
    frozen.require_all_paths()
    return frozen


def _verified_asset(
    records_dir: Path, approved_root: Path, repo_root: Path, record_id: str, kind: InputKind
) -> AssetRecord:
    """Read one input record and re-check its retained file (operator step 1)."""
    rec = records.read_record(records_dir / f"{record_id}.json")
    where = f"input record {record_id!r}"
    if rec.record_id != record_id:
        raise ValueError(f"{where} holds record {rec.record_id!r}")
    if (rec.h01_role, (rec.doi or "").casefold()) != (kind.role, (kind.doi or "").casefold()):
        raise ValueError(
            f"{where} is not a {kind.label}: role {rec.h01_role!r} and DOI {rec.doi!r}, "
            f"not {kind.role!r} and {kind.doi!r}"
        )
    if rec.derived_from:
        raise ValueError(f"{where} is a derived artifact, not a provider asset")
    if rec.disposition != "verified":
        raise ValueError(
            f"{where} has disposition {rec.disposition!r}: only a verified asset enters H01 "
            "(a mismatch is a stop, and an unverified asset blocks execution)"
        )
    if rec.vintage_evidence is None:
        raise ValueError(
            f"{where} records no vintage evidence: an unresolved vintage blocks execution"
        )
    retained = _retained(rec)
    _check_below(retained, approved_root, repo_root)
    checked = records.verify_asset(
        rec,
        retained,
        verified_by=str(rec.verified_by),
        verified_at_utc=str(rec.verified_at_utc),
    )
    if checked.disposition != "verified":
        raise ValueError(
            f"{where}: {retained} no longer has its recorded name, size, and SHA-256; "
            "a mismatch is a stop"
        )
    return rec


def _oisst_inputs(recs: Iterable[AssetRecord]) -> tuple[tuple[date, AssetRecord], ...]:
    """Section 1 OISST asset rule: one final file per study day, nothing else."""
    dated: dict[date, AssetRecord] = {}
    for rec in recs:
        name = str(rec.filename)
        match = OISST_FINAL_NAME.fullmatch(name)
        if match is None:
            raise ValueError(
                f"OISST file {name!r} is not a final file oisst-avhrr-v02r01.YYYYMMDD.nc; "
                "a file without exactly that name is rejected"
            )
        stamp = match.group(1)
        try:
            day = date(int(stamp[:4]), int(stamp[4:6]), int(stamp[6:]))
        except ValueError as exc:
            raise ValueError(f"OISST file {name!r} names no calendar day") from exc
        if dated.setdefault(day, rec) is not rec:
            raise ValueError(f"OISST {day} has more than one input file")
    first, last = pipeline.study_days()
    days = [first + timedelta(days=k) for k in range((last - first).days + 1)]
    if sorted(dated) != days:
        raise ValueError(
            f"OISST files cover {len(dated)} days; every day {first} -- {last} needs one"
        )
    return tuple((day, dated[day]) for day in days)


def merra2_stream(month: Month) -> str:
    """The production stream ``SVv`` the section 1 asset rule gives a study month."""
    if month in MERRA2_REPROCESSED_MONTHS:
        return MERRA2_REPROCESSED_STREAM
    return next(stream for last_year, stream in MERRA2_STREAMS if month[0] <= last_year)


def _merra2_inputs(recs: Iterable[AssetRecord]) -> tuple[tuple[Month, AssetRecord], ...]:
    """Section 1 MERRA-2 asset rule: one granule of the right stream per study month."""
    by_month: dict[Month, AssetRecord] = {}
    study = set(pipeline.STUDY_MONTHS)
    for rec in recs:
        name = str(rec.filename)
        match = MERRA2_GRANULE_NAME.fullmatch(name)
        if match is None:
            raise ValueError(
                f"MERRA-2 file {name!r} is not a granule MERRA2_<SVv>.instM_3d_asm_Np.YYYYMM.nc4"
            )
        month = (int(match.group(2)), int(match.group(3)))
        stream = merra2_stream(month) if month in study else "none (not a study month)"
        if match.group(1) != stream:
            raise ValueError(f"MERRA-2 file {name!r}: the stream of {month} is {stream}")
        if by_month.setdefault(month, rec) is not rec:
            raise ValueError(f"MERRA-2 {month} has more than one input granule")
    if sorted(by_month) != list(pipeline.STUDY_MONTHS):
        raise ValueError(
            f"MERRA-2 granules cover {len(by_month)} months; every study month needs one"
        )
    return tuple((month, by_month[month]) for month in pipeline.STUDY_MONTHS)


def verify_inputs(plan: StageDPlan, repo_root: Path = REPO_ROOT) -> VerifiedInputs:
    """Operator step 1: the ledger and every input asset, before any field is read.

    Checks every location, the frozen ledger (digest, version, all three
    paths frozen, configuration digest, and vertex table), each input record
    (role, collection DOI, disposition, vintage evidence, and its retained
    file, which must lie outside ``work_dir``), that the static-field records
    and the OISST files are the ones the ledger froze, the OISST and MERRA-2
    name rules, that each input is a
    distinct record of a distinct file, and that an existing ``work_dir``
    holds only files the runner writes there. Any failure raises
    ``ValueError``: nothing is skipped.
    """
    plan = _resolved(plan, repo_root)
    frozen = _check_ledger(plan)
    if not plan.era5_winds:
        raise ValueError("the plan names no ERA5 wind file")
    named = [
        plan.roni,
        plan.era5_invariants,
        plan.merra2_constants,
        *plan.era5_winds,
        *plan.merra2_winds,
        *plan.oisst,
    ]
    if len(set(named)) != len(named):
        raise ValueError("the plan names an input record more than once")
    files: set[str] = set()

    def load(record_id: str, kind: InputKind) -> AssetRecord:
        rec = _verified_asset(plan.records_dir, plan.approved_root, repo_root, record_id, kind)
        _check_not_in_work(plan.work_dir, _retained(rec).resolve(), f"input {record_id!r}")
        if str(rec.retention_path) in files:
            raise ValueError(f"input record {record_id!r} names a file another input names")
        files.add(str(rec.retention_path))
        return rec

    roni = load(plan.roni, RONI_TABLE)
    statics = {
        config.PATH_ERA5: load(plan.era5_invariants, ERA5_INVARIANTS),
        config.PATH_MERRA2: load(plan.merra2_constants, MERRA2_CONSTANTS),
    }
    frozen.check_sources(statics)
    inputs = VerifiedInputs(
        roni=roni,
        era5_invariants=statics[config.PATH_ERA5],
        merra2_constants=statics[config.PATH_MERRA2],
        era5_winds=tuple(load(record_id, ERA5_WINDS) for record_id in plan.era5_winds),
        merra2_winds=_merra2_inputs(load(rid, MERRA2_GRANULE) for rid in plan.merra2_winds),
        oisst=_oisst_inputs(load(record_id, OISST_DAY) for record_id in plan.oisst),
        ledger=frozen,
    )
    frozen.check_oisst_source(inputs.oisst)
    _check_work_dir(plan.work_dir)
    return inputs


# --- Files: atomic writes and the run's own outputs ---------------------------------------


def _canonical(data: object) -> bytes:
    """Sorted-key compact JSON with a final newline; undefined numbers are refused."""
    text = json.dumps(
        data, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False
    )
    return text.encode("ascii") + b"\n"


def _temporary(target: Path, data: bytes) -> str:
    """Write ``data`` to a read-only temporary file beside ``target``; return its path."""
    descriptor, temporary = tempfile.mkstemp(dir=target.parent, prefix=".h01-", suffix=".tmp")
    with os.fdopen(descriptor, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(temporary, 0o400)
    return temporary


def replace_atomically(target: Path, data: bytes) -> None:
    """Write ``data`` to a temporary file, then rename it onto ``target`` (section 4)."""
    temporary = _temporary(target, data)
    try:
        os.replace(temporary, target)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(temporary)


def write_once(target: Path, data: bytes) -> None:
    """Write ``data`` to ``target`` atomically, refusing to replace an existing file."""
    temporary = _temporary(target, data)
    try:
        os.link(temporary, target)
    except FileExistsError as exc:
        raise ValueError(f"{target} already exists and is written once") from exc
    finally:
        os.unlink(temporary)


def _number(value: Any) -> float:
    return math.nan if value is None else float(value)


def support_month_from_record(row: Mapping[str, Any]) -> pipeline.SupportMonth:
    """Rebuild a basin-month record from :func:`~scripts.h01.pipeline.plain_record`."""
    year, number = row["month"]
    return pipeline.SupportMonth(
        path=row["path"],
        basin_id=row["basin_id"],
        crosswalk_variant=row["crosswalk_variant"],
        area_model=row["area_model"],
        month=(int(year), int(number)),
        coverage=_number(row["coverage"]),
        supported=bool(row["supported"]),
        water_area_m2=_number(row["water_area_m2"]),
        n_static_cells=int(row["n_static_cells"]),
        valid_area_m2=_number(row["valid_area_m2"]),
        n_valid_cells=int(row["n_valid_cells"]),
        excluded=tuple(
            pipeline.ExcludedSupport(e["reason"], _number(e["area_m2"]), int(e["n_cells"]))
            for e in row["excluded"]
        ),
        means=tuple((name, _number(value)) for name, value in row["means"]),
        diagnostics=tuple((name, _number(value)) for name, value in row["diagnostics"]),
    )


@dataclass(frozen=True)
class _Run:
    """One run: its plan, readers, verified inputs, replicate counts, and identity."""

    plan: StageDPlan
    repo_root: Path
    readers: Readers
    inputs: VerifiedInputs
    bootstrap_replicates: int
    permutation_replicates: int
    identity: Mapping[str, object]
    identity_sha256: str

    def name(self, what: str) -> str:
        return f"h01-{self.identity_sha256[:16]}-{what}"

    def output(self, what: str) -> Path:
        return self.plan.output_dir / f"{self.name(what)}.json"


def _months_name(path: str) -> str:
    return f"basin-months-{path.replace('/', '-')}"


def _oisst_day(readers: Readers, day: date, path: Path) -> OisstDay:
    record = readers.oisst_day(path)
    if record.day != day:
        raise ValueError(f"OISST file {path.name} holds {record.day}, not the day it is named for")
    return record


# --- Basin-month records: work/, resume, and the hashed outputs ----------------------------


def _work_path(work: Path, month: Month) -> Path:
    return work / f"{month[0]:04d}-{month[1]:02d}.json"


def _work_month(
    work: Path, month: Month, header: Mapping[str, object]
) -> list[pipeline.SupportMonth] | None:
    """A month's verified work record, or ``None`` when it has none (section 4 resume).

    A work record is one file, renamed into place whole: its canonical JSON
    line, then the SHA-256 of that line. It is verified when the digest
    matches; a mismatch, or a record of another run or month, is a stop.
    """
    path = _work_path(work, month)
    if not path.exists():
        return None
    data, _, digest = path.read_bytes().rstrip(b"\n").rpartition(b"\n")
    if hashlib.sha256(data + b"\n").hexdigest().encode("ascii") != digest:
        raise ValueError(f"work/{path.name} does not match its SHA-256; a mismatch is a stop")
    parsed = json.loads(data)
    if (parsed["header"], parsed["month"]) != (header, list(month)):
        raise ValueError(f"work/{path.name} belongs to another run or month; clear work/ first")
    return [support_month_from_record(row) for row in parsed["rows"]]


def _write_work_month(
    work: Path, month: Month, header: Mapping[str, object], rows: Sequence[pipeline.SupportMonth]
) -> None:
    rows_data = [pipeline.plain_record(row) for row in rows]
    data = _canonical({"header": header, "month": list(month), "rows": rows_data})
    digest = hashlib.sha256(data).hexdigest().encode("ascii")
    replace_atomically(_work_path(work, month), data + digest + b"\n")


def _months_from_work(
    run: _Run, static: pipeline.StaticSupport, header: Mapping[str, object]
) -> list[pipeline.SupportMonth]:
    """Every study month's records: verified ones from ``work/``, then the rest computed.

    The run resumes at the first month without a verified record; a later
    month with any work file is a stop.
    """
    work = run.plan.work_dir
    work.mkdir(mode=0o700, exist_ok=True)
    rows: list[pipeline.SupportMonth] = []
    resume = len(pipeline.STUDY_MONTHS)
    for index, month in enumerate(pipeline.STUDY_MONTHS):
        done = _work_month(work, month, header)
        if done is None:
            resume = index
            break
        rows += done
    later = [
        _work_path(work, m).name
        for m in pipeline.STUDY_MONTHS[resume + 1 :]
        if _work_path(work, m).exists()
    ]
    if later:
        raise ValueError(f"work/ holds {later} after the first month without a verified record")
    pending = pipeline.STUDY_MONTHS[resume:]
    if pending:
        oisst = {
            month: list(days)
            for month, days in itertools.groupby(
                run.inputs.oisst, key=lambda item: (item[0].year, item[0].month)
            )
        }
        merra2 = dict(run.inputs.merra2_winds)
        era5 = itertools.chain.from_iterable(
            run.readers.era5_winds(_retained(rec)) for rec in run.inputs.era5_winds
        )
        for month, era5_month in pipeline.wind_months(config.PATH_ERA5, era5):
            if month < pending[0]:
                continue
            days = (_oisst_day(run.readers, day, _retained(rec)) for day, rec in oisst[month])
            merra2_month = run.readers.merra2_month(_retained(merra2[month]))
            month_rows = pipeline.month_support(static, month, days, era5_month, merra2_month)
            _write_work_month(work, month, header, month_rows)
            rows += month_rows
    return rows


def _remove_work(work: Path) -> None:
    """Delete ``work/`` once the basin-month records are hashed (section 4 cleanup).

    Only files the runner writes are deleted; any other file is a stop.
    """
    if not work.exists():
        return
    entries = sorted(work.iterdir())
    foreign = _foreign_work(entries)
    if foreign:
        raise ValueError(f"work/ holds {foreign}, which the runner did not write; nothing deleted")
    for entry in entries:
        entry.unlink()
    work.rmdir()


def _recorded_bytes(target: Path, rec: AssetRecord) -> bytes:
    """The bytes of an output, which must match its section 4 record."""
    data = target.read_bytes()
    if (hashlib.sha256(data).hexdigest(), len(data)) != (rec.asset_sha256, rec.byte_size):
        raise ValueError(
            f"{target.name} does not match record {rec.record_id}; a mismatch is a stop"
        )
    return data


def _months_record(run: _Run, path: str, target: Path, data: bytes) -> AssetRecord:
    """The section 4 derived record of one path's basin-month records.

    It names its input records, its transform, and the ledger version. The
    hash is recorded unverified: verifying it is a recorded act of the review
    of outputs.
    """
    parents = run.inputs.sources(path)
    return AssetRecord(
        record_id=run.name(_months_name(path)),
        h01_role=parents[0].h01_role,
        collection_id=parents[0].collection_id,
        doi=parents[0].doi,
        request_payload=None,
        payload_sha256=None,
        as_of_utc=None,
        vintage_evidence=None,
        asset_id=None,
        filename=target.name,
        asset_sha256=hashlib.sha256(data).hexdigest(),
        byte_size=len(data),
        retention_path=str(target),
        verified_by=None,
        verified_at_utc=None,
        disposition="unresolved",
        derived_from=tuple(rec.record_id for rec in parents),
        transform_id=(
            pipeline.OISST_TRANSFORM_ID
            if path == config.PATH_OISST
            else pipeline.SHEAR_TRANSFORM_ID
        ),
        ledger_version=run.plan.ledger_version,
    )


def _basin_months(
    run: _Run, static: pipeline.StaticSupport, support_sha256: Mapping[str, str]
) -> list[pipeline.SupportMonth]:
    """Step 3: every basin-month record, hashed as an output of its path; then clean up.

    When all three paths are already recorded, their outputs are read back
    instead. Otherwise the months come from ``work/`` and computation, and an
    output already recorded must be identical to the recomputed one.
    """
    header = {"identity_sha256": run.identity_sha256, "static_support_sha256": dict(support_sha256)}
    record_files = {
        path: run.plan.records_dir / f"{run.name(_months_name(path))}.json"
        for path in pipeline.PATHS
    }
    rows: list[pipeline.SupportMonth] = []
    if all(file.exists() for file in record_files.values()):
        for path in pipeline.PATHS:
            target = run.output(_months_name(path))
            data = _recorded_bytes(target, records.read_record(record_files[path]))
            parsed = json.loads(data)
            if (parsed["header"], parsed["path"]) != (header, path):
                raise ValueError(f"{target.name} belongs to another static support or path")
            rows += [support_month_from_record(row) for row in parsed["support_months"]]
    else:
        rows = _months_from_work(run, static, header)
        for path in pipeline.PATHS:
            target = run.output(_months_name(path))
            own = [pipeline.plain_record(row) for row in rows if row.path == path]
            data = _canonical({"header": header, "path": path, "support_months": own})
            if record_files[path].exists():
                if _recorded_bytes(target, records.read_record(record_files[path])) != data:
                    raise ValueError(f"{target.name} is recorded with other basin-month records")
                continue
            replace_atomically(target, data)
            records.write_record(
                _months_record(run, path, target, data),
                run.plan.records_dir,
                run.repo_root,
                approved_root=run.plan.approved_root,
            )
    _remove_work(run.plan.work_dir)
    return rows


# --- The run ---------------------------------------------------------------------------------


def source_sha256(root: Path = REPO_ROOT) -> dict[str, str]:
    """SHA-256 of every source file a run executes (:data:`SOURCE_GLOBS`), by relative path.

    Stage D runs "the frozen code at the bound revision" (R5); this is that
    code as it runs, which the review of outputs can compare file by file with
    the bound revision.
    """
    files = sorted({path for pattern in SOURCE_GLOBS for path in root.glob(pattern)})
    if not files:
        raise ValueError(f"no H01 source file under {root}")
    return {path.relative_to(root).as_posix(): records.sha256_file(path)[0] for path in files}


def source_digest() -> str:
    """SHA-256 of the :func:`source_sha256` map: the code digest the Stage A gate binds."""
    return records.payload_sha256(source_sha256())


def _check_source_digest(bound: str, running: str | None = None) -> None:
    """Stop unless the sources about to run are the ones the Stage A gate bound (O6).

    ``running`` is the digest of the sources as hashed by the caller, by default
    :func:`source_digest` now. The hash covers the files on disk when it is taken.
    """
    running = source_digest() if running is None else running
    if running != bound:
        raise ValueError(
            f"the running H01 sources have SHA-256 {running}, not the {bound} bound at the gate"
        )


def environment_versions() -> dict[str, str]:
    """The versions of the interpreter and of every library a run calls.

    Python packages report their installed distribution version
    (``importlib.metadata``): a module's ``__version__`` attribute can differ
    from it, as ``eccodes`` does when its bindings run over a system ecCodes
    library. Native libraries report their own runtime versions.
    """
    return {
        "python": platform.python_version(),
        "numpy": metadata.version("numpy"),
        "scipy": metadata.version("scipy"),
        "shapely": metadata.version("shapely"),
        "geos": shapely.geos_version_string,
        "netCDF4": metadata.version("netCDF4"),
        "libnetcdf": netCDF4.__netcdf4libversion__,
        "hdf5": netCDF4.__hdf5libversion__,
        "eccodes-python": metadata.version("eccodes"),
        "eccodes": eccodes.codes_get_api_version(),
    }


def run_identity(
    ledger_version: str,
    ledger_sha256: str,
    inputs: VerifiedInputs,
    bootstrap_replicates: int,
    permutation_replicates: int,
) -> dict[str, object]:
    """Everything that fixes a run's outputs; its SHA-256 names them.

    The code and environment (:func:`source_sha256`, the SHA-256 of the
    environment lock, :func:`environment_versions`), the configuration digest,
    the ledger version and digest, the input record IDs and the SHA-256 of
    their files, and the replicate counts.
    """
    return {
        "format": RUN_FORMAT,
        "source_sha256": source_sha256(),
        "environment_lock_sha256": records.sha256_file(REPO_ROOT / ENVIRONMENT_LOCK)[0],
        "environment": environment_versions(),
        "config_version": config.CONFIG_VERSION,
        "configuration_digest": config.configuration_digest(),
        "ledger_version": ledger_version,
        "ledger_sha256": ledger_sha256,
        "inputs": inputs.record_ids(),
        "input_sha256": inputs.asset_sha256(),
        "bootstrap_replicates": bootstrap_replicates,
        "permutation_replicates": permutation_replicates,
    }


def _identify(
    plan: StageDPlan,
    repo_root: Path,
    readers: Readers,
    inputs: VerifiedInputs,
    bootstrap_replicates: int,
    permutation_replicates: int,
) -> tuple[_Run, Mapping[tuple[int, str], float]]:
    """The RONI table, the pre-flight checks, and the run identity of verified inputs.

    The identity (:func:`run_identity`) is everything that fixes a run's
    outputs, the code and environment included. Its SHA-256 names the run's
    outputs and records and heads every ``work/`` month, so a resume under
    other code, another environment, or other input files is a stop.
    """
    roni = readers.roni_table(_retained(inputs.roni).read_bytes().decode("utf-8"))
    pipeline.preflight(plan.ledger_version, roni, bootstrap_replicates, permutation_replicates)
    identity = run_identity(
        plan.ledger_version,
        plan.ledger_sha256,
        inputs,
        bootstrap_replicates,
        permutation_replicates,
    )
    # The sources are hashed again here, after the long input verification: the
    # recorded identity must describe the code that passed the start-time check.
    identified = cast(Mapping[str, object], identity["source_sha256"])
    _check_source_digest(plan.source_sha256, records.payload_sha256(identified))
    run = _Run(
        plan,
        repo_root,
        readers,
        inputs,
        bootstrap_replicates,
        permutation_replicates,
        identity,
        records.payload_sha256(identity),
    )
    return run, roni


def _reanalysis_static(
    readers: Readers, era5_invariants: AssetRecord, merra2_constants: AssetRecord
) -> dict[str, pipeline.PathStatic]:
    """The static support of both reanalysis paths, from their static-field files."""
    return {
        config.PATH_ERA5: pipeline.reanalysis_static(
            config.PATH_ERA5, readers.era5_invariants(_retained(era5_invariants))
        ),
        config.PATH_MERRA2: pipeline.reanalysis_static(
            config.PATH_MERRA2, readers.merra2_constants(_retained(merra2_constants))
        ),
    }


def _static(run: _Run) -> pipeline.StaticSupport:
    """Step 2: the static support, the frozen paths checked before OISST pass 1.

    Each reanalysis path's water set, components, and weights must equal the
    ledger's (rule 7); a difference stops the run before any OISST day is read.
    OISST pass 1 then reads every verified day for its water set, which must
    equal the ledger's as well.
    """
    readers, inputs = run.readers, run.inputs
    parts = _reanalysis_static(readers, inputs.era5_invariants, inputs.merra2_constants)
    inputs.ledger.check_support(parts)
    oisst = pipeline.oisst_static(
        lambda: (_oisst_day(readers, day, _retained(rec)) for day, rec in inputs.oisst)
    )
    inputs.ledger.check_support({config.PATH_OISST: oisst})
    parts[config.PATH_OISST] = oisst
    return pipeline.StaticSupport.from_paths(parts)


# --- Stages B and C: the ledger freeze -----------------------------------------------------------------


def freeze_ledger(
    plan: StageBPlan, *, repo_root: Path = REPO_ROOT, readers: Readers = DEFAULT_READERS
) -> str:
    """R5 Stage B: freeze the reanalysis static support in the ledger file; return its digest.

    The approved location, the records directory, and the ledger's directory
    lie outside the repository. The two static-field records pass the
    operator step 1 checks (role, collection DOI, verified disposition,
    vintage evidence, and the retained file's name, size, and SHA-256) and
    name distinct files. Each reanalysis path's static water set,
    components, and weights are then computed and written once to
    ``ledger_path``, with the vertex table and the ledger identity
    (:func:`~scripts.h01.ledger.ledger_document`). The returned
    SHA-256 of the file is the ledger digest the Stage B gate records. (A Stage D
    plan binds the Stage C ledger, which covers all three paths.) ``readers`` is a test-only override.
    """
    return _freeze(plan, None, repo_root, readers)


def freeze_stage_c_ledger(
    plan: StageCPlan, *, repo_root: Path = REPO_ROOT, readers: Readers = DEFAULT_READERS
) -> str:
    """R5 Stage C gate (O1): freeze all three paths in a new ledger version; return its digest.

    As :func:`freeze_ledger`, and every OISST record passes the same operator
    step 1 checks, carries the final name of a distinct file, and the records
    cover every study day exactly. The OISST static water set, components,
    and weights are computed from all of those days (pass 1) and frozen with
    the reanalysis paths; the OISST entry's source is one digest of every
    day's record and SHA-256 (:func:`~scripts.h01.ledger.oisst_source`).
    """
    return _freeze(plan, plan.oisst, repo_root, readers)


def _freeze(
    plan: StageBPlan,
    oisst_ids: Sequence[str] | None,
    repo_root: Path,
    readers: Readers,
) -> str:
    """The ledger freeze of Stage B (``oisst_ids`` is ``None``) or of the Stage C gate."""
    plan = replace(
        plan,
        approved_root=Path(plan.approved_root).resolve(),
        records_dir=Path(plan.records_dir).resolve(),
        ledger_path=Path(plan.ledger_path).resolve(),
    )
    records.assert_outside_repository(plan.approved_root, repo_root)
    _check_directory("records_dir", plan.records_dir, plan.approved_root, repo_root)
    directory = plan.ledger_path.parent
    _check_directory("the ledger's directory", directory, plan.approved_root, repo_root)
    if plan.ledger_path.exists():
        raise ValueError(f"{plan.ledger_path} already exists and is written once")
    ledger.check_identity(plan.ledger_version, plan.ledger_date)
    era5, merra2 = (
        _verified_asset(plan.records_dir, plan.approved_root, repo_root, record_id, kind)
        for record_id, kind in (
            (plan.era5_invariants, ERA5_INVARIANTS),
            (plan.merra2_constants, MERRA2_CONSTANTS),
        )
    )
    if era5.retention_path == merra2.retention_path:
        raise ValueError("the two static-field records name the same file")
    oisst_days = (
        None if oisst_ids is None else _stage_c_oisst(plan, oisst_ids, (era5, merra2), repo_root)
    )
    parts = _reanalysis_static(readers, era5, merra2)
    sources = {config.PATH_ERA5: era5, config.PATH_MERRA2: merra2}
    if oisst_days is not None:
        days = oisst_days
        parts[config.PATH_OISST] = pipeline.oisst_static(
            lambda: (_oisst_day(readers, day, _retained(rec)) for day, rec in days)
        )
    document = ledger.ledger_document(
        plan.ledger_version, plan.ledger_date, parts.values(), sources, oisst_days
    )
    data = ledger.ledger_bytes(document)
    write_once(plan.ledger_path, data)
    return hashlib.sha256(data).hexdigest()


def _stage_c_oisst(
    plan: StageBPlan,
    oisst_ids: Sequence[str],
    statics: Sequence[AssetRecord],
    repo_root: Path,
) -> tuple[tuple[date, AssetRecord], ...]:
    """The verified OISST records of a Stage C freeze, in study-day order."""
    if len(set(oisst_ids)) != len(oisst_ids):
        raise ValueError("the plan names an OISST record more than once")
    recs = [
        _verified_asset(plan.records_dir, plan.approved_root, repo_root, record_id, OISST_DAY)
        for record_id in oisst_ids
    ]
    files = [str(rec.retention_path) for rec in (*statics, *recs)]
    if len(set(files)) != len(files):
        raise ValueError("an OISST record names a file another input names")
    return _oisst_inputs(recs)


# --- Stage D -------------------------------------------------------------------------------------


def run_stage_d(
    plan: StageDPlan,
    *,
    repo_root: Path = REPO_ROOT,
    readers: Readers = DEFAULT_READERS,
    bootstrap_replicates: int = config.BOOTSTRAP_REPLICATES,
    permutation_replicates: int = config.PERMUTATION_REPLICATES,
) -> StageDOutcome:
    """Run H01 Stage D on the plan's verified assets; return the results and run record.

    Operator step 1 runs first, then the pre-flight checks, so nothing is read
    from a provider file before every input passes; before either, the running
    sources must match the plan's bound ``source_sha256``. A run that already wrote
    its run record is a stop: its outputs are immutable. ``readers`` and the
    replicate counts are test-only overrides; Stage D uses the defaults (the
    bound readers and the frozen 10 000 replicates).
    """
    _check_source_digest(plan.source_sha256)
    plan = _resolved(plan, repo_root)
    inputs = verify_inputs(plan, repo_root)
    run, roni = _identify(
        plan, repo_root, readers, inputs, bootstrap_replicates, permutation_replicates
    )
    return _execute(run, roni)


def _execute(run: _Run, roni: Mapping[tuple[int, str], float]) -> StageDOutcome:
    """Steps 2--4 of a run whose inputs passed operator step 1."""
    run_record = run.output("run-record")
    if run_record.exists():
        raise ValueError(
            f"{run_record.name} exists: this run is recorded and its outputs are final"
        )
    static = _static(run)
    support_sha256 = ledger.support_digests(static)
    months = _basin_months(run, static, support_sha256)
    result = pipeline.analyze(
        ledger_version=run.plan.ledger_version,
        support=static.records,
        support_months=months,
        roni=roni,
        bootstrap_replicates=run.bootstrap_replicates,
        permutation_replicates=run.permutation_replicates,
    )
    results = run.output("results")
    replace_atomically(results, _canonical(result.to_records()))

    outputs = (*(run.output(_months_name(path)) for path in pipeline.PATHS), results)
    record_ids = (*(run.name(_months_name(path)) for path in pipeline.PATHS), None)
    listed = []
    for target, record_id in zip(outputs, record_ids):
        digest, size = records.sha256_file(target)
        listed.append(
            {"file": target.name, "sha256": digest, "byte_size": size, "record_id": record_id}
        )
    summary = {
        **run.identity,
        "identity_sha256": run.identity_sha256,
        "static_support_sha256": support_sha256,
        "outputs": listed,
    }
    write_once(run_record, _canonical(summary))
    return StageDOutcome(result, run_record, outputs)


def _log_frozen(plan: StageBPlan, digest: str) -> None:
    logger.info(
        "H01 ledger %s frozen: %s, SHA-256 %s", plan.ledger_version, plan.ledger_path, digest
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Command line: ``python -m scripts.h01.runner [--stage-b | --stage-c] PLAN.json``.

    The plan is a :class:`StageDPlan` and Stage D runs; with ``--stage-b`` it
    is a :class:`StageBPlan` and the reanalysis ledger is frozen; with
    ``--stage-c`` it is a :class:`StageCPlan` and the three-path ledger is
    frozen.
    """
    parser = argparse.ArgumentParser(
        description="H01 ledger freeze (Stage B or C), or Stage D run, on verified, retained assets"
    )
    parser.add_argument(
        "plan",
        type=Path,
        help="JSON plan with the StageDPlan (or, with --stage-b or --stage-c, "
        "StageBPlan or StageCPlan) fields",
    )
    stage = parser.add_mutually_exclusive_group()
    stage.add_argument(
        "--stage-b", action="store_true", help="freeze the Stage B ledger instead of Stage D"
    )
    stage.add_argument(
        "--stage-c", action="store_true", help="freeze the Stage C ledger instead of Stage D"
    )
    args = parser.parse_args(argv)
    text = Path(args.plan).read_text(encoding="utf-8")
    if args.stage_b:
        stage_b = stage_b_plan_from_json(text)
        _log_frozen(stage_b, freeze_ledger(stage_b))
        return 0
    if args.stage_c:
        stage_c = stage_c_plan_from_json(text)
        _log_frozen(stage_c, freeze_stage_c_ledger(stage_c))
        return 0
    outcome = run_stage_d(plan_from_json(text))
    logger.info("H01 Stage D run recorded: %s", outcome.run_record)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
