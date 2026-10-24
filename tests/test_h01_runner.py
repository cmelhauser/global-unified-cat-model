"""Tests for the H01 Stage D runner (synthetic files in tmp_path; no provider data).

Operator step 1 runs on small synthetic files under a temporary approved
location, each named as the section 1 asset rules require and described by a
section 4 record; its success path uses a two-month study period, so the number
of files stays small. The Stage C ledger freeze (all three paths) runs on the same records, and
its ledger is the one the Stage D runs bind. Whole runs start from verified inputs held in memory: fake
readers build each day or month from a seeded synthetic world by file name, so a
run over the full 1982--2024 period takes seconds. One test reads a real
synthetic NetCDF file through the bound OISST reader; the readers themselves are
tested in test_h01_readers.py.
"""

from __future__ import annotations

import dataclasses
import hashlib
import inspect
import json
import os
import re
import stat
import sys
from collections.abc import Iterable, Iterator
from datetime import date, timedelta
from importlib import metadata
from pathlib import Path
from typing import Any

import eccodes
import netCDF4
import numpy as np
import pytest
import shapely
from numpy.typing import NDArray

from scripts.h01 import config, ledger, pipeline, records, runner
from scripts.h01.geometry import centre_in_basin
from scripts.h01.readers import (
    OisstDay,
    WindMonth,
    iter_era5_winds,
    read_era5_invariants,
    read_merra2_constants,
    read_merra2_month,
    read_oisst_day,
    read_roni,
    read_roni_table,
)
from scripts.h01.regime import CPC_SEASONS
from scripts.h01.temporal import Month, month_range

ROOT = Path(__file__).resolve().parents[1]
OISST, ERA5, MERRA2 = pipeline.PATHS
MONTHS = list(pipeline.STUDY_MONTHS)
FIRST_DAY, LAST_DAY = pipeline.study_days()
DAYS = [FIRST_DAY + timedelta(days=k) for k in range((LAST_DAY - FIRST_DAY).days + 1)]
SHORT_MONTHS = [(1982, 1), (1982, 2)]  # the period of the operator step 1 files
SHORT_DAYS = [d for d in DAYS if (d.year, d.month) in SHORT_MONTHS]
BASINS = config.REPORTING_BASIN_IDS
B, P = 10, 10  # test-only replicate counts
LEDGER_VERSION = "H01-BASIN-MASK-LEDGER-synthetic"
LEDGER_DATE = "2026-10-05"
AS_OF = "2025-03-01T10:00:00Z/2025-03-01T11:00:00Z"
VERIFIED: dict[str, Any] = {
    "disposition": "verified",
    "verified_by": "synthetic-verifier",
    "verified_at_utc": "2025-03-02T00:00:00Z",
}
INTERRUPTED_AT = (1990, 6)
ERA5_FILES = {  # two ERA5 wind files, streamed in plan order
    "era5-winds-1982-2003.grib": ((1982, 1), (2003, 12)),
    "era5-winds-2004-2024.grib": ((2004, 1), (2024, 12)),
}
GRIDS = {
    OISST: (np.arange(-87.5, 90.0, 5.0), np.arange(2.5, 360.0, 5.0)),
    ERA5: (np.arange(90.0, -90.1, -5.0), np.arange(0.0, 360.0, 5.0)),
    MERRA2: (np.arange(-90.0, 90.1, 5.0), np.arange(-180.0, 180.0, 7.5)),
}


def _index(month: Month) -> int:
    return (month[0] - 1982) * 12 + month[1] - 1


def _labels(lats: NDArray[np.float64], lons: NDArray[np.float64]) -> NDArray[np.int64]:
    """Index of the basin owning each cell centre, or ``len(BASINS)`` for none."""
    lat2, lon2 = np.meshgrid(lats, lons, indexing="ij")
    labels = np.full(lat2.shape, len(BASINS), dtype=np.int64)
    for k, basin in enumerate(BASINS):
        labels[centre_in_basin(basin, lat2, lon2)] = k
    return labels


class World:
    """Basin-level monthly anomalies on three coarse grids; every basin but NA is iced."""

    def __init__(self) -> None:
        rng = np.random.default_rng(20261005)
        shape = (len(BASINS) + 1, len(MONTHS))
        self.sst, self.du, self.dv = (rng.normal(size=shape) for _ in range(3))
        # 850 hPa winds of their own per path, component, basin, and month.
        self.lower = {
            path: (rng.normal(size=shape), rng.normal(size=shape)) for path in (ERA5, MERRA2)
        }
        self.labels = {path: _labels(*GRIDS[path]) for path in pipeline.PATHS}
        self.iced = np.ones(len(BASINS) + 1, dtype=bool)
        self.iced[[BASINS.index("NA"), len(BASINS)]] = False
        lats = GRIDS[OISST][0]
        self.land = np.broadcast_to(np.abs(lats)[:, None] > 80.0, self.labels[OISST].shape)

    def oisst_day(self, day: date) -> OisstDay:
        """Return the OISST day for ``day`` from the toy world."""
        labels = self.labels[OISST]
        sst = 20.0 + self.sst[labels, _index((day.year, day.month))]
        sst[self.land] = np.nan
        ice = np.where(self.iced[labels], 0.5, np.nan)
        return OisstDay(day, *GRIDS[OISST], sst, np.full(labels.shape, 0.3), ice)

    def wind(self, path: str, month: Month) -> WindMonth:
        """Return the toy wind month of ``path`` for ``month``."""
        labels, i = self.labels[path], _index(month)
        u850, v850 = (2.0 + level[labels, i] for level in self.lower[path])
        u200, v200 = u850 + 10.0 + self.du[labels, i], v850 + 1.0 + self.dv[labels, i]
        return WindMonth(month, *GRIDS[path], u200, u850, v200, v850)

    @staticmethod
    def statics(path: str) -> tuple[Any, ...]:
        """Return the toy static fields (land-sea mask or ocean fraction) of ``path``."""
        lats, lons = GRIDS[path]
        land = np.broadcast_to(np.abs(lats)[:, None] > 80.0, (lats.size, lons.size)).astype(float)
        field = land if path == ERA5 else 1.0 - land  # land_sea_mask, or FROCEAN
        return lats, lons, field, np.zeros_like(field)

    @staticmethod
    def roni_text() -> str:
        """Return a RONI table text with every season neutral."""
        rows = [f"{year} " + " ".join(["0.0"] * len(CPC_SEASONS)) for year in range(1950, 2025)]
        return "\n".join(["Year " + " ".join(CPC_SEASONS), *rows]) + "\n"

    def inputs(self) -> dict[str, Any]:
        """The same world as in-memory ``run_pipeline`` inputs."""
        return {
            "ledger_version": LEDGER_VERSION,
            "oisst_days": lambda: map(self.oisst_day, DAYS),
            "era5_invariants": self.statics(ERA5),
            "era5_winds": [self.wind(ERA5, m) for m in MONTHS],
            "merra2_constants": self.statics(MERRA2),
            "merra2_winds": [self.wind(MERRA2, m) for m in MONTHS],
            "roni": read_roni_table(self.roni_text()),
            "bootstrap_replicates": B,
            "permutation_replicates": P,
        }


class Interrupted(Exception):
    """A run stopped part-way, as an interruption would stop it."""


class Reads:
    """Fake readers keyed by file name (no file is opened); each read is logged."""

    def __init__(self, world: World, interrupt: Month | None = None) -> None:
        self.world = world
        self.interrupt = interrupt
        self.oisst: list[date] = []
        self.merra2: list[Month] = []

    def readers(self) -> runner.Readers:
        return runner.Readers(
            oisst_day=self.oisst_day,
            era5_winds=self.era5_winds,
            era5_invariants=lambda path: self.world.statics(ERA5),
            merra2_month=self.merra2_month,
            merra2_constants=lambda path: self.world.statics(MERRA2),
        )

    def oisst_day(self, path: Path) -> OisstDay:
        """Return an empty OISST day for the file ``path`` and record that it was read."""
        match = runner.OISST_FINAL_NAME.fullmatch(path.name)
        assert match is not None
        stamp = match.group(1)
        day = date(int(stamp[:4]), int(stamp[4:6]), int(stamp[6:]))
        self.oisst.append(day)
        return self.world.oisst_day(day)

    def era5_winds(self, path: Path) -> Iterator[WindMonth]:
        for month in month_range(*ERA5_FILES[path.name]):
            yield self.world.wind(ERA5, month)

    def merra2_month(self, path: Path) -> WindMonth:
        """Return an empty MERRA-2 month for ``path`` and record it, or raise if it is the interrupt month."""
        match = runner.MERRA2_GRANULE_NAME.fullmatch(path.name)
        assert match is not None
        month = (int(match.group(2)), int(match.group(3)))
        if month == self.interrupt:
            raise Interrupted(month)
        self.merra2.append(month)
        return self.world.wind(MERRA2, month)


def _refuse(*args: object) -> Any:
    raise AssertionError(f"no provider file should be read here: {args}")


REFUSE = runner.Readers(*([_refuse] * len(dataclasses.fields(runner.Readers))))


def manifest_stream(month: Month) -> str:
    """Section 1: 100 to 1991, 200 to 2000, 300 to 2010, 400 after; 401 when reprocessed."""
    if month in {(2019, 4), (2020, 9), (2021, 6), (2021, 7), (2021, 8), (2021, 9)}:
        return "401"
    year = month[0]
    return "100" if year <= 1991 else "200" if year <= 2000 else "300" if year <= 2010 else "400"


