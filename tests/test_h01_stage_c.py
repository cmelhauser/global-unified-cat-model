"""Stage C preparation and verification: request records, fetch lists, and the owner's fetch script.

Every test is synthetic: no request leaves this machine (a loopback server stands
in for the provider) and no credential exists.
"""

from __future__ import annotations

import http.server
import json
import os
import re
import stat
import subprocess
import threading
from collections.abc import Iterator
from dataclasses import replace
from datetime import date
from itertools import pairwise
from pathlib import Path

import numpy as np
import pytest

from scripts import h01_stage_c as stage_c
from scripts.h01 import config, ledger, pipeline, readers, records, runner

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "h01_stage_c_fetch.sh"


def test_the_oisst_days_are_every_study_day_once() -> None:
    days = stage_c.oisst_days()
    assert (days[0], days[-1]) == (date(1982, 1, 1), date(2024, 12, 31))
    assert len(days) == 15_706 == len(set(days))
    assert all((b - a).days == 1 for a, b in pairwise(days))


def test_oisst_names_and_urls_follow_the_final_file_rule() -> None:
    pattern = re.compile(config.OISST_FINAL_FILENAME_PATTERN)
    for day in (date(1982, 1, 1), date(2024, 12, 31)):
        name = stage_c.oisst_filename(day)
        match = pattern.fullmatch(name)
        assert match is not None and match.group(1) == f"{day:%Y%m%d}"
    assert stage_c.oisst_url(date(1999, 3, 7)) == (
        "https://www.ncei.noaa.gov/data/sea-surface-temperature-optimum-interpolation"
        "/v2.1/access/avhrr/199903/oisst-avhrr-v02r01.19990307.nc"
    )
    assert "_preliminary" not in stage_c.oisst_url(date(2024, 12, 31))


def test_merra2_granules_carry_the_stream_of_their_month() -> None:
    pattern = re.compile(config.MERRA2_GRANULE_FILENAME_PATTERN)
    streams = {}
    for month in pipeline.STUDY_MONTHS:
        match = pattern.fullmatch(stage_c.merra2_filename(month))
        assert match is not None
        assert (int(match.group(2)), int(match.group(3))) == month
        assert match.group(1) == runner.merra2_stream(month)
        streams[month] = match.group(1)
    assert [m for m, s in streams.items() if s == "401"] == list(config.MERRA2_REPROCESSED_MONTHS)
    assert stage_c.merra2_url((2021, 6)) == (
        "https://data.gesdisc.earthdata.nasa.gov/data/MERRA2_MONTHLY/M2IMNPASM.5.12.4"
        "/2021/MERRA2_401.instM_3d_asm_Np.202106.nc4"
    )


def test_the_era5_request_is_request_payload_1() -> None:
    payload = stage_c.era5_request()
    assert payload["dataset"] == "reanalysis-era5-pressure-levels-monthly-means"
    request = payload["request"]
    assert isinstance(request, dict)
    assert request["variable"] == ["u_component_of_wind", "v_component_of_wind"]
    assert request["pressure_level"] == ["200", "850"]
    assert request["year"][0] == "1982" and request["year"][-1] == "2024"
    assert len(request["year"]) == 43 and len(request["month"]) == 12
    assert request["time"] == ["00:00"] and request["data_format"] == "grib"
    assert "area" not in request and "grid" not in request


