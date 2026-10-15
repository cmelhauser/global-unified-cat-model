"""AWS adapter tests."""

from __future__ import annotations

import run_pipeline_aws
from gucm_aws import __version__
from gucm_aws.config import AwsConfig, load_default_config


def test_version():
    assert __version__ == "0.2.0"


def test_default_config():
    cfg = load_default_config()
    cfg.validate()
    assert cfg.region == "us-east-1"


def test_config_validation_errors():
    try:
        AwsConfig(region="").validate()
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
    try:
        AwsConfig(cluster="").validate()
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_cli_dry_run(capsys):
    assert run_pipeline_aws.main(["--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "aws dry-run ok" in out


def test_cli_validate(capsys):
    assert run_pipeline_aws.main(["--validate"]) == 0
    assert "aws validation ok" in capsys.readouterr().out


def test_cli_requires_an_explicit_mode():
    try:
        run_pipeline_aws.main([])
        raise AssertionError("expected SystemExit")
    except SystemExit as exc:
        assert exc.code == 2


def test_every_cli_option_has_help_text():
    parser = run_pipeline_aws.build_parser()
    assert parser.description
    for action in parser._actions:
        assert action.help, f"{action.option_strings} has no help text"