def oisst_name(day: date) -> str:
    return f"oisst-avhrr-v02r01.{day:%Y%m%d}.nc"


def merra2_name(month: Month) -> str:
    return f"MERRA2_{manifest_stream(month)}.instM_3d_asm_Np.{month[0]}{month[1]:02d}.nc4"


def _record(
    record_id: str, kind: runner.InputKind, path: Path, data: bytes, **changes: Any
) -> records.AssetRecord:
    """A verified section 4 record of a retained file holding ``data``."""
    base = records.AssetRecord(
        record_id=record_id,
        h01_role=kind.role,
        collection_id=f"synthetic {kind.label}",
        doi=kind.doi,
        request_payload=None,
        payload_sha256=None,
        as_of_utc=AS_OF,
        vintage_evidence=f"synthetic vintage evidence for {path.name}",
        asset_id=None,
        filename=path.name,
        asset_sha256=hashlib.sha256(data).hexdigest(),
        byte_size=len(data),
        retention_path=str(path),
        **VERIFIED,
    )
    return dataclasses.replace(base, **changes)


def _inputs(
    files: Path, days: Iterable[date], months: Iterable[Month]
) -> list[tuple[str, runner.InputKind, str]]:
    """(record ID, kind, file name) of every input, in plan order."""
    return [
        ("roni", runner.RONI_TABLE, "roni.txt"),
        ("era5-invariants", runner.ERA5_INVARIANTS, "era5-static.grib"),
        ("merra2-constants", runner.MERRA2_CONSTANTS, "MERRA2_101.const_2d_asm_Nx.00000000.nc4"),
        *((name.removesuffix(".grib"), runner.ERA5_WINDS, name) for name in ERA5_FILES),
        *((f"merra2-{y}{m:02d}", runner.MERRA2_GRANULE, merra2_name((y, m))) for y, m in months),
        *((f"oisst-{d:%Y%m%d}", runner.OISST_DAY, oisst_name(d)) for d in days),
    ]


# --- Operator step 1 on synthetic files ----------------------------------------------------


@dataclasses.dataclass(frozen=True)
class Assets:
    """The approved root, repository, and plan that a Stage D test run uses."""

    approved: Path
    repo: Path
    plan: runner.StageDPlan


def stage_b_plan(approved: Path, **changes: Any) -> runner.StageBPlan:
    """Build a Stage B plan under ``approved``, with ``changes`` overriding fields."""
    plan = runner.StageBPlan(
        approved_root=approved,
        records_dir=approved / "records",
        ledger_path=approved / "ledger.json",
        ledger_version=LEDGER_VERSION,
        ledger_date=LEDGER_DATE,
        era5_invariants="era5-invariants",
        merra2_constants="merra2-constants",
    )
    return dataclasses.replace(plan, **changes)


def stage_c_plan(approved: Path, oisst: tuple[str, ...] = (), **changes: Any) -> runner.StageCPlan:
    stage_b = dataclasses.asdict(stage_b_plan(approved))
    return runner.StageCPlan(**{**stage_b, "oisst": oisst, **changes})


def build_assets(root: Path, world: World) -> Assets:
    """Files and records of a two-month study period, plus records that must stop a run.

    The Stage C freeze of the static-field and OISST records writes the ledger
    the plan binds.
    """
    approved, repo = root / "approved", root / "repo"
    files, source = approved / "assets", approved / "records"
    for directory in (files, source, repo, approved / "out"):
        directory.mkdir(parents=True)

    def store(rec: records.AssetRecord) -> str:
        data = records.canonical_payload(records.record_to_dict(rec)) + b"\n"
        (source / f"{rec.record_id}.json").write_bytes(data)
        return rec.record_id

    def stored(record_id: str, kind: runner.InputKind, name: str, **changes: Any) -> str:
        data = changes.pop("content", f"synthetic {name}\n".encode())
        (files / name).write_bytes(data)
        return store(_record(record_id, kind, files / name, data, **changes))

    ids = [
        stored(
            record_id,
            kind,
            name,
            **({"content": world.roni_text().encode()} if name == "roni.txt" else {}),
        )
        for record_id, kind, name in _inputs(files, SHORT_DAYS, SHORT_MONTHS)
    ]
    roni_file = files / "roni.txt"
    roni = roni_file.read_bytes()
    store(_record("roni-no-vintage", runner.RONI_TABLE, roni_file, roni, vintage_evidence=None))
    store(
        _record(
            "roni-unresolved",
            runner.RONI_TABLE,
            roni_file,
            roni,
            disposition="unresolved",
            verified_by=None,
            verified_at_utc=None,
        )
    )
    store(_record("roni-mismatch", runner.RONI_TABLE, roni_file, roni, disposition="mismatch"))
    stored("roni-changed", runner.RONI_TABLE, "roni-changed.txt")
    (files / "roni-changed.txt").write_bytes(b"changed after verification\n")
    elsewhere = root / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "roni.txt").write_bytes(roni)
    store(_record("roni-outside", runner.RONI_TABLE, elsewhere / "roni.txt", roni))
    first_era5 = files / next(iter(ERA5_FILES))
    store(_record("era5-winds-copy", runner.ERA5_WINDS, first_era5, first_era5.read_bytes()))
    static = files / "era5-static.grib"
    store(
        _record(
            "era5-invariants-derived",
            runner.ERA5_INVARIANTS,
            static,
            static.read_bytes(),
            derived_from=("era5-invariants",),
            transform_id=config.TRANSFORM_IDS[1],
        )
    )
    # Another verified ERA5 invariant-field file (a re-download), and a MERRA-2
    # constants record of the ERA5 file: neither is what the ledger froze.
    stored("era5-invariants-other", runner.ERA5_INVARIANTS, "era5-static-redownload.grib")
    store(
        _record("merra2-constants-same-file", runner.MERRA2_CONSTANTS, static, static.read_bytes())
    )
    stage_b = stage_b_plan(approved)
    stage_c = stage_c_plan(approved, tuple(f"oisst-{d:%Y%m%d}" for d in SHORT_DAYS))
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(pipeline, "study_days", lambda: (SHORT_DAYS[0], SHORT_DAYS[-1]))
        digest = runner.freeze_stage_c_ledger(
            stage_c, repo_root=repo, readers=Reads(world).readers()
        )
    n_merra2 = len(SHORT_MONTHS)
    plan = runner.StageDPlan(
        approved_root=approved,
        records_dir=source,
        work_dir=approved / "work",
        output_dir=approved / "out",
        ledger_path=stage_b.ledger_path,
        ledger_version=LEDGER_VERSION,
        ledger_sha256=digest,
        source_sha256=runner.source_digest(),
        roni=ids[0],
        era5_invariants=ids[1],
        merra2_constants=ids[2],
        era5_winds=tuple(ids[3:5]),
        merra2_winds=tuple(ids[5 : 5 + n_merra2]),
        oisst=tuple(ids[5 + n_merra2 :]),
    )
    return Assets(approved, repo, plan)


@pytest.fixture(scope="module")
def world() -> World:
    return World()


@pytest.fixture(scope="module")
def assets(tmp_path_factory: pytest.TempPathFactory, world: World) -> Assets:
    return build_assets(tmp_path_factory.mktemp("stage-d"), world)


@pytest.fixture
def short_period(monkeypatch: pytest.MonkeyPatch) -> None:
    """The study period of the step 1 files: 1982-01 -- 1982-02."""
    monkeypatch.setattr(pipeline, "STUDY_MONTHS", tuple(SHORT_MONTHS))
    monkeypatch.setattr(pipeline, "study_days", lambda: (SHORT_DAYS[0], SHORT_DAYS[-1]))


