"""Contract tests for Phase 2 registry-driven orchestration.

These tests exercise ``run_pipeline`` with synthetic climate streams only; no network
or real hazard data are required.
"""

from __future__ import annotations

import json
import pathlib

import run_pipeline


def test_runner_writes_run_manifest_and_stage13_climate_state(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)

    rc = run_pipeline.main(
        [
            "--peril",
            "tc",
            "--run-id",
            "t0",
            "--only",
            "13",
            "--n-years",
            "3",
            "--dry-run",
        ]
    )
    assert rc == 0

    run_manifest = pathlib.Path("runs/t0/manifest.json")
    assert run_manifest.exists()
    payload = json.loads(run_manifest.read_text(encoding="utf-8"))
    assert payload.get("schema_version") == run_pipeline.RUN_MANIFEST_SCHEMA_VERSION
    assert payload["run_id"] == "t0"
    assert payload["perils"] == ["tc"]
    assert payload["stages"] == ["13"]
    assert payload["climate_state"]["mode"] == run_pipeline.CLIMATE_STATE_MODE_PHASE2
    assert isinstance(payload["climate_state"]["stream_id"], str)

    stage_manifest = pathlib.Path("runs/t0/tc/13_generate_stochastic_catalog/manifest.json")
    assert stage_manifest.exists()
    stage_payload = json.loads(stage_manifest.read_text(encoding="utf-8"))
    assert stage_payload["stage"] == "13"
    assert stage_payload["peril_key"] == "tc"
    assert stage_payload["run_id"] == "t0"
    assert "climate_state_stream_id" in stage_payload["outputs"]
    assert stage_payload["outputs"]["climate_state_stream_id"] == payload["climate_state"]["stream_id"]

    years = stage_payload["outputs"]["climate_state_years"]
    assert isinstance(years, list)
    assert [y["year"] for y in years] == [0, 1, 2]
    assert all("ENSO34" in y["fields_used"] for y in years)


def test_runner_stage_selection_only_creates_requested_stage(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)

    assert run_pipeline.main(["--peril", "hail", "--run-id", "t1", "--only", "13", "--n-years", "2", "--dry-run"]) == 0
    root = pathlib.Path("runs/t1/hail")
    stages = sorted(p.name for p in root.iterdir() if p.is_dir())
    assert stages == ["13_generate_stochastic_catalog"]


def test_runner_only_11b_normalizes_token(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    rc = run_pipeline.main(
        ["--peril", "flood", "--run-id", "t2", "--only", "11b", "--n-years", "1", "--dry-run"],
    )
    assert rc == 0
    assert pathlib.Path("runs/t2/flood/11b_prepare_topography/manifest.json").exists()


def test_runner_rejects_unknown_peril(tmp_path, monkeypatch, capsys) -> None:
    monkeypatch.chdir(tmp_path)
    assert run_pipeline.main(["--peril", "not_a_peril", "--run-id", "t3", "--only", "01", "--n-years", "1"]) == 2
    err = capsys.readouterr().err
    assert "unknown peril" in err.lower()


def test_runner_rejects_unknown_only_stage(tmp_path, monkeypatch, capsys) -> None:
    monkeypatch.chdir(tmp_path)
    assert run_pipeline.main(["--peril", "tc", "--run-id", "t4", "--only", "99", "--n-years", "1"]) == 2
    err = capsys.readouterr().err
    assert "unknown stage" in err.lower()
