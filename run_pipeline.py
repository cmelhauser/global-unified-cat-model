"""GUCM-H pipeline orchestrator (v0.0.1 substrate).

Stages will be added from the research corpus plan. Today this entrypoint
supports dry-run / validate scaffolding only.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from scripts._config import AI_COLLABORATOR, MODEL_NAME, MODEL_VERSION, PIPELINE_STAGES
from scripts._io import ensure_dir, write_json
from scripts._logging import get_logger

logger = get_logger("run_pipeline")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=f"{MODEL_NAME} orchestrator ({MODEL_VERSION})")
    p.add_argument("--dry-run", action="store_true", help="Write bootstrap manifest only")
    p.add_argument("--validate", action="store_true", help="Validate substrate configuration")
    p.add_argument("--from", dest="from_stage", type=int, default=0)
    p.add_argument("--only", dest="only_stage", type=int, default=None)
    return p


def validate_substrate() -> None:
    if not PIPELINE_STAGES:
        raise RuntimeError("PIPELINE_STAGES must not be empty")
    if AI_COLLABORATOR != "theonlymuffinbot":
        raise RuntimeError("AI collaborator identity drift")


def run_bootstrap(dry_run: bool) -> dict:
    ensure_dir("logs")
    ensure_dir("data")
    payload = {
        "model": MODEL_NAME,
        "version": MODEL_VERSION,
        "ai_collaborator": AI_COLLABORATOR,
        "dry_run": dry_run,
        "stages": [{"id": s[0], "key": s[1], "desc": s[2]} for s in PIPELINE_STAGES],
        "status": "bootstrap_ok",
    }
    write_json("logs/bootstrap_manifest.json", payload)
    logger.info("bootstrap complete version=%s dry_run=%s", MODEL_VERSION, dry_run)
    return payload


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    validate_substrate()
    # v0.0.1: emit bootstrap manifest for dry-run and validate until real stages exist.
    run_bootstrap(dry_run=bool(args.dry_run) or not args.validate)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