def test_operator_step_1_passes_then_the_run_executes(
    assets: Assets, short_period: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    executed: list[Any] = []

    def execute(run: Any, roni: Any) -> str:
        executed.append((run, roni))
        return "executed"

    monkeypatch.setattr(runner, "_execute", execute)
    plan = assets.plan
    readers = dataclasses.replace(REFUSE, roni_table=read_roni_table)
    assert runner.run_stage_d(plan, repo_root=assets.repo, readers=readers) == "executed"
    [(run, roni)] = executed
    assert roni == read_roni_table(World.roni_text())
    inputs = run.inputs
    assert [day for day, _ in inputs.oisst] == SHORT_DAYS
    assert [month for month, _ in inputs.merra2_winds] == SHORT_MONTHS
    assert inputs.record_ids() == {
        "oisst": list(plan.oisst),
        "era5_winds": list(plan.era5_winds),
        "era5_invariants": [plan.era5_invariants],
        "merra2_winds": list(plan.merra2_winds),
        "merra2_constants": [plan.merra2_constants],
        "roni": [plan.roni],
    }
    assert (run.bootstrap_replicates, run.permutation_replicates) == (10_000, 10_000)
    ledger_bytes = plan.ledger_path.read_bytes()
    assert run.identity["ledger_sha256"] == hashlib.sha256(ledger_bytes).hexdigest()
    assert inputs.ledger == ledger.parse_ledger(ledger_bytes)
    oisst_source = ledger.oisst_source(inputs.oisst)
    assert inputs.ledger.sources == {
        OISST: (oisst_source["record_id"], oisst_source["asset_sha256"]),
        ERA5: (plan.era5_invariants, inputs.era5_invariants.asset_sha256),
        MERRA2: (plan.merra2_constants, inputs.merra2_constants.asset_sha256),
    }
    assert run.identity_sha256 == records.payload_sha256(run.identity)
    assert run.plan.output_dir.is_absolute() and run.repo_root == assets.repo


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"ledger_sha256": "0" * 64}, "not the bound 0000"),
        ({"ledger_version": "H01-BASIN-MASK-LEDGER-other"}, "is ledger '.*-synthetic', not"),
        (
            {"era5_invariants": "era5-invariants-other"},
            "froze the era5-monthly-200/850 static support from record 'era5-invariants'",
        ),
        ({"era5_winds": ()}, "names no ERA5 wind file"),
        ({"era5_winds": ("era5-winds-1982-2003",) * 2}, "more than once"),
        ({"roni": "merra2-constants", "merra2_constants": "roni"}, "is not a CPC RONI table"),
        ({"roni": "../records/roni"}, "holds record 'roni'"),
        ({"era5_invariants": "era5-invariants-derived"}, "derived artifact"),
        ({"roni": "roni-unresolved"}, "disposition 'unresolved'"),
        ({"roni": "roni-mismatch"}, "disposition 'mismatch'"),
        ({"roni": "roni-no-vintage"}, "unresolved vintage blocks execution"),
        ({"roni": "roni-changed"}, "a mismatch is a stop"),
        ({"roni": "roni-outside"}, "not under the approved retention location"),
        (
            {"era5_winds": ("era5-winds-1982-2003", "era5-winds-copy")},
            "names a file another input names",
        ),
        ({"merra2_winds": ("merra2-198201",)}, "MERRA-2 granules cover 1 months"),
        ({"oisst": ("oisst-19820101",)}, "OISST files cover 1 days"),
    ],
)
def test_operator_step_1_stops_before_any_field_is_read(
    assets: Assets, short_period: None, changes: dict[str, Any], message: str
) -> None:
    plan = dataclasses.replace(assets.plan, **changes)
    with pytest.raises(ValueError, match=message):
        runner.run_stage_d(plan, repo_root=assets.repo, readers=REFUSE)


def test_the_source_digest_is_the_digest_of_the_source_map() -> None:
    assert runner.source_digest() == records.payload_sha256(runner.source_sha256())
    assert re.fullmatch("[0-9a-f]{64}", runner.source_digest())


def test_a_run_stops_unless_the_running_sources_match_the_bound_digest(
    assets: Assets, short_period: None
) -> None:
    other = dataclasses.replace(assets.plan, source_sha256="0" * 64)
    with pytest.raises(ValueError, match=r"not the 0{64} bound at the gate"):
        runner.run_stage_d(other, repo_root=assets.repo, readers=REFUSE)
    # The check comes before the plan's paths are even resolved.
    unresolvable = dataclasses.replace(
        assets.plan, source_sha256="1" * 64, approved_root=Path("/does/not/exist")
    )
    with pytest.raises(ValueError, match="bound at the gate"):
        runner.run_stage_d(unresolvable, repo_root=assets.repo, readers=REFUSE)


