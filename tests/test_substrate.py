"""Pipeline substrate tests."""

from __future__ import annotations

import logging
import time
from pathlib import Path

import run_pipeline
from scripts import _config, _io, _logging
from scripts.check_policy_consistency import build_parser as policy_build_parser
from scripts.check_policy_consistency import (
    collect_corpus_index_errors,
    collect_errors,
    collect_local_markdown_link_errors,
    collect_release_metadata_version_errors,
)
from scripts.check_policy_consistency import main as policy_main


def test_config_identity():
    assert _config.MODEL_VERSION == "0.2.0"
    assert _config.AI_COLLABORATOR == "theonlymuffinbot"
    assert "earthquake" in _config.PERILS_OUT_OF_SCOPE
    assert _config.SPARSE_EVENT_KEYS == ("rows", "cols", "vals")
    assert _config.GRID_RESOLUTION_DEG is None


def test_logging_and_io(tmp_path: Path, monkeypatch):
    log = _logging.get_logger("test.gucm", log_dir=tmp_path)
    log.info("hello")
    # second call reuses handlers
    log2 = _logging.get_logger("test.gucm", log_dir=tmp_path)
    assert log is log2
    # The "Z" in the date format means UTC: a record stamped at the epoch reads
    # 1970-01-01T00:00:00Z even when the local time zone is far from UTC.
    monkeypatch.setenv("TZ", "America/New_York")
    time.tzset()
    try:
        record = logging.LogRecord("test.gucm", logging.INFO, __file__, 1, "hello", None, None)
        record.created = 0.0
        formatter = log.handlers[0].formatter
        assert formatter is not None
        assert formatter.formatTime(record, "%Y-%m-%dT%H:%M:%SZ") == "1970-01-01T00:00:00Z"
    finally:
        monkeypatch.undo()
        time.tzset()

    out = _io.write_json(tmp_path / "a" / "b.json", {"x": 1})
    assert _io.read_json(out) == {"x": 1}
    assert _io.ensure_dir(tmp_path / "c").is_dir()


def test_run_pipeline_dry_run(tmp_path: Path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert run_pipeline.main(["--dry-run"]) == 0
    assert '"record_type": "bootstrap_status"' in capsys.readouterr().out
    assert not (tmp_path / "logs").exists()
    assert not (tmp_path / "data").exists()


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
        run_pipeline.main(["--dry-run", "--only", "99"])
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


def test_environment_lock_is_explicit_and_documented():
    root = Path(__file__).resolve().parents[1]
    lock = root / "environment" / "osx-arm64-explicit.lock"
    documentation = root / "docs" / "ENVIRONMENT_LOCK.md"

    assert lock.read_text(encoding="utf-8").splitlines()[5] == "@EXPLICIT"
    assert "Lock-file SHA-256" in documentation.read_text(encoding="utf-8")


def test_policy_skips_generated_tree_markdown(tmp_path: Path):
    """Ignore broken links under data/, logs/, and .venv (CI has no .venv)."""
    for dirname in ("data", "logs", ".venv"):
        folder = tmp_path / dirname
        folder.mkdir()
        (folder / "note.md").write_text("[broken](missing.md)\n", encoding="utf-8")

    assert collect_local_markdown_link_errors(tmp_path) == []


def test_policy_detects_broken_local_markdown_links(tmp_path: Path):
    doc = tmp_path / "doc.md"
    doc.write_text(
        "[broken](missing.md) [web](https://example.com) [anchor](#heading) ![image](missing.png)\n",
        encoding="utf-8",
    )
    assert collect_local_markdown_link_errors(tmp_path) == [
        "broken local Markdown link: doc.md -> missing.md"
    ]

    (tmp_path / "missing.md").write_text("ok\n", encoding="utf-8")
    assert collect_local_markdown_link_errors(tmp_path) == []


def test_policy_detects_unindexed_corpus_cards(tmp_path: Path):
    corpus = tmp_path / "docs" / "research_corpus" / "hail"
    corpus.mkdir(parents=True)
    card = corpus / "2026_example.md"
    card.write_text("# Example\n", encoding="utf-8")
    index = tmp_path / "docs" / "literature_review.md"
    index.write_text("# Index\n", encoding="utf-8")

    assert collect_corpus_index_errors(tmp_path) == [
        "corpus card missing from literature index: hail/2026_example.md"
    ]

    index.write_text("[Example](research_corpus/hail/2026_example.md)\n", encoding="utf-8")
    assert collect_corpus_index_errors(tmp_path) == []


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


def test_policy_detects_release_metadata_version_drift(tmp_path: Path):
    """Citation and archive metadata must not drift from the packaged version."""
    assert collect_release_metadata_version_errors(tmp_path, "0.0.1") == []

    (tmp_path / "CITATION.cff").write_text("version: 9.9.9\n", encoding="utf-8")
    (tmp_path / ".zenodo.json").write_text('{"version": "9.9.9"}\n', encoding="utf-8")
    assert collect_release_metadata_version_errors(tmp_path, "0.0.1") == [
        "CITATION.cff: version must match pyproject.toml version '0.0.1'",
        ".zenodo.json: version must match pyproject.toml version '0.0.1'",
    ]

    (tmp_path / "CITATION.cff").write_text("version: 0.0.1\n", encoding="utf-8")
    (tmp_path / ".zenodo.json").write_text('{"version": "0.0.1"}\n', encoding="utf-8")
    assert collect_release_metadata_version_errors(tmp_path, "0.0.1") == []


def test_policy_reports_version_mismatch_when_pyproject_version_is_unreadable(tmp_path: Path):
    """An unparseable packaged version must fail loudly, not skip the release checks."""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/_config.py").write_text('MODEL_VERSION = "0.0.1"\n', encoding="utf-8")
    (tmp_path / "pyproject.toml").write_text('[project]\nname = "x"\n', encoding="utf-8")
    (tmp_path / "CITATION.cff").write_text("version: 9.9.9\n", encoding="utf-8")

    errors = collect_errors(tmp_path)
    assert "MODEL_VERSION and pyproject.toml version must match" in errors
    assert not any("version must match pyproject.toml version" in e for e in errors)


def test_build_parser():
    p = run_pipeline.build_parser()
    ns = p.parse_args(["--dry-run", "--from", "0"])
    assert ns.dry_run is True
    assert ns.from_stage == 0


def test_every_cli_option_has_help_text():
    parsers = (run_pipeline.build_parser(), policy_build_parser())
    for parser in parsers:
        assert parser.description
        for action in parser._actions:
            assert action.help, f"{parser.prog}: {action.option_strings} has no help text"


def test_run_pipeline_requires_an_explicit_mode():
    try:
        run_pipeline.main([])
        raise AssertionError("expected SystemExit")
    except SystemExit as exc:
        assert exc.code == 2


def test_run_pipeline_rejects_stage_selection_during_validation():
    try:
        run_pipeline.main(["--validate", "--only", "0"])
        raise AssertionError("expected SystemExit")
    except SystemExit as exc:
        assert exc.code == 2
