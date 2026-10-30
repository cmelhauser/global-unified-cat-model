"""GUCM-H pipeline orchestrator (v0.2.0 substrate).

Stages will be added from the research corpus plan. Today this entrypoint
supports dry-run / validate scaffolding only.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from scripts._config import AI_COLLABORATOR, MODEL_NAME, MODEL_VERSION, PIPELINE_STAGES
from scripts._logging import get_logger

logger = get_logger("run_pipeline")


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser: one of ``--dry-run``/``--validate``, optional stage range."""
    p = argparse.ArgumentParser(description=f"{MODEL_NAME} orchestrator ({MODEL_VERSION})")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true", help="Print non-mutating bootstrap status")
    mode.add_argument(
        "--validate", action="store_true", help="Validate substrate configuration only"
    )
    stage_selection = p.add_mutually_exclusive_group()
    stage_selection.add_argument(
        "--from",
        dest="from_stage",
        type=int,
        default=0,
        metavar="STAGE",
        help="With --dry-run: report registered stages with id >= STAGE (default 0)",
    )
    stage_selection.add_argument(
        "--only",
        dest="only_stage",
        type=int,
        default=None,
        metavar="STAGE",
        help="With --dry-run: report only the registered stage with id STAGE",
    )
    return p


def validate_substrate() -> None:
    """Raise ``RuntimeError`` if the stage registry or project identity constants are inconsistent."""
    if not PIPELINE_STAGES:
        raise RuntimeError("PIPELINE_STAGES must not be empty")
    if AI_COLLABORATOR != "theonlymuffinbot":
        raise RuntimeError("AI collaborator identity drift")


def select_stages(from_stage: int, only_stage: int | None) -> tuple[tuple[int, str, str], ...]:
    """Select registered stages and reject requests the substrate cannot satisfy."""
    if only_stage is not None:
        selected = tuple(stage for stage in PIPELINE_STAGES if stage[0] == only_stage)
    else:
        selected = tuple(stage for stage in PIPELINE_STAGES if stage[0] >= from_stage)
    if not selected:
        raise ValueError("No registered pipeline stages match the requested selection")
    return selected


def build_bootstrap_status(stages: tuple[tuple[int, str, str], ...]) -> dict:
    """Return a non-provenance status record for the substrate dry run."""
    return {
        "record_type": "bootstrap_status",
        "model": MODEL_NAME,
        "version": MODEL_VERSION,
        "ai_collaborator": AI_COLLABORATOR,
        "dry_run": True,
        "stages": [{"id": s[0], "key": s[1], "desc": s[2]} for s in stages],
        "status": "bootstrap_ok",
    }


def main(argv: Sequence[str] | None = None) -> int:
    """Run the orchestrator and return the process exit code (0 on success)."""
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    validate_substrate()
    if args.validate:
        if args.only_stage is not None or args.from_stage != 0:
            build_parser().error("--from/--only may be used only with --dry-run")
        logger.info("substrate validation complete version=%s", MODEL_VERSION)
        return 0
    try:
        stages = select_stages(args.from_stage, args.only_stage)
    except ValueError as exc:
        build_parser().error(str(exc))
    payload = build_bootstrap_status(stages)
    print(json.dumps(payload, sort_keys=True))
    logger.info("bootstrap status complete version=%s", MODEL_VERSION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