def test_every_request_record_is_valid_unresolved_and_unique() -> None:
    recs = stage_c.request_records()
    assert len(recs) == 15_706 + 516 + 1
    for rid, rec in recs.items():
        assert rec.record_id == rid and rid.endswith("-request-v1")
        assert rec.disposition == "unresolved" and rec.asset_sha256 is None
        assert rec.request_payload is not None
        assert rec.payload_sha256 == records.payload_sha256(rec.request_payload)
    records.validate_record(recs["oisst-19820101-request-v1"])
    records.validate_record(recs["merra2-198201-request-v1"])
    records.validate_record(recs[stage_c.ERA5_REQUEST_ID])
    # The three kinds carry their section 1 roles and DOIs.
    assert recs["oisst-20241231-request-v1"].doi == config.DOI_OISST
    assert recs["merra2-202412-request-v1"].doi == config.DOI_MERRA2_M2IMNPASM
    assert recs[stage_c.ERA5_REQUEST_ID].doi == config.DOI_ERA5_PRESSURE_LEVELS_MONTHLY
    # The bearer token is named, never recorded.
    payload = recs["merra2-198201-request-v1"].request_payload
    assert payload is not None and payload["auth"] == stage_c.MERRA2_AUTH
    assert stage_c.oisst_record_id(date(1982, 1, 1)) == "oisst-19820101"
    assert stage_c.merra2_record_id((1982, 1)) == "merra2-198201"


@pytest.fixture
def few(monkeypatch: pytest.MonkeyPatch) -> dict[str, records.AssetRecord]:
    """Two request records in place of the full set, so writing them is quick."""
    full = stage_c.request_records()
    chosen = {k: full[k] for k in ("oisst-19820101-request-v1", stage_c.ERA5_REQUEST_ID)}
    monkeypatch.setattr(stage_c, "request_records", lambda: chosen)
    return chosen


def _locations(tmp_path: Path) -> tuple[Path, Path, Path]:
    repo, retention = tmp_path / "repo", tmp_path / "retention"
    (retention / "records").mkdir(parents=True)
    repo.mkdir()
    return repo, retention, retention / "records"


def test_requests_are_written_once_and_a_rerun_is_safe(
    tmp_path: Path, few: dict[str, records.AssetRecord]
) -> None:
    repo, retention, directory = _locations(tmp_path)
    assert stage_c.write_requests(directory, repo, approved_root=retention) == (2, 0)
    path = directory / "oisst-19820101-request-v1.json"
    assert records.read_record(path) == few["oisst-19820101-request-v1"]
    assert stat.S_IMODE(path.stat().st_mode) == 0o400
    assert stage_c.write_requests(directory, repo, approved_root=retention) == (0, 2)