def test_a_source_change_during_input_verification_stops_the_run(
    assets: Assets, short_period: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    real = runner.source_sha256()
    changed = {**real, "scripts/h01/runner.py": "f" * 64}
    maps = iter([real, changed])
    monkeypatch.setattr(runner, "source_sha256", lambda: next(maps))
    plan = dataclasses.replace(assets.plan, source_sha256=records.payload_sha256(real))
    readers = dataclasses.replace(REFUSE, roni_table=read_roni_table)
    with pytest.raises(ValueError, match="bound at the gate"):
        runner.run_stage_d(plan, repo_root=assets.repo, readers=readers)


def test_a_changed_source_map_is_refused_and_the_bound_map_is_accepted(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    real = runner.source_sha256()
    bound = records.payload_sha256(real)
    runner._check_source_digest(bound)
    monkeypatch.setattr(
        runner, "source_sha256", lambda: {**real, "scripts/h01/config.py": "0" * 64}
    )
    with pytest.raises(ValueError, match="bound at the gate"):
        runner._check_source_digest(bound)


def test_a_roni_table_without_a_scored_season_year_stops_before_any_field_is_read(
    assets: Assets, short_period: None
) -> None:
    # R2(b): the pre-flight checks run on the RONI table before any provider file is read.
    def gapped(text: str) -> dict[tuple[int, str], float]:
        return {k: v for k, v in read_roni_table(text).items() if k != (2016, "SON")}

    readers = dataclasses.replace(REFUSE, roni_table=gapped)
    with pytest.raises(ValueError, match="no RONI phase for season-year 2016 SON"):
        runner.run_stage_d(assets.plan, repo_root=assets.repo, readers=readers)


def test_every_location_is_outside_git_and_under_the_approved_root(
    assets: Assets, tmp_path: Path
) -> None:
    approved, plan = assets.approved, assets.plan
    inside_repo = assets.repo / "out"
    nested = approved / "nested-work" / "out"
    for directory in (inside_repo, nested):
        directory.mkdir(parents=True, exist_ok=True)
    cases = [
        ({"records_dir": approved / "missing"}, "records_dir must be an existing directory"),
        ({"output_dir": inside_repo}, "inside the repository"),
        ({"output_dir": tmp_path}, "not under the approved retention location"),
        ({"work_dir": approved}, "not under the approved retention location"),
        ({"ledger_path": tmp_path / "ledger.json"}, "not under the approved retention location"),
        ({"work_dir": plan.output_dir}, "must not hold"),
        ({"work_dir": nested.parent, "output_dir": nested}, "must not hold"),
        # An output and its derived record share a file name (final review round 1).
        ({"output_dir": plan.records_dir}, "records_dir and output_dir are both"),
        ({"records_dir": plan.output_dir}, "records_dir and output_dir are both"),
        # work/ is deleted, so it holds neither the ledger nor any input file.
        (
            {"work_dir": approved / "frozen", "ledger_path": approved / "frozen" / "ledger.json"},
            "must not hold the ledger",
        ),
        ({"work_dir": approved / "assets"}, "must not hold input 'roni'"),
        # The approved location itself lies outside the repository (final review round 2).
        ({"approved_root": assets.repo}, f"{re.escape(str(assets.repo))} is inside the repo"),
    ]
    for changes, message in cases:
        with pytest.raises(ValueError, match=message):
            runner.verify_inputs(dataclasses.replace(plan, **changes), assets.repo)


def test_a_run_from_a_linked_worktree_refuses_the_main_working_tree(assets: Assets) -> None:
    # Final review round 2: Stage D runs the frozen code from a linked worktree,
    # so ``repo_root`` is that checkout. An approved location that holds the
    # main working tree must still not let an output, the records, work/, the
    # ledger, or an input into it.
    main = assets.approved / "main-checkout"
    gitdir = main / ".git" / "worktrees" / "wt"
    gitdir.mkdir(parents=True)
    (main / "out").mkdir()
    worktree = main / ".claude" / "worktrees" / "wt"
    worktree.mkdir(parents=True)
    (worktree / ".git").write_text(f"gitdir: {gitdir}\n")
    plan = assets.plan
    for changes in (
        {"output_dir": main / "out"},
        {"records_dir": main},
        {"work_dir": main / "work"},
        {"ledger_path": main / "ledger.json"},
        {"approved_root": main, "output_dir": main / "out"},
    ):
        with pytest.raises(ValueError, match="is inside the Git working tree"):
            runner.verify_inputs(dataclasses.replace(plan, **changes), worktree)
    for stage_b in (
        stage_b_plan(assets.approved, ledger_path=main / "ledger.json"),
        stage_b_plan(main, records_dir=plan.records_dir, ledger_path=main / "ledger.json"),
    ):
        with pytest.raises(ValueError, match=r"is inside the Git working tree .*main-checkout;"):
            runner.freeze_ledger(stage_b, repo_root=worktree, readers=REFUSE)
    assert not (main / "ledger.json").exists()


def test_work_dir_is_compared_with_what_it_must_not_hold_by_file_identity(
    tmp_path: Path,
) -> None:
    # Final review round 2: compared by name only, an alias of the records
    # directory (on the case-insensitive approved volume, a case variant)
    # passed as work_dir, and the run then wrote its work months into it.
    held = tmp_path / "records"
    held.mkdir()
    alias = tmp_path / "alias"
    alias.symlink_to(held, target_is_directory=True)
    with pytest.raises(ValueError, match="must not hold records_dir"):
        runner._check_not_in_work(alias, held, "records_dir")
    with pytest.raises(ValueError, match="must not hold the ledger"):
        runner._check_not_in_work(alias, held / "frozen" / "ledger.json", "the ledger")
    runner._check_not_in_work(tmp_path / "work", held, "records_dir")  # not yet created


def test_a_case_variant_work_dir_is_refused(assets: Assets, short_period: None) -> None:
    # Final review round 2: the approved volume is case-insensitive, so there a
    # case variant of the records, output, or assets directory is that directory.
    approved, plan = assets.approved, assets.plan
    for name, message in (
        ("RECORDS", "must not hold records_dir"),
        ("OUT", "must not hold output_dir"),
        ("ASSETS", "must not hold input 'roni'"),
    ):
        changed = dataclasses.replace(plan, work_dir=approved / name)
        if (approved / name).exists():  # case-insensitive volume: the same directory
            with pytest.raises(ValueError, match=message):
                runner.run_stage_d(changed, repo_root=assets.repo, readers=REFUSE)
        else:  # case-sensitive volume: another directory, which does not exist yet
            assert runner.verify_inputs(changed, assets.repo).roni.record_id == plan.roni


def test_an_existing_work_dir_holding_other_files_stops_the_run(
    assets: Assets, short_period: None
) -> None:
    # Final review round 2: work/ is deleted at the end of a run and its cleanup
    # refuses any file the runner did not write, so such a file stops the run
    # before any field is read, not after every month is written.
    work = assets.approved / "occupied-work"
    (work / "sub").mkdir(parents=True)
    (work / "notes.txt").write_text("not the runner's\n")
    plan = dataclasses.replace(assets.plan, work_dir=work)
    with pytest.raises(ValueError, match=r"holds \['notes.txt', 'sub'\], which the runner does"):
        runner.run_stage_d(plan, repo_root=assets.repo, readers=REFUSE)
    assert sorted(entry.name for entry in work.iterdir()) == ["notes.txt", "sub"]
    not_a_directory = assets.approved / "work-file"
    not_a_directory.write_text("x")
    with pytest.raises(ValueError, match="exists and is not a directory"):
        runner.verify_inputs(dataclasses.replace(plan, work_dir=not_a_directory), assets.repo)
    # The files a run writes there are a resume, not a stop.
    (work / "notes.txt").unlink()
    (work / "sub").rmdir()
    (work / "1982-01.json").write_bytes(b"{}\n")
    (work / ".h01-interrupted.tmp").write_bytes(b"")
    assert runner.verify_inputs(plan, assets.repo).roni.record_id == plan.roni


# --- Stage B and Stage C: the ledger freezes ----------------------------------------------------------------


def test_stage_c_freezes_all_three_paths_once(assets: Assets) -> None:
    plan = assets.plan
    data = plan.ledger_path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == plan.ledger_sha256
    assert stat.S_IMODE(plan.ledger_path.stat().st_mode) == 0o400
    document = json.loads(data)
    assert data == ledger.ledger_bytes(document)
    assert (document["ledger_version"], document["ledger_date"]) == (LEDGER_VERSION, LEDGER_DATE)
    assert document["configuration_digest"] == config.configuration_digest()
    statics = {ERA5: plan.era5_invariants, MERRA2: plan.merra2_constants}
    assert sorted(document["paths"]) == sorted(pipeline.PATHS)
    oisst_days = [
        (d, records.read_record(plan.records_dir / f"oisst-{d:%Y%m%d}.json")) for d in SHORT_DAYS
    ]
    assert document["paths"][OISST]["source"] == ledger.oisst_source(oisst_days)
    assert document["paths"][OISST]["n_water_cells"] > 0
    for path, record_id in statics.items():
        rec = records.read_record(plan.records_dir / f"{record_id}.json")
        entry = document["paths"][path]
        assert entry["source"] == {
            "record_id": rec.record_id,
            "doi": rec.doi,
            "filename": rec.filename,
            "asset_sha256": rec.asset_sha256,
        }
        part = pipeline.reanalysis_static(path, World.statics(path))
        assert entry["static_support_sha256"] == ledger.support_sha256(part)
        assert entry["support"] == [pipeline.plain_record(r) for r in part.records]
    stage_c = stage_c_plan(assets.approved, plan.oisst)
    with pytest.raises(ValueError, match="already exists and is written once"):
        runner.freeze_stage_c_ledger(stage_c, repo_root=assets.repo, readers=REFUSE)
    with pytest.raises(ValueError, match="already exists and is written once"):
        runner.freeze_ledger(stage_b_plan(assets.approved), repo_root=assets.repo, readers=REFUSE)


def test_stage_b_freezes_the_reanalysis_paths_and_stage_d_needs_the_stage_c_ledger(
    assets: Assets, world: World, short_period: None
) -> None:
    plan = assets.plan
    target = assets.approved / "stage-b-ledger.json"
    digest = runner.freeze_ledger(
        stage_b_plan(assets.approved, ledger_path=target),
        repo_root=assets.repo,
        readers=Reads(world).readers(),
    )
    stage_b, stage_c = json.loads(target.read_bytes()), json.loads(plan.ledger_path.read_bytes())
    assert sorted(stage_b["paths"]) == sorted((ERA5, MERRA2))
    assert all(stage_b["paths"][p] == stage_c["paths"][p] for p in (ERA5, MERRA2))
    # The two-path ledger parses, but it is not one a Stage D run starts under.
    other = dataclasses.replace(plan, ledger_path=target, ledger_sha256=digest)
    with pytest.raises(ValueError, match="the OISST support is frozen at the Stage C gate"):
        runner.verify_inputs(other, assets.repo)


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"oisst": ("oisst-20240101", "oisst-20240101")}, "names an OISST record more than once"),
        ({"oisst": ("roni",)}, "is not a OISST daily file"),
        ({"oisst": ("missing",)}, "cannot read record"),
        ({"oisst": ("oisst-19820101",)}, "OISST files cover 1 days"),
        ({"oisst": ("oisst-shares-a-file",)}, "an OISST record names a file another input names"),
        ({"ledger_version": " "}, "ledger_version must be a non-empty string"),
    ],
)
def test_stage_c_stops_before_any_oisst_day_is_read(
    assets: Assets, tmp_path: Path, short_period: None, changes: dict[str, Any], message: str
) -> None:
    static = assets.approved / "assets" / "era5-static.grib"
    shared = _record("oisst-shares-a-file", runner.OISST_DAY, static, static.read_bytes())
    data = records.canonical_payload(records.record_to_dict(shared)) + b"\n"
    (assets.plan.records_dir / "oisst-shares-a-file.json").write_bytes(data)
    plan = stage_c_plan(
        assets.approved,
        ledger_path=assets.approved / "new-c.json",
        **{"oisst": assets.plan.oisst, **changes},
    )
    with pytest.raises(ValueError, match=message):
        runner.freeze_stage_c_ledger(plan, repo_root=assets.repo, readers=REFUSE)
    assert not plan.ledger_path.exists()


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"records_dir": Path("missing")}, "records_dir must be an existing directory"),
        ({"ledger_path": Path("ledger.json")}, "not under the approved retention location"),
        ({"ledger_path": Path("missing/ledger.json")}, "the ledger's directory must be an exist"),
        ({"ledger_version": " "}, "ledger_version must be a non-empty string"),
        ({"ledger_date": "2026-10-5"}, "ledger_date must be a YYYY-MM-DD date"),
        ({"era5_invariants": "roni"}, "is not a ERA5 invariant-field file"),
        ({"era5_invariants": "era5-invariants-derived"}, "derived artifact"),
        ({"merra2_constants": "merra2-198201"}, "is not a MERRA-2 constants file"),
        ({"merra2_constants": "missing"}, "cannot read record"),
        ({"merra2_constants": "merra2-constants-same-file"}, "name the same file"),
    ],
)
def test_stage_b_stops_before_any_static_field_is_read(
    assets: Assets, tmp_path: Path, changes: dict[str, Any], message: str
) -> None:
    where = {"records_dir": assets.approved, "ledger_path": tmp_path}
    moved = {k: where[k] / v if k in where else v for k, v in changes.items()}
    plan = stage_b_plan(assets.approved, **{"ledger_path": assets.approved / "new.json", **moved})
    with pytest.raises(ValueError, match=message):
        runner.freeze_ledger(plan, repo_root=assets.repo, readers=REFUSE)
    assert not plan.ledger_path.exists()


def _named(rec: records.AssetRecord, filename: str) -> records.AssetRecord:
    return dataclasses.replace(rec, filename=filename)


def _memory_records(
    files: Path, days: Iterable[date] = tuple(DAYS), months: Iterable[Month] = tuple(MONTHS)
) -> dict[str, records.AssetRecord]:
    """Verified records of files that need not exist (fake readers open nothing)."""
    return {
        record_id: _record(record_id, kind, files / name, name.encode())
        for record_id, kind, name in _inputs(files, days, months)
    }


def test_oisst_inputs_need_one_final_file_per_study_day(tmp_path: Path) -> None:
    every = [rec for rid, rec in _memory_records(tmp_path).items() if rid.startswith("oisst-")]
    ordered = runner._oisst_inputs(reversed(every))
    assert [day for day, _ in ordered] == DAYS
    base = every[0]
    cases = [
        ("oisst-avhrr-v02r01.19820101_preliminary.nc", "is not a final file"),
        ("oisst-avhrr-v02r01.19820101.nc.gz", "is not a final file"),
        ("oisst-avhrr-v2.19820101.nc", "is not a final file"),
        ("oisst-avhrr-v02r01.19820230.nc", "names no calendar day"),
        ("oisst-avhrr-v02r01.19811231.nc", "cover 15707 days"),
        ("oisst-avhrr-v02r01.19820101.nc", "1982-01-01 has more than one input file"),
    ]
    for name, message in cases:
        with pytest.raises(ValueError, match=message):
            runner._oisst_inputs([*every, _named(base, name)])
    with pytest.raises(ValueError, match="cover 15705 days"):
        runner._oisst_inputs(every[1:])


