"""Pipeline substrate tests."""

from __future__ import annotations

from pathlib import Path

import run_pipeline
from scripts import _config, _io, _logging
from scripts.check_policy_consistency import collect_errors
from scripts.check_policy_consistency import main as policy_main


def test_config_identity():
    assert _config.MODEL_VERSION == "0.0.1"
    assert _config.AI_COLLABORATOR == "theonlymuffinbot"
    assert "earthquake" in _config.PERILS_OUT_OF_SCOPE
    assert _config.SPARSE_EVENT_KEYS == ("rows", "cols", "vals")


def test_logging_and_io(tmp_path: Path):
    log = _logging.get_logger("test.gucm", log_dir=tmp_path)
    log.info("hello")
    # second call reuses handlers
    log2 = _logging.get_logger("test.gucm", log_dir=tmp_path)
    assert log is log2

    out = _io.write_json(tmp_path / "a" / "b.json", {"x": 1})
    assert _io.read_json(out) == {"x": 1}
    assert _io.ensure_dir(tmp_path / "c").is_dir()


def test_run_pipeline_dry_run(tmp_path: Path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert run_pipeline.main(["--dry-run"]) == 0
    assert (tmp_path / "logs" / "bootstrap_manifest.json").is_file()


def test_run_pipeline_validate(tmp_path: Path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert run_pipeline.main(["--validate"]) == 0


def test_stage_selection():
    assert run_pipeline.select_stages(0, None) == _config.PIPELINE_STAGES
    assert run_pipeline.select_stages(0, 0) == _config.PIPELINE_STAGES
    try:
        run_pipeline.select_stages(1, None)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_run_pipeline_rejects_unregistered_stage():
    try:
        run_pipeline.main(["--only", "99"])
        raise AssertionError("expected SystemExit")
    except SystemExit as exc:
        assert exc.code == 2
    try:
        run_pipeline.select_stages(0, 99)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_validate_substrate_ok():
    run_pipeline.validate_substrate()


def test_validate_substrate_rejects_bad_collaborator(monkeypatch):
    monkeypatch.setattr(run_pipeline, "AI_COLLABORATOR", "other")
    try:
        run_pipeline.validate_substrate()
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass


def test_validate_substrate_rejects_empty_stages(monkeypatch):
    monkeypatch.setattr(run_pipeline, "PIPELINE_STAGES", ())
    try:
        run_pipeline.validate_substrate()
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass


def test_policy_consistency():
    assert policy_main() == 0


def test_policy_detects_problems(tmp_path: Path):
    # Missing required files
    assert any("missing required file" in e for e in collect_errors(tmp_path))
    assert policy_main(tmp_path) == 1

    # Phrase + version mismatch on a minimal tree
    (tmp_path / "docs").mkdir()
    (tmp_path / "scripts").mkdir()
    for rel in (
        "AGENTS.md",
        "README.md",
        "CONTRIBUTING.md",
        "docs/PLAN.md",
        "docs/ai_instructions.md",
        "docs/GIT_REMOTES.md",
        "scripts/_config.py",
        "run_pipeline.py",
        "pyproject.toml",
    ):
        (tmp_path / rel).write_text("placeholder\n", encoding="utf-8")
    (tmp_path / "scripts/_config.py").write_text('MODEL_VERSION = "9.9.9"\n', encoding="utf-8")
    (tmp_path / "pyproject.toml").write_text('version = "0.0.1"\n', encoding="utf-8")
    errs = collect_errors(tmp_path)
    assert any("missing required phrase" in e for e in errs)
    assert any("must match" in e for e in errs)


def test_build_parser():
    p = run_pipeline.build_parser()
    ns = p.parse_args(["--dry-run", "--from", "0"])
    assert ns.dry_run is True
    assert ns.from_stage == 0


def test_diagnostics_flag():
    from scripts.diagnostics import diagnostics_available

    assert diagnostics_available() is False
