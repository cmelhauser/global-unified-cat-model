"""Stage C preparation: request records, fetch lists, and the owner's fetch script.

Every test is synthetic: no network request is made (the fetch script reads
``file://`` URLs) and no credential exists.
"""

from __future__ import annotations

import os
import re
import stat
import subprocess
from dataclasses import replace
from datetime import date
from itertools import pairwise
from pathlib import Path

import pytest

from scripts import h01_stage_c as stage_c
from scripts.h01 import config, pipeline, records, runner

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


def _run(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    base = {k: v for k, v in os.environ.items() if k != "EARTH_DATA_TOKEN"}
    return subprocess.run(
        [str(SCRIPT), *args],
        capture_output=True,
        text=True,
        env={**base, **(env or {})},
        check=False,
    )


def _list(tmp_path: Path, names: list[str]) -> tuple[Path, Path]:
    source, target = tmp_path / "source", tmp_path / "target"
    source.mkdir()
    lines = []
    for name in names:
        (source / name).write_bytes(f"bytes of {name}".encode())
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
        assert final.read_bytes() == f"bytes of {name}".encode()
        assert stat.S_IMODE(final.stat().st_mode) == 0o400
    assert not list(target.rglob("*.part"))
    # A second run skips retained files: a changed source would not replace them.
    (tmp_path / "source" / "a.nc").write_bytes(b"changed")
    again = _run("open", str(listing))
    assert again.returncode == 0 and "retained" not in again.stdout
    assert (target / "sub" / "a.nc").read_bytes() == b"bytes of a.nc"


def test_a_failed_download_leaves_no_file_at_its_final_name(tmp_path: Path) -> None:
    listing, target = _list(tmp_path, ["a.nc"])
    listing.write_text(f"file://{tmp_path}/missing.nc {target}/sub/missing.nc\n", encoding="utf-8")
    done = _run("open", str(listing), "1")
    assert done.returncode != 0
    assert not (target / "sub" / "missing.nc").exists()


def test_the_earthdata_mode_needs_the_token_and_never_prints_it(tmp_path: Path) -> None:
    listing, target = _list(tmp_path, ["a.nc"])
    missing = _run("earthdata", str(listing))
    assert missing.returncode != 0 and "EARTH_DATA_TOKEN is not set" in missing.stderr
    # With a token set the header goes to curl only; a file:// URL ignores it.
    done = _run("earthdata", str(listing), env={"EARTH_DATA_TOKEN": "not-a-real-token"})
    assert done.returncode == 0, done.stderr
    assert "not-a-real-token" not in done.stdout + done.stderr
    assert (target / "sub" / "a.nc").exists()


def test_the_fetch_script_rejects_a_bad_mode_or_list(tmp_path: Path) -> None:
    assert _run("nonsense", "x").returncode == 2
    done = _run("open", str(tmp_path / "no-such-list"))
    assert done.returncode == 2 and "no such list" in done.stderr