def test_merra2_inputs_follow_the_streams_of_the_asset_rule(tmp_path: Path) -> None:
    recs = _memory_records(tmp_path)
    every = [rec for rid, rec in recs.items() if re.fullmatch("merra2-[0-9]{6}", rid)]
    assert [m for m, _ in runner._merra2_inputs(reversed(every))] == MONTHS
    base = every[0]

    def granule(month: Month, stream: str) -> records.AssetRecord:
        return _named(base, f"MERRA2_{stream}.instM_3d_asm_Np.{month[0]}{month[1]:02d}.nc4")

    expected = {(1982, 1): "100", (1991, 12): "100", (1992, 1): "200", (2000, 12): "200"}
    expected |= {(2001, 1): "300", (2010, 12): "300", (2011, 1): "400", (2024, 12): "400"}
    expected |= {(2019, 4): "401", (2020, 9): "401", (2021, 6): "401", (2021, 9): "401"}
    expected |= {(2019, 3): "400", (2019, 5): "400", (2021, 5): "400", (2021, 10): "400"}
    assert {m: runner.merra2_stream(m) for m in expected} == expected
    assert all(runner.merra2_stream(m) == manifest_stream(m) for m in MONTHS)
    cases = [
        (_named(base, "MERRA2_100.instM_3d_asm_Np.198201.nc"), "is not a granule"),
        (_named(base, "MERRA2_100.tavgM_2d_slv_Nx.198201.nc4"), "is not a granule"),
        (granule((1995, 1), "100"), "the stream of \\(1995, 1\\) is 200"),
        (granule((2019, 4), "400"), "the stream of \\(2019, 4\\) is 401"),
        (granule((2019, 5), "401"), "the stream of \\(2019, 5\\) is 400"),
        (granule((2025, 1), "400"), "is none \\(not a study month\\)"),
        (granule((1982, 13), "100"), "is none"),
        (granule((1982, 1), "100"), "\\(1982, 1\\) has more than one input granule"),
    ]
    for extra, message in cases:
        with pytest.raises(ValueError, match=message):
            runner._merra2_inputs([*every, extra])
    with pytest.raises(ValueError, match="cover 515 months"):
        runner._merra2_inputs(every[:-1])


def test_an_oisst_file_must_hold_the_day_it_is_named_for(world: World, tmp_path: Path) -> None:
    path = tmp_path / oisst_name(date(1982, 1, 1))
    readers = Reads(world).readers()
    assert runner._oisst_day(readers, date(1982, 1, 1), path).day == date(1982, 1, 1)
    with pytest.raises(ValueError, match="holds 1982-01-01, not the day it is named for"):
        runner._oisst_day(readers, date(1982, 1, 2), path)


def _write_oisst(path: Path, days_since_1978: float) -> Path:
    """A minimal OISST v2.1-shaped daily file: one time step on a 2 x 3 grid."""
    with netCDF4.Dataset(path, "w") as ds:
        for name, size in (("time", 1), ("zlev", 1), ("lat", 2), ("lon", 3)):
            ds.createDimension(name, size)
        time = ds.createVariable("time", "f4", ("time",))
        time.units = "days since 1978-01-01 12:00:00"
        time[:] = [days_since_1978]
        coordinates = (("lat", [-0.125, 0.125]), ("lon", [0.125, 0.375, 0.625]), ("zlev", [0.0]))
        for name, values in coordinates:
            ds.createVariable(name, "f4", (name,))[:] = values
        for name in ("sst", "err", "ice"):
            var = ds.createVariable(name, "f4", ("time", "zlev", "lat", "lon"), fill_value=-999.0)
            var[:] = np.full((1, 1, 2, 3), 0.25 if name == "err" else 20.0)
    return path


def test_the_bound_readers_are_the_defaults_and_read_a_real_file(tmp_path: Path) -> None:
    readers = runner.DEFAULT_READERS
    assert (readers.oisst_day, readers.era5_winds, readers.era5_invariants) == (
        read_oisst_day,
        iter_era5_winds,
        read_era5_invariants,
    )
    assert (readers.merra2_month, readers.merra2_constants, readers.roni_table) == (
        read_merra2_month,
        read_merra2_constants,
        read_roni,
    )
    defaults = inspect.signature(runner.run_stage_d).parameters
    assert defaults["readers"].default is readers
    assert defaults["bootstrap_replicates"].default == config.BOOTSTRAP_REPLICATES == 10_000
    assert defaults["permutation_replicates"].default == config.PERMUTATION_REPLICATES
    assert defaults["repo_root"].default == runner.REPO_ROOT == Path(__file__).resolve().parents[1]
    path = _write_oisst(tmp_path / oisst_name(date(1982, 1, 1)), 1461.0)
    assert runner._oisst_day(readers, date(1982, 1, 1), path).day == date(1982, 1, 1)
    misdated = _write_oisst(tmp_path / oisst_name(date(1982, 1, 2)), 1461.0)
    with pytest.raises(ValueError, match="holds 1982-01-01"):
        runner._oisst_day(readers, date(1982, 1, 2), misdated)


# --- Whole runs from verified inputs ---------------------------------------------------------


def memory_ledger(approved: Path) -> bytes:
    """The Stage C ledger of the world's static fields, OISST days, and the memory records."""
    recs = _memory_records(approved / "assets")
    world = World()
    parts = [pipeline.reanalysis_static(path, World.statics(path)) for path in (ERA5, MERRA2)]
    parts.append(pipeline.oisst_static(lambda: map(world.oisst_day, DAYS)))
    sources = {ERA5: recs["era5-invariants"], MERRA2: recs["merra2-constants"]}
    days = [(day, recs[f"oisst-{day:%Y%m%d}"]) for day in DAYS]
    document = ledger.ledger_document(LEDGER_VERSION, LEDGER_DATE, parts, sources, days)
    return ledger.ledger_bytes(document)


@pytest.fixture(scope="module")
def full(tmp_path_factory: pytest.TempPathFactory, world: World) -> Assets:
    """An approved location with the RONI file and ledger; the inputs live in memory."""
    root = tmp_path_factory.mktemp("stage-d-full")
    approved, repo = root / "approved", root / "repo"
    (approved / "assets").mkdir(parents=True)
    repo.mkdir()
    (approved / "assets" / "roni.txt").write_text(world.roni_text(), encoding="utf-8")
    (approved / "ledger.json").write_bytes(memory_ledger(approved))
    return Assets(approved, repo, build_plan_fields(approved))


def build_plan_fields(approved: Path) -> runner.StageDPlan:
    """Build a Stage D plan under ``approved`` from the in-memory records."""
    recs = _memory_records(approved / "assets")
    ids = list(recs)
    return runner.StageDPlan(
        approved_root=approved,
        records_dir=approved / "records",
        work_dir=approved / "work",
        output_dir=approved / "out",
        ledger_path=approved / "ledger.json",
        ledger_version=LEDGER_VERSION,
        ledger_sha256=hashlib.sha256((approved / "ledger.json").read_bytes()).hexdigest(),
        source_sha256=runner.source_digest(),
        roni=ids[0],
        era5_invariants=ids[1],
        merra2_constants=ids[2],
        era5_winds=tuple(ids[3:5]),
        merra2_winds=tuple(ids[5 : 5 + len(MONTHS)]),
        oisst=tuple(ids[5 + len(MONTHS) :]),
    )


def memory_inputs(approved: Path) -> runner.VerifiedInputs:
    recs = _memory_records(approved / "assets")
    return runner.VerifiedInputs(
        roni=recs["roni"],
        era5_invariants=recs["era5-invariants"],
        merra2_constants=recs["merra2-constants"],
        era5_winds=tuple(recs[name.removesuffix(".grib")] for name in ERA5_FILES),
        merra2_winds=tuple((m, recs[f"merra2-{m[0]}{m[1]:02d}"]) for m in MONTHS),
        oisst=tuple((d, recs[f"oisst-{d:%Y%m%d}"]) for d in DAYS),
        ledger=ledger.parse_ledger((approved / "ledger.json").read_bytes()),
    )


def full_run(full: Assets, name: str, readers: runner.Readers) -> tuple[Any, Any]:
    """A run of the full study period, with its own records, output, and work directories."""
    base = full.approved / name
    (base / "records").mkdir(parents=True)
    (base / "out").mkdir()
    plan = dataclasses.replace(
        full.plan, records_dir=base / "records", output_dir=base / "out", work_dir=base / "work"
    )
    return runner._identify(plan, full.repo, readers, memory_inputs(full.approved), B, P)


@pytest.fixture(scope="module")
def reference(world: World) -> pipeline.PipelineResult:
    return pipeline.run_pipeline(**world.inputs())


@dataclasses.dataclass(frozen=True)
class Resumed:
    """What a resumed Stage D run did: the run, its reads, and its outcome."""

    run: Any
    roni: Any
    left: list[str]
    reads: Reads
    outcome: runner.StageDOutcome


@pytest.fixture(scope="module")
def resumed(full: Assets, world: World) -> Resumed:
    """A run interrupted at ``INTERRUPTED_AT``, then run again to completion."""
    run, roni = full_run(full, "resumed", Reads(world, interrupt=INTERRUPTED_AT).readers())
    with pytest.raises(Interrupted):
        runner._execute(run, roni)
    left = sorted(entry.name for entry in run.plan.work_dir.iterdir())
    reads = Reads(world)
    run = dataclasses.replace(run, readers=reads.readers())
    outcome = runner._execute(run, roni)
    return Resumed(run, roni, left, reads, outcome)


def _stem(month: Month) -> str:
    return f"{month[0]:04d}-{month[1]:02d}"


def test_an_interrupted_run_leaves_a_verified_record_of_every_finished_month(
    resumed: Resumed,
) -> None:
    assert resumed.left == [f"{_stem(m)}.json" for m in MONTHS if m < INTERRUPTED_AT]