def test_a_changed_request_is_a_stop_not_an_overwrite(
    tmp_path: Path, few: dict[str, records.AssetRecord], monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, retention, directory = _locations(tmp_path)
    stage_c.write_requests(directory, repo, approved_root=retention)
    changed = dict(few)
    key = "oisst-19820101-request-v1"
    changed[key] = replace(few[key], collection_id="something else")
    monkeypatch.setattr(stage_c, "request_records", lambda: changed)
    with pytest.raises(ValueError, match="differs from the prepared request"):
        stage_c.write_requests(directory, repo, approved_root=retention)


def test_fetch_lists_name_every_file_under_the_assets_root() -> None:
    root = Path("/retained/assets/stage-c")
    oisst = stage_c.fetch_list("oisst", root)
    merra2 = stage_c.fetch_list("merra2", root)
    assert len(oisst) == 15_706 and len(merra2) == 516
    assert oisst[0].endswith(f" {root}/oisst/198201/oisst-avhrr-v02r01.19820101.nc")
    assert merra2[-1].endswith(f" {root}/merra2/2024/MERRA2_400.instM_3d_asm_Np.202412.nc4")
    assert all(len(line.split(" ")) == 2 for line in oisst + merra2)
    with pytest.raises(ValueError, match="kind must be one of"):
        stage_c.fetch_list("era5", root)


def test_the_command_line_writes_requests_and_prints_lists(
    tmp_path: Path,
    few: dict[str, records.AssetRecord],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    repo, retention, directory = _locations(tmp_path)
    monkeypatch.setattr(stage_c, "APPROVED_ROOT", retention)
    monkeypatch.setattr(runner, "REPO_ROOT", repo)
    assert stage_c.main(["requests"]) == 0
    assert sorted(p.name for p in directory.iterdir()) == sorted(f"{k}.json" for k in few)
    assert stage_c.main(["list", "merra2"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 516
    assert lines[0].split(" ")[1] == str(
        retention / stage_c.ASSETS / "merra2" / "1982" / "MERRA2_100.instM_3d_asm_Np.198201.nc4"
    )


# --- the owner's fetch script ---------------------------------------------------------------


SIGNATURE = b"\x89HDF\r\n\x1a\n"  # the first bytes of every NetCDF-4 file


def _body(name: str) -> bytes:
    return SIGNATURE + f"bytes of {name}".encode()


def _run(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    base = {k: v for k, v in os.environ.items() if k != "EARTH_DATA_TOKEN"}
    # file:// URLs stand in for the provider; the owner never sets these two.
    test_only = {"STAGE_C_PROTO": "=file", "STAGE_C_ALLOW": "file://"}
    return subprocess.run(
        [str(SCRIPT), *args],
        capture_output=True,
        text=True,
        env={**base, **test_only, **(env or {})},
        check=False,
    )


def _list(
    tmp_path: Path, names: list[str], bodies: dict[str, bytes] | None = None
) -> tuple[Path, Path]:
    source, target = tmp_path / "source", tmp_path / "target"
    source.mkdir()
    lines = []
    for name in names:
        (source / name).write_bytes((bodies or {}).get(name, _body(name)))
        lines.append(f"file://{source / name} {target / 'sub' / name}")
    listing = tmp_path / "list.txt"
    listing.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return listing, target


def test_the_fetch_script_retains_each_file_read_only_and_never_overwrites(tmp_path: Path) -> None:
    listing, target = _list(tmp_path, ["a.nc", "b.nc"])
    done = _run("open", str(listing), "2")
    assert done.returncode == 0, done.stderr
    for name in ("a.nc", "b.nc"):
        final = target / "sub" / name
        assert final.read_bytes() == _body(name)
        assert stat.S_IMODE(final.stat().st_mode) == 0o400
    assert not list(target.rglob("*.part"))
    # One log line per retained file: destination, then request and response UTC times.
    log = (tmp_path / "list.txt.log").read_text(encoding="utf-8").splitlines()
    assert sorted(line.split(" ")[0] for line in log) == sorted(
        str(target / "sub" / name) for name in ("a.nc", "b.nc")
    )
    for line in log:
        assert re.fullmatch(
            r"\S+ \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", line
        )
    # A second run skips retained files: a changed source would not replace them.
    (tmp_path / "source" / "a.nc").write_bytes(b"changed")
    again = _run("open", str(listing))
    assert again.returncode == 0 and "retained" not in again.stdout
    assert (target / "sub" / "a.nc").read_bytes() == _body("a.nc")


def test_a_failed_download_leaves_no_file_at_its_final_name(tmp_path: Path) -> None:
    listing, target = _list(tmp_path, ["a.nc"])
    listing.write_text(f"file://{tmp_path}/missing.nc {target}/sub/missing.nc\n", encoding="utf-8")
    done = _run("open", str(listing), "1")
    assert done.returncode != 0
    assert not (target / "sub" / "missing.nc").exists()


def test_an_empty_or_non_data_reply_is_refused_and_a_refetch_replaces_it(tmp_path: Path) -> None:
    bodies = {"empty.nc": b"", "login.nc": b"<html>Earthdata Login</html>", "good.nc": _body("g")}
    listing, target = _list(tmp_path, list(bodies), bodies)
    done = _run("open", str(listing), "1")
    assert done.returncode != 0 and "not a NetCDF/HDF5 file" in done.stderr
    assert [p.name for p in (target / "sub").iterdir()] == ["good.nc"]
    log = (tmp_path / "list.txt.log").read_text(encoding="utf-8").splitlines()
    assert [line.split(" ")[0] for line in log] == [str(target / "sub" / "good.nc")]
    # The provider is fixed: the bad files are not retained, so a rerun fetches them. A
    # classic NetCDF file is data too. A file retained earlier is fetched once more only
    # after the owner deletes it, which gives its log a second line.
    for name in ("empty.nc", "login.nc"):
        (tmp_path / "source" / name).write_bytes(b"CDF\x01" + name.encode())
    assert _run("open", str(listing), "1").returncode == 0
    (target / "sub" / "good.nc").chmod(0o600)
    (target / "sub" / "good.nc").unlink()
    assert _run("open", str(listing), "1").returncode == 0
    lines = (tmp_path / "list.txt.log").read_text(encoding="utf-8").splitlines()
    assert sorted({line.split(" ")[0] for line in lines}) == sorted(
        str(target / "sub" / name) for name in bodies
    )
    assert len(lines) == 4  # good.nc twice, the other two once each


def test_the_earthdata_mode_needs_the_token_and_sends_it_only_to_earthdata(tmp_path: Path) -> None:
    listing, target = _list(tmp_path, ["a.nc"])
    missing = _run("earthdata", str(listing))
    assert missing.returncode != 0 and "EARTH_DATA_TOKEN is not set" in missing.stderr
    # With a token set the header goes to curl only; a file:// URL ignores it.
    done = _run("earthdata", str(listing), env={"EARTH_DATA_TOKEN": "not-a-real-token"})
    assert done.returncode == 0, done.stderr
    assert "not-a-real-token" not in done.stdout + done.stderr
    assert (target / "sub" / "a.nc").exists()
    # A list line for any other host is refused before curl runs, so the token never leaves.
    (tmp_path / "other").mkdir()
    other_listing, other_target = _list(tmp_path / "other", ["b.nc"])
    refused = _run(
        "earthdata",
        str(other_listing),
        env={"EARTH_DATA_TOKEN": "not-a-real-token", "STAGE_C_ALLOW": "https://earthdata.example/"},
    )
    assert refused.returncode != 0 and "the token goes only to" in refused.stderr
    assert "not-a-real-token" not in refused.stdout + refused.stderr
    assert not other_target.exists()


def test_the_fetch_script_rejects_a_bad_mode_list_or_job_count(tmp_path: Path) -> None:
    assert _run("nonsense", "x").returncode == 2
    done = _run("open", str(tmp_path / "no-such-list"))
    assert done.returncode == 2 and "no such list" in done.stderr
    listing, _ = _list(tmp_path, ["a.nc"])
    for jobs in ("0", "17", "many"):
        bad = _run("open", str(listing), jobs)
        assert bad.returncode == 2 and "JOBS must be 1 to 16" in bad.stderr


# --- After the downloads: verify and record -------------------------------------------------

START, END = "2026-10-14T10:00:00Z", "2026-10-14T10:00:05Z"
SMALL = (2, 3)


class Setup:
    """A tiny study period, retained fake files, a fetch log, and the readers that open them."""

    def __init__(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        self.days = (date(1982, 1, 1), date(1982, 1, 2), date(1982, 2, 1))
        self.months = [(1982, 1), (1982, 2)]
        monkeypatch.setattr(stage_c, "oisst_days", lambda: self.days)
        monkeypatch.setattr(pipeline, "STUDY_MONTHS", tuple(self.months))
        monkeypatch.setattr(stage_c, "OISST_SHAPE", SMALL)
        monkeypatch.setattr(stage_c, "MERRA2_SHAPE", SMALL)
        self.repo = tmp_path / "repo"
        self.retention = tmp_path / "retention"
        self.records = self.retention / "records"
        self.assets = self.retention / stage_c.ASSETS
        for directory in (self.repo, self.records):
            directory.mkdir(parents=True)
        self.log = tmp_path / "fetch.log"
        self.bad_day: dict[date, date] = {}
        self.bad_shape = False
        monkeypatch.setattr(readers, "read_oisst_day", self.read_oisst)
        monkeypatch.setattr(readers, "read_merra2_month", self.read_merra2)
        monkeypatch.setattr(readers, "iter_era5_winds", self.era5_months)
        self.era5_months_read: list[tuple[int, int]] = list(self.months)

    def retain(self, kind: str, name: str, *, logged: bool = True) -> Path:
        """Write a placeholder file for ``name`` and log its download times unless ``logged`` is false."""
        path = stage_c.fetch_destination(kind, self.assets, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(f"bytes of {name}".encode())
        if logged:
            with self.log.open("a", encoding="utf-8") as handle:
                handle.write(f"{path} {START} {END}\n")
        return path

    def retain_all(self) -> None:
        """Retain every OISST day and MERRA-2 month of the study."""
        for day in self.days:
            self.retain("oisst", stage_c.oisst_filename(day))
        for month in self.months:
            self.retain("merra2", stage_c.merra2_filename(month))

    def read_oisst(self, path: Path) -> readers.OisstDay:
        """Return an empty OISST day parsed from the file name (or the wrong shape or day on request)."""
        day = date(int(path.name[-11:-7]), int(path.name[-7:-5]), int(path.name[-5:-3]))
        grid = np.zeros(SMALL if not self.bad_shape else (1, 1))
        return readers.OisstDay(self.bad_day.get(day, day), grid[0], grid[0], grid, grid, grid)

    def read_merra2(self, path: Path) -> readers.WindMonth:
        """Return an empty MERRA-2 month parsed from the file name (or the wrong shape on request)."""
        stamp = path.name.split(".")[-2]
        month = (int(stamp[:4]), int(stamp[4:]))
        grid = np.zeros(SMALL if not self.bad_shape else (1, 1))
        return readers.WindMonth(month, grid[0], grid[0], grid, grid, grid, grid)

    def era5_months(self, path: Path) -> Iterator[readers.WindMonth]:
        """Yield an empty ERA5 wind month for each month the test says the file holds."""
        grid = np.zeros(SMALL)
        for month in self.era5_months_read:
            yield readers.WindMonth(month, grid[0], grid[0], grid, grid, grid, grid)


@pytest.fixture
def setup(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Setup:
    return Setup(tmp_path, monkeypatch)


def test_the_fetch_log_is_read_by_destination(tmp_path: Path) -> None:
    log = tmp_path / "log"
    log.write_text(f"/a {START} {END}\n/b {START} {END}\n", encoding="utf-8")
    assert stage_c.read_log(log) == {"/a": (START, END), "/b": (START, END)}
    log.write_text("/a only-two\n", encoding="utf-8")
    with pytest.raises(ValueError, match="is not 'DESTINATION START END'"):
        stage_c.read_log(log)
    # A file fetched again has two lines; the last one is the retained download.
    log.write_text(f"/a {START} {END}\n/a {END} {END}\n", encoding="utf-8")
    assert stage_c.read_log(log) == {"/a": (END, END)}


def test_a_retained_file_must_hold_its_own_day_and_grid(setup: Setup) -> None:
    day = setup.days[0]
    path = setup.retain("oisst", stage_c.oisst_filename(day))
    assert "final file oisst-avhrr-v02r01.19820101.nc" in stage_c.inspect_oisst(path, day)
    setup.bad_day[day] = date(1990, 1, 1)
    with pytest.raises(ValueError, match="holds 1990-01-01, not 1982-01-01"):
        stage_c.inspect_oisst(path, day)
    setup.bad_day.clear()
    setup.bad_shape = True
    with pytest.raises(ValueError, match=r"is on a .* grid, not"):
        stage_c.inspect_oisst(path, day)
    month = setup.months[0]
    granule = setup.retain("merra2", stage_c.merra2_filename(month))
    setup.bad_shape = False
    assert "production stream 100" in stage_c.inspect_merra2(granule, month)
    with pytest.raises(ValueError, match=r"holds \(1982, 1\), not \(1982, 2\)"):
        stage_c.inspect_merra2(granule, (1982, 2))
    setup.bad_shape = True
    with pytest.raises(ValueError, match=r"is on a .* grid, not"):
        stage_c.inspect_merra2(granule, month)


def test_every_retained_file_gets_a_verified_record_once(setup: Setup) -> None:
    setup.retain_all()
    for kind, count in (("oisst", 3), ("merra2", 2)):
        done = stage_c.verify_kind(
            kind, setup.assets, setup.records, setup.log, setup.repo, approved_root=setup.retention
        )
        assert (done.written, done.existing, done.missing) == (count, 0, ())
        again = stage_c.verify_kind(
            kind, setup.assets, setup.records, setup.log, setup.repo, approved_root=setup.retention
        )
        assert (again.written, again.existing) == (0, count)
    rec = records.read_record(setup.records / "oisst-19820102.json")
    retained = stage_c.fetch_destination("oisst", setup.assets, "oisst-avhrr-v02r01.19820102.nc")
    assert rec.disposition == "verified" and rec.verified_by == stage_c.VERIFIER
    assert rec.as_of_utc == f"{START}/{END}" and rec.retention_path == str(retained)
    assert rec.asset_sha256 == records.sha256_file(retained)[0]
    assert (
        rec.request_payload
        == stage_c.request_records()["oisst-19820102-request-v1"].request_payload
    )
    assert rec.asset_id == f"{stage_c.OISST_COLLECTION}:oisst-avhrr-v02r01.19820102.nc"
    assert stat.S_IMODE((setup.records / "oisst-19820102.json").stat().st_mode) == 0o400


def test_a_missing_unlogged_changed_or_unknown_file_is_reported_or_a_stop(
    setup: Setup, monkeypatch: pytest.MonkeyPatch
) -> None:
    def verify(kind: str = "oisst") -> stage_c.Verified:
        return stage_c.verify_kind(
            kind, setup.assets, setup.records, setup.log, setup.repo, approved_root=setup.retention
        )

    setup.log.write_text("", encoding="utf-8")
    assert verify().missing == tuple(stage_c.oisst_filename(d) for d in setup.days)
    unlogged = setup.retain("oisst", stage_c.oisst_filename(setup.days[0]), logged=False)
    with pytest.raises(ValueError, match=r"the fetch log has no line for"):
        verify()
    with setup.log.open("a", encoding="utf-8") as handle:
        handle.write(f"{unlogged} {START} {END}\n")
    assert verify().written == 1
    # A record that describes another file under the same ID is a stop, not an overwrite.
    unlogged.chmod(0o600)
    unlogged.write_bytes(b"another file")
    with pytest.raises(ValueError, match="exists and describes another file or other times"):
        verify()
    # A file that no longer matches its own hash at verification is a stop.
    real = records.verify_asset
    monkeypatch.setattr(
        records, "verify_asset", lambda *a, **k: replace(real(*a, **k), disposition="mismatch")
    )
    setup.retain("merra2", stage_c.merra2_filename(setup.months[0]))
    with pytest.raises(ValueError, match="does not match its own hash"):
        verify("merra2")
    with pytest.raises(ValueError, match="kind must be one of"):
        verify("era5")


def test_an_unlogged_file_can_take_its_modification_time_and_says_so(setup: Setup) -> None:
    day = setup.days[0]
    path = setup.retain("oisst", stage_c.oisst_filename(day), logged=False)
    os.utime(path, (0, 86400))  # 1970-01-02T00:00:00Z
    assert stage_c.file_time(path) == "1970-01-02T00:00:00Z"
    done = stage_c.verify_kind(
        "oisst",
        setup.assets,
        setup.records,
        None,
        setup.repo,
        approved_root=setup.retention,
        mtime_if_unlogged=True,
    )
    assert (done.written, len(done.missing)) == (1, 2)
    rec = records.read_record(setup.records / "oisst-19820101.json")
    assert rec.as_of_utc == "1970-01-02T00:00:00Z/1970-01-02T00:00:00Z"
    assert rec.vintage_evidence is not None and rec.vintage_evidence.endswith(stage_c.MTIME_NOTE)
    # A logged file keeps its logged times even with the fallback on.
    logged = setup.retain("oisst", stage_c.oisst_filename(setup.days[1]))
    stage_c.verify_kind(
        "oisst",
        setup.assets,
        setup.records,
        setup.log,
        setup.repo,
        approved_root=setup.retention,
        mtime_if_unlogged=True,
    )
    held = records.read_record(setup.records / "oisst-19820102.json")
    assert held.as_of_utc == f"{START}/{END}" and held.retention_path == str(logged)
    assert held.vintage_evidence is not None and stage_c.MTIME_NOTE not in held.vintage_evidence


def test_the_era5_file_must_hold_exactly_the_study_months(setup: Setup) -> None:
    path = setup.retain("era5", "winds.grib")
    sub, done, rid = "2026-10-14T09:00:00Z", "2026-10-14T09:30:00Z", "cds-request-id"

    def verify() -> bool:
        return stage_c.verify_era5(
            path, sub, done, rid, setup.records, setup.repo, approved_root=setup.retention
        )

    assert verify() is True and verify() is False
    # A rerun with other job times is a stop: the first record is permanent.
    with pytest.raises(ValueError, match="describes another file or other times"):
        stage_c.verify_era5(
            path,
            sub,
            "2026-10-14T09:31:00Z",
            rid,
            setup.records,
            setup.repo,
            approved_root=setup.retention,
        )
    rec = records.read_record(setup.records / "era5-winds-v1.json")
    assert rec.as_of_utc == f"{sub}/{done}" and rec.disposition == "verified"
    assert rec.vintage_evidence is not None
    assert "expver 0001" in rec.vintage_evidence and rid in rec.vintage_evidence
    assert rec.doi == config.DOI_ERA5_PRESSURE_LEVELS_MONTHLY
    setup.era5_months_read = setup.months[:1]
    with pytest.raises(ValueError, match="the study period is 2 months"):
        verify()


def test_the_stage_c_plan_names_every_oisst_record(
    setup: Setup, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(stage_c, "APPROVED_ROOT", setup.retention)
    out = tmp_path / "plan.json"
    before = stage_c._now()[:10]
    stage_c.write_plan(out)
    plan = runner.stage_c_plan_from_json(out.read_text(encoding="utf-8"))
    assert plan.oisst == ("oisst-19820101", "oisst-19820102", "oisst-19820201")
    assert plan.ledger_path == setup.retention / "ledger" / "h01-basin-mask-ledger-1.1.0.json"
    assert (plan.ledger_version, plan.era5_invariants) == ("1.1.0", "era5-invariants-v1")
    assert plan.ledger_date in {before, stage_c._now()[:10]}
    with pytest.raises(FileExistsError):
        stage_c.write_plan(out)


def test_the_command_line_verifies_and_plans(
    setup: Setup,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setattr(stage_c, "APPROVED_ROOT", setup.retention)
    monkeypatch.setattr(runner, "REPO_ROOT", setup.repo)
    setup.log.write_text("", encoding="utf-8")
    assert stage_c.main(["verify", "oisst", str(setup.log)]) == 1  # files still missing
    setup.retain_all()
    assert stage_c.main(["verify", "oisst", str(setup.log)]) == 0
    assert stage_c.main(["verify", "merra2", str(setup.log)]) == 0
    assert stage_c.main(["verify", "merra2", "--mtime-if-unlogged"]) == 0
    era5 = setup.retain("era5", "winds.grib")
    arguments = ["verify-era5", str(era5), "--request-id", "id"]
    assert stage_c.main([*arguments, "--submitted", START, "--completed", END]) == 0
    assert stage_c.main([*arguments, "--submitted", START, "--completed", END]) == 0
    plan = tmp_path / "plan.json"
    assert stage_c.main(["plan", str(plan)]) == 0 and plan.exists()


def test_the_earthdata_token_reaches_the_server_as_a_bearer_header(tmp_path: Path) -> None:
    """Over a local HTTP server: the header arrives, and the file is retained."""
    seen: list[str] = []

    class Handler(http.server.BaseHTTPRequestHandler):
        """Serve a fixed body and record the Authorization header of each request."""

        def do_GET(self) -> None:  # pylint: disable=invalid-name
            """Answer a GET request (the method name is fixed by ``http.server``)."""
            seen.append(self.headers.get("Authorization", ""))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(_body("served"))

        def log_message(self, *args: object) -> None:  # keep the test output quiet
            pass

    with http.server.HTTPServer(("127.0.0.1", 0), Handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/"
        target = tmp_path / "target" / "served.nc"
        listing = tmp_path / "list.txt"
        listing.write_text(f"{base}served.nc {target}\n", encoding="utf-8")
        done = _run(
            "earthdata",
            str(listing),
            "1",
            env={
                "EARTH_DATA_TOKEN": "not-a-real-token",
                "STAGE_C_PROTO": "=http",
                "STAGE_C_ALLOW": base,
            },
        )
        server.shutdown()
    assert done.returncode == 0, done.stderr
    assert seen == ["Bearer not-a-real-token"]
    assert target.read_bytes() == _body("served")


def test_the_stage_c_ledger_must_equal_the_stage_b_ledger_apart_from_oisst(
    tmp_path: Path,
) -> None:
    entry = {"n_water_cells": 3, "static_support_sha256": "a" * 64}
    old = {
        "format": "F",
        "ledger_version": "1.0.0",
        "ledger_date": "2026-10-11",
        "configuration_digest": "c" * 64,
        "paths": {path: dict(entry) for path in ledger.FROZEN_PATHS},
    }
    new = json.loads(json.dumps(old))
    new.update(ledger_version="1.1.0", ledger_date="2026-10-20")
    new["paths"][config.PATH_OISST] = dict(entry)

    def compare(old_doc: dict[str, object], new_doc: dict[str, object]) -> list[str]:
        (tmp_path / "old.json").write_text(json.dumps(old_doc), encoding="utf-8")
        (tmp_path / "new.json").write_text(json.dumps(new_doc), encoding="utf-8")
        return stage_c.compare_ledgers(tmp_path / "old.json", tmp_path / "new.json")

    assert compare(old, new) == []
    other = json.loads(json.dumps(new))
    other["configuration_digest"] = "d" * 64
    other["paths"][config.PATH_ERA5]["n_water_cells"] = 4
    assert compare(old, other) == [
        "configuration_digest differs",
        f"the {config.PATH_ERA5} entry differs",
    ]
    two_paths = json.loads(json.dumps(new))
    del two_paths["paths"][config.PATH_OISST]
    assert compare(old, two_paths) == ["the new ledger does not freeze all three paths"]


def test_the_command_line_compares_ledgers(tmp_path: Path) -> None:
    doc = {"paths": {path: {"x": 1} for path in ledger.ALL_PATHS}}
    (tmp_path / "a.json").write_text(json.dumps(doc), encoding="utf-8")
    (tmp_path / "b.json").write_text(json.dumps(doc), encoding="utf-8")
    assert (
        stage_c.main(["compare-ledgers", str(tmp_path / "a.json"), str(tmp_path / "b.json")]) == 0
    )
    doc["paths"][config.PATH_MERRA2] = {"x": 2}
    (tmp_path / "b.json").write_text(json.dumps(doc), encoding="utf-8")
    assert (
        stage_c.main(["compare-ledgers", str(tmp_path / "a.json"), str(tmp_path / "b.json")]) == 1
    )