def test_the_resumed_run_starts_at_the_first_month_without_a_verified_record(
    resumed: Resumed,
) -> None:
    pending = [m for m in MONTHS if m >= INTERRUPTED_AT]
    assert resumed.reads.merra2 == pending
    first = date(*INTERRUPTED_AT, 1)
    # OISST pass 1 reads every day for the static water set; pass 2 only the pending days.
    assert resumed.reads.oisst == DAYS + [d for d in DAYS if d >= first]


def test_a_resumed_run_gives_exactly_the_run_pipeline_results(
    resumed: Resumed, reference: pipeline.PipelineResult
) -> None:
    expected = reference.to_records()
    assert resumed.outcome.result.to_records() == expected
    results = resumed.outcome.outputs[-1]
    assert results.read_bytes() == runner._canonical(expected)
    assert json.loads(results.read_bytes())["run"][0]["ledger_version"] == LEDGER_VERSION


def test_the_run_record_lists_the_identity_and_every_output_hash(
    resumed: Resumed, prepared: Prepared
) -> None:
    run_record = resumed.outcome.run_record
    assert stat.S_IMODE(run_record.stat().st_mode) == 0o400
    summary = json.loads(run_record.read_bytes())
    identity = {key: summary[key] for key in resumed.run.identity}
    assert identity == resumed.run.identity
    assert identity["configuration_digest"] == config.configuration_digest()
    assert (identity["bootstrap_replicates"], identity["permutation_replicates"]) == (B, P)
    plan = resumed.run.plan
    assert identity["inputs"]["oisst"] == list(plan.oisst)
    assert identity["inputs"]["merra2_winds"] == list(plan.merra2_winds)
    # R5 Stage D runs the frozen code at the bound revision: the record names that code
    # file by file, the environment lock, and the library versions it ran under.
    assert identity["source_sha256"] == _expected_sources()
    lock = (ROOT / "environment" / "osx-arm64-explicit.lock").read_bytes()
    assert identity["environment_lock_sha256"] == hashlib.sha256(lock).hexdigest()
    assert identity["environment"] == _expected_environment()
    assert identity["input_sha256"] == _expected_input_sha256(resumed.run.inputs)
    assert summary["identity_sha256"] == records.payload_sha256(identity)
    run_id = summary["identity_sha256"][:16]
    assert run_record.name == f"h01-{run_id}-run-record.json"
    # The same world: the static support of every path, the frozen ones as frozen.
    assert summary["static_support_sha256"] == prepared.support_sha256
    assert list(prepared.support_sha256) == list(pipeline.PATHS)
    frozen = resumed.run.inputs.ledger.support_sha256
    assert {path: prepared.support_sha256[path] for path in frozen} == frozen
    names = [f"basin-months-{path.replace('/', '-')}" for path in pipeline.PATHS]
    assert [o["file"] for o in summary["outputs"]] == [
        *(f"h01-{run_id}-{name}.json" for name in names),
        f"h01-{run_id}-results.json",
    ]
    assert [o["record_id"] for o in summary["outputs"]] == [
        *(f"h01-{run_id}-{name}" for name in names),
        None,
    ]
    for listed, path in zip(summary["outputs"], resumed.outcome.outputs):
        data = path.read_bytes()
        assert path.parent == plan.output_dir and path.name == listed["file"]
        assert (listed["sha256"], listed["byte_size"]) == (
            hashlib.sha256(data).hexdigest(),
            len(data),
        )


def _expected_sources() -> dict[str, str]:
    """SHA-256 of every module a run executes, hashed here file by file."""
    names = ["scripts/__init__.py", "scripts/_config.py", "scripts/_logging.py"]
    names += [f"scripts/h01/{path.name}" for path in (ROOT / "scripts" / "h01").glob("*.py")]
    return {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in sorted(names)}


def _expected_environment() -> dict[str, str]:
    """The interpreter, each library's installed version, and each native library's own."""
    packages = {"numpy": "numpy", "scipy": "scipy", "shapely": "shapely", "netCDF4": "netCDF4"}
    return {
        "python": ".".join(str(part) for part in sys.version_info[:3]),
        **{key: metadata.version(name) for key, name in packages.items()},
        "geos": shapely.geos_version_string,
        "libnetcdf": netCDF4.__netcdf4libversion__,
        "hdf5": netCDF4.__hdf5libversion__,
        "eccodes-python": metadata.version("eccodes"),
        "eccodes": eccodes.codes_get_api_version(),
    }


def _expected_input_sha256(inputs: runner.VerifiedInputs) -> str:
    hashes = {
        field: [rec.asset_sha256 for rec in recs]
        for field, recs in (
            ("oisst", [rec for _, rec in inputs.oisst]),
            ("era5_winds", list(inputs.era5_winds)),
            ("era5_invariants", [inputs.era5_invariants]),
            ("merra2_winds", [rec for _, rec in inputs.merra2_winds]),
            ("merra2_constants", [inputs.merra2_constants]),
            ("roni", [inputs.roni]),
        )
    }
    return records.payload_sha256(hashes)


def test_the_run_identity_binds_the_code_the_environment_and_the_input_files(
    full: Assets, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    inputs = memory_inputs(full.approved)
    identity = runner.run_identity(LEDGER_VERSION, "0" * 64, inputs, B, P)
    assert identity["source_sha256"] == runner.source_sha256() == _expected_sources()
    assert {"scripts/h01/runner.py", "scripts/h01/transforms.py"} <= set(_expected_sources())
    assert identity["environment"] == runner.environment_versions() == _expected_environment()
    assert identity["input_sha256"] == _expected_input_sha256(inputs)
    # Each part changes the identity, and with it every output name and work/ header.
    copy = tmp_path / "copy"
    for name in _expected_sources():
        (copy / name).parent.mkdir(parents=True, exist_ok=True)
        (copy / name).write_bytes((ROOT / name).read_bytes())
    assert runner.source_sha256(copy) == identity["source_sha256"]
    with (copy / "scripts" / "h01" / "transforms.py").open("a", encoding="utf-8") as handle:
        handle.write("# a code change\n")
    changed_code = runner.source_sha256(copy)
    assert {k for k in changed_code if changed_code[k] != _expected_sources()[k]} == {
        "scripts/h01/transforms.py"
    }
    with pytest.raises(ValueError, match="no H01 source file under"):
        runner.source_sha256(tmp_path / "empty")
    other_lock = tmp_path / "other.lock"  # an absolute path replaces the repository's
    other_lock.write_text("@EXPLICIT\n", encoding="utf-8")
    versions = {**runner.environment_versions(), "geos": "0.0.0"}
    changes: list[tuple[str, str, object]] = [
        ("source_sha256", "source_sha256", lambda: changed_code),
        ("environment_lock_sha256", "ENVIRONMENT_LOCK", other_lock),
        ("environment", "environment_versions", lambda: versions),
    ]
    for key, name, value in changes:
        with monkeypatch.context() as patch:
            patch.setattr(runner, name, value)
            other = runner.run_identity(LEDGER_VERSION, "0" * 64, inputs, B, P)
        assert {k for k, value in identity.items() if other[k] != value} == {key}
    first = inputs.oisst[0][1]
    redownloaded = dataclasses.replace(
        inputs,
        oisst=((DAYS[0], dataclasses.replace(first, asset_sha256="f" * 64)), *inputs.oisst[1:]),
    )
    other = runner.run_identity(LEDGER_VERSION, "0" * 64, redownloaded, B, P)
    assert {k for k, value in identity.items() if other[k] != value} == {"input_sha256"}


def test_a_run_never_resumes_under_other_code(
    full: Assets, world: World, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Section 4 resume and R5 Stage D: a ``work/`` month of other code is a stop.

    A run is interrupted, a source file then changes (a fix in a reader or a
    transform, say), and the run is started again: the identity differs, so the
    finished months belong to another run and nothing is mixed into one record.
    """
    run, roni = full_run(full, "recoded", Reads(world, interrupt=(1982, 3)).readers())
    with pytest.raises(Interrupted):
        runner._execute(run, roni)
    assert sorted(p.name for p in run.plan.work_dir.iterdir()) == ["1982-01.json", "1982-02.json"]
    sources = runner.source_sha256()
    fixed = {**sources, "scripts/h01/transforms.py": hashlib.sha256(b"fixed").hexdigest()}
    monkeypatch.setattr(runner, "source_sha256", lambda: fixed)
    # A changed code bound at a new gate is the only way past the start-time check.
    rebound = dataclasses.replace(run.plan, source_sha256=records.payload_sha256(fixed))
    again, _ = runner._identify(rebound, full.repo, Reads(world).readers(), run.inputs, B, P)
    assert again.identity_sha256 != run.identity_sha256
    with pytest.raises(ValueError, match=r"1982-01\.json belongs to another run or month"):
        runner._execute(again, roni)
    assert not again.output("run-record").exists() and not run.output("run-record").exists()


def test_static_support_digests_are_per_path(prepared: Prepared) -> None:
    static = prepared.static
    digests = ledger.support_digests(static)
    assert digests == prepared.support_sha256
    weights = {path: dict(static.weights[path]) for path in pipeline.PATHS}
    key = next(iter(weights[ERA5]))
    basin = weights[ERA5][key]
    weights[ERA5][key] = dataclasses.replace(basin, weights_m2=basin.weights_m2 * (1 + 1e-12))
    changed = ledger.support_digests(dataclasses.replace(static, weights=weights))
    assert changed[ERA5] != digests[ERA5]
    assert {p: changed[p] for p in (OISST, MERRA2)} == {p: digests[p] for p in (OISST, MERRA2)}


def test_each_paths_basin_months_are_an_output_with_a_derived_record(
    resumed: Resumed, reference: pipeline.PipelineResult
) -> None:
    plan = resumed.run.plan
    transforms = dict(zip(pipeline.PATHS, ("H01-T-OISST-D2M-v1", *["H01-T-SHEAR-v1"] * 2)))
    parents = {
        OISST: plan.oisst,
        ERA5: (*plan.era5_winds, plan.era5_invariants),
        MERRA2: (*plan.merra2_winds, plan.merra2_constants),
    }
    sources = {OISST: "OISST daily file", ERA5: "ERA5 monthly-mean", MERRA2: "MERRA-2 monthly"}
    for path, output in zip(pipeline.PATHS, resumed.outcome.outputs):
        rec = records.read_record(plan.records_dir / f"{output.stem}.json")
        data = output.read_bytes()
        assert (rec.filename, rec.retention_path) == (output.name, str(output))
        assert (rec.asset_sha256, rec.byte_size) == (hashlib.sha256(data).hexdigest(), len(data))
        assert rec.derived_from == parents[path]
        assert rec.collection_id.startswith(f"synthetic {sources[path]}")
        assert (rec.transform_id, rec.ledger_version) == (transforms[path], LEDGER_VERSION)
        assert rec.disposition == "unresolved" and rec.verified_by is None
        parsed = json.loads(data)
        assert parsed["path"] == path
        own = [pipeline.plain_record(m) for m in reference.support_months if m.path == path]
        assert parsed["support_months"] == own


def test_work_is_deleted_once_the_basin_months_are_recorded(resumed: Resumed) -> None:
    assert not resumed.run.plan.work_dir.exists()


def test_a_recorded_run_is_a_stop(resumed: Resumed) -> None:
    run = dataclasses.replace(resumed.run, readers=REFUSE)
    with pytest.raises(ValueError, match="exists: this run is recorded"):
        runner._execute(run, resumed.roni)


def _moved_coast(path: Path) -> tuple[Any, ...]:
    """The ERA5 static fields with one more land cell, read from the frozen record's file."""
    lats, lons, field, height = World.statics(ERA5)
    field = field.copy()
    field[18, 0] = 1.0
    return lats, lons, field, height


def test_static_support_other_than_the_frozen_one_is_a_stop(
    full: Assets, world: World, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Rule 7: the run stops before OISST pass 1 unless each frozen path matches its freeze."""
    pattern = r"the {} static support has SHA-256 .*, not the .* that ledger '.*' froze"
    # The frozen record's file read as other fields (a reader or decoding change).
    reads = Reads(world)
    readers = dataclasses.replace(reads.readers(), era5_invariants=_moved_coast)
    run, roni = full_run(full, "recoasted", readers)
    with pytest.raises(ValueError, match=pattern.format(ERA5)):
        runner._execute(run, roni)
    assert reads.oisst == [] and not run.plan.work_dir.exists()
    # Every weight moved by a part in 10^12 (an intersection-area change in GEOS).
    basin_weights = pipeline.basin_weights

    def nudged(*args: Any, **kwargs: Any) -> Any:
        weights = basin_weights(*args, **kwargs)
        return dataclasses.replace(weights, weights_m2=weights.weights_m2 * (1 + 1e-12))

    monkeypatch.setattr(pipeline, "basin_weights", nudged)
    reads = Reads(world)
    run, roni = full_run(full, "reweighted", reads.readers())
    with pytest.raises(ValueError, match=pattern.format(ERA5)):
        runner._execute(run, roni)
    assert reads.oisst == [] and not run.plan.work_dir.exists()
    # A MERRA-2 freeze of other fields: its digest alone differs.
    monkeypatch.setattr(pipeline, "basin_weights", basin_weights)
    frozen = memory_inputs(full.approved).ledger
    other = {**frozen.support_sha256, MERRA2: "0" * 64}
    inputs = dataclasses.replace(
        memory_inputs(full.approved), ledger=dataclasses.replace(frozen, support_sha256=other)
    )
    reads = Reads(world)
    run, roni = full_run(full, "refrozen", reads.readers())
    run = dataclasses.replace(run, inputs=inputs)
    with pytest.raises(ValueError, match=pattern.format(MERRA2)):
        runner._execute(run, roni)
    assert reads.oisst == [] and not run.plan.work_dir.exists()


def test_oisst_support_other_than_the_frozen_one_is_a_stop(full: Assets, world: World) -> None:
    """The OISST support recomputed after pass 1 must equal the ledger's before any month is read."""
    frozen = memory_inputs(full.approved).ledger
    other = {**frozen.support_sha256, OISST: "0" * 64}
    inputs = dataclasses.replace(
        memory_inputs(full.approved), ledger=dataclasses.replace(frozen, support_sha256=other)
    )
    reads = Reads(world)
    run, roni = full_run(full, "oisst-refrozen", reads.readers())
    run = dataclasses.replace(run, inputs=inputs)
    with pytest.raises(ValueError, match=r"the oisst-daily static support has SHA-256 .* froze"):
        runner._execute(run, roni)
    assert reads.oisst == DAYS and not run.plan.work_dir.exists()


def test_other_oisst_files_than_the_frozen_ones_are_a_stop(
    assets: Assets, short_period: None
) -> None:
    """Operator step 1: a complete OISST set the ledger did not freeze stops the run."""
    document = json.loads(assets.plan.ledger_path.read_bytes())
    document["paths"][OISST]["source"]["asset_sha256"] = "0" * 64
    data = ledger.ledger_bytes(document)
    target = assets.approved / "other-oisst-ledger.json"
    target.write_bytes(data)
    plan = dataclasses.replace(
        assets.plan, ledger_path=target, ledger_sha256=hashlib.sha256(data).hexdigest()
    )
    with pytest.raises(ValueError, match=r"froze the OISST support from .* new ledger version"):
        runner.verify_inputs(plan, assets.repo)


# --- Resume and the hashed basin-month outputs ----------------------------------------------


@dataclasses.dataclass(frozen=True)
class Prepared:
    """A prepared Stage D run: its support, header, and template file."""

    run: Any
    static: pipeline.StaticSupport
    support_sha256: dict[str, str]
    header: dict[str, Any]
    template: Path
    rows: dict[tuple[Any, ...], dict[str, object]]


def _keyed(rows: Iterable[pipeline.SupportMonth]) -> dict[tuple[Any, ...], dict[str, object]]:
    """Plain basin-month records by path, basin, variant, area model, and month."""
    keyed = {}
    for row in rows:
        key = (row.path, row.basin_id, row.crosswalk_variant, row.area_model, row.month)
        keyed[key] = pipeline.plain_record(row)
    return keyed


@pytest.fixture(scope="module")
def prepared(full: Assets, world: World) -> Prepared:
    """A run's static support, and a ``work/`` template with every month verified."""
    run, _ = full_run(full, "prepared", Reads(world).readers())
    static = runner._static(run)
    support_sha256 = ledger.support_digests(static)
    header = {"identity_sha256": run.identity_sha256, "static_support_sha256": support_sha256}
    rows = runner._months_from_work(run, static, header)
    return Prepared(run, static, support_sha256, header, run.plan.work_dir, _keyed(rows))


def _scenario(prepared: Prepared, name: str, readers: runner.Readers = REFUSE) -> Any:
    base = prepared.run.plan.approved_root / name
    (base / "records").mkdir(parents=True)
    (base / "out").mkdir()
    plan = dataclasses.replace(
        prepared.run.plan,
        records_dir=base / "records",
        output_dir=base / "out",
        work_dir=base / "work",
    )
    return dataclasses.replace(prepared.run, plan=plan, readers=readers)


def _link_work(prepared: Prepared, run: Any, months: Iterable[Month]) -> None:
    """Hard-link template months into a run's ``work/`` (the runner never edits a file)."""
    run.plan.work_dir.mkdir(exist_ok=True)
    for month in months:
        name = f"{_stem(month)}.json"
        target = run.plan.work_dir / name
        if not target.exists():
            os.link(prepared.template / name, target)


def test_work_months_round_trip_exactly(prepared: Prepared) -> None:
    assert len(prepared.rows) == len(MONTHS) * 3 * len(BASINS) * len(pipeline.WEIGHT_SETS)
    assert any(value is None for row in prepared.rows.values() for _, value in row["means"])
    rebuilt = [runner.support_month_from_record(row) for row in prepared.rows.values()]
    assert _keyed(rebuilt) == prepared.rows


def test_a_fully_verified_work_dir_reads_no_provider_file(prepared: Prepared) -> None:
    run = _scenario(prepared, "verified")
    _link_work(prepared, run, MONTHS)
    rows = runner._months_from_work(run, prepared.static, prepared.header)
    assert _keyed(rows) == prepared.rows


def test_work_records_that_cannot_be_trusted_are_a_stop(prepared: Prepared) -> None:
    run = _scenario(prepared, "untrusted")
    work = run.plan.work_dir
    _link_work(prepared, run, MONTHS[:5])
    damaged = work / f"{_stem(MONTHS[2])}.json"
    content = damaged.read_bytes()
    damaged.unlink()  # a new file: the template stays intact
    damaged.write_bytes(content.replace(b'"supported":', b'"supported" :', 1))
    with pytest.raises(ValueError, match="does not match its SHA-256; a mismatch is a stop"):
        runner._months_from_work(run, prepared.static, prepared.header)
    damaged.unlink()
    _link_work(prepared, run, [*MONTHS[:5], MONTHS[8]])
    with pytest.raises(ValueError, match=r"holds \['1982-09.json'\] after the first month"):
        runner._months_from_work(run, prepared.static, prepared.header)
    other = {**prepared.header, "identity_sha256": "0" * 64}
    month_rows = [
        runner.support_month_from_record(row)
        for key, row in prepared.rows.items()
        if key[-1] == MONTHS[0]
    ]
    runner._write_work_month(work, MONTHS[0], other, month_rows)
    with pytest.raises(ValueError, match="belongs to another run or month"):
        runner._months_from_work(run, prepared.static, prepared.header)


def test_work_holding_a_file_the_runner_did_not_write_is_not_deleted(tmp_path: Path) -> None:
    work = tmp_path / "work"
    work.mkdir()
    for name in ("1982-01.json", ".h01-abc.tmp", "notes.txt"):
        (work / name).write_text("x")
    with pytest.raises(ValueError, match=r"holds \['notes.txt'\], which the runner did not write"):
        runner._remove_work(work)
    assert len(list(work.iterdir())) == 3
    (work / "notes.txt").unlink()
    runner._remove_work(work)
    assert not work.exists()
    runner._remove_work(work)  # nothing left to delete


def _record_files(run: Any) -> dict[str, Path]:
    return {
        path: run.plan.records_dir / f"{run.name(runner._months_name(path))}.json"
        for path in pipeline.PATHS
    }


def test_recorded_basin_month_outputs_are_reused_and_checked(prepared: Prepared) -> None:
    run = _scenario(prepared, "outputs")
    _link_work(prepared, run, MONTHS)
    rows = runner._basin_months(run, prepared.static, prepared.support_sha256)
    assert _keyed(rows) == prepared.rows and not run.plan.work_dir.exists()
    record_files = _record_files(run)
    written = {path: records.read_record(file) for path, file in record_files.items()}
    # Every path recorded (an interruption after the records): read back, nothing computed.
    again = runner._basin_months(run, prepared.static, prepared.support_sha256)
    assert _keyed(again) == prepared.rows
    with pytest.raises(ValueError, match="belongs to another static support or path"):
        runner._basin_months(run, prepared.static, {**prepared.support_sha256, OISST: "f" * 64})
    # Only the OISST record survives an interruption: it is checked, the others written.
    for path in (ERA5, MERRA2):
        record_files[path].unlink()
    _link_work(prepared, run, MONTHS)
    rows = runner._basin_months(run, prepared.static, prepared.support_sha256)
    assert _keyed(rows) == prepared.rows
    assert {path: records.read_record(file) for path, file in record_files.items()} == written
    # An output that no longer matches its record is a stop.
    oisst = run.output(runner._months_name(OISST))
    content = oisst.read_bytes()
    oisst.unlink()
    oisst.write_bytes(content.replace(b'"coverage":', b'"coverage" :', 1))
    with pytest.raises(ValueError, match=r"does not match record .*; a mismatch is a stop"):
        runner._basin_months(run, prepared.static, prepared.support_sha256)


def test_a_recorded_output_must_equal_the_recomputed_one(prepared: Prepared, full: Assets) -> None:
    run = _scenario(prepared, "rerecorded")
    _link_work(prepared, run, MONTHS)
    runner._basin_months(run, prepared.static, prepared.support_sha256)
    record_files = _record_files(run)
    rec = records.read_record(record_files[OISST])
    oisst = run.output(runner._months_name(OISST))
    tampered = oisst.read_bytes().replace(b'"supported":true', b'"supported":false', 1)
    oisst.unlink()
    oisst.write_bytes(tampered)
    for file in record_files.values():
        file.unlink()
    records.write_record(
        dataclasses.replace(
            rec, asset_sha256=hashlib.sha256(tampered).hexdigest(), byte_size=len(tampered)
        ),
        run.plan.records_dir,
        full.repo,
        approved_root=full.approved,
    )
    _link_work(prepared, run, MONTHS)
    with pytest.raises(ValueError, match="is recorded with other basin-month records"):
        runner._basin_months(run, prepared.static, prepared.support_sha256)


# --- Atomic writes, the plan file, and the command line -------------------------------------


def test_atomic_writes_replace_or_refuse_and_leave_no_temporary(tmp_path: Path) -> None:
    target = tmp_path / "out.json"
    runner.replace_atomically(target, b"first\n")
    runner.replace_atomically(target, b"second\n")
    assert target.read_bytes() == b"second\n"
    assert stat.S_IMODE(target.stat().st_mode) == 0o400
    once = tmp_path / "once.json"
    runner.write_once(once, b"one\n")
    with pytest.raises(ValueError, match="already exists and is written once"):
        runner.write_once(once, b"two\n")
    assert once.read_bytes() == b"one\n"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["once.json", "out.json"]
    with pytest.raises(ValueError, match="Out of range float values"):
        runner._canonical({"value": float("nan")})


def _plan_json(plan: runner.StageDPlan) -> dict[str, object]:
    data: dict[str, object] = {}
    for f in dataclasses.fields(plan):
        value = getattr(plan, f.name)
        data[f.name] = list(value) if isinstance(value, tuple) else str(value)
    return data


def test_a_plan_file_names_exactly_the_plan_fields(assets: Assets) -> None:
    data = _plan_json(assets.plan)
    assert runner.plan_from_json(json.dumps(data)) == assets.plan
    cases: list[tuple[object, str]] = [
        ([data], "exactly the fields"),
        ({k: v for k, v in data.items() if k != "roni"}, "exactly the fields"),
        ({**data, "extra": "x"}, "exactly the fields"),
        ({**data, "oisst": "oisst-19820101"}, "'oisst' must be a list of non-empty strings"),
        ({**data, "oisst": ["oisst-19820101", 7]}, "'oisst' must be a list"),
        ({**data, "roni": ["roni"]}, "'roni' must be a non-empty string"),
        ({**data, "ledger_path": ""}, "'ledger_path' must be a non-empty string"),
    ]
    for value, message in cases:
        with pytest.raises(ValueError, match=message):
            runner.plan_from_json(json.dumps(value))
    with pytest.raises(ValueError, match="Expecting property name"):
        runner.plan_from_json("{not json")
    stage_b = stage_b_plan(assets.approved)
    assert runner.stage_b_plan_from_json(json.dumps(_plan_json(stage_b))) == stage_b
    stage_c = stage_c_plan(assets.approved, assets.plan.oisst)
    assert runner.stage_c_plan_from_json(json.dumps(_plan_json(stage_c))) == stage_c
    with pytest.raises(ValueError, match="a StageCPlan is a JSON object with exactly the fields"):
        runner.stage_c_plan_from_json(json.dumps(_plan_json(stage_b)))
    with pytest.raises(ValueError, match="a StageBPlan is a JSON object with exactly the fields"):
        runner.stage_b_plan_from_json(json.dumps(data))
    with pytest.raises(ValueError, match="a StageDPlan is a JSON object with exactly the fields"):
        runner.plan_from_json(json.dumps(_plan_json(stage_b)))


def test_the_command_line_reads_the_plan_and_runs_stage_d(
    assets: Assets, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    plan_file = tmp_path / "plan.json"
    plan_file.write_text(json.dumps(_plan_json(assets.plan)), encoding="utf-8")
    seen: list[runner.StageDPlan] = []

    def fake_run(plan: runner.StageDPlan) -> runner.StageDOutcome:
        seen.append(plan)
        return runner.StageDOutcome(None, tmp_path / "run-record.json", ())  # type: ignore[arg-type]

    monkeypatch.setattr(runner, "run_stage_d", fake_run)
    monkeypatch.setattr(runner, "freeze_ledger", _refuse)
    assert runner.main([str(plan_file)]) == 0
    assert seen == [assets.plan]


def test_the_command_line_freezes_the_stage_b_ledger(
    assets: Assets, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    plan = stage_b_plan(assets.approved)
    plan_file = tmp_path / "stage-b.json"
    plan_file.write_text(json.dumps(_plan_json(plan)), encoding="utf-8")
    seen: list[runner.StageBPlan] = []

    def fake_freeze(stage_b: runner.StageBPlan) -> str:
        seen.append(stage_b)
        return "0" * 64

    monkeypatch.setattr(runner, "freeze_ledger", fake_freeze)
    monkeypatch.setattr(runner, "run_stage_d", _refuse)
    assert runner.main(["--stage-b", str(plan_file)]) == 0
    assert seen == [plan]


def test_the_command_line_freezes_the_stage_c_ledger(
    assets: Assets, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    plan = stage_c_plan(assets.approved, assets.plan.oisst)
    plan_file = tmp_path / "stage-c.json"
    plan_file.write_text(json.dumps(_plan_json(plan)), encoding="utf-8")
    seen: list[runner.StageCPlan] = []

    def fake_freeze(stage_c: runner.StageCPlan) -> str:
        seen.append(stage_c)
        return "0" * 64

    monkeypatch.setattr(runner, "freeze_stage_c_ledger", fake_freeze)
    monkeypatch.setattr(runner, "freeze_ledger", _refuse)
    monkeypatch.setattr(runner, "run_stage_d", _refuse)
    assert runner.main(["--stage-c", str(plan_file)]) == 0
    assert seen == [plan]
    with pytest.raises(SystemExit):
        runner.main(["--stage-b", "--stage-c", str(plan_file)])
