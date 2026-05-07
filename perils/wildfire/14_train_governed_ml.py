"""Stage 14 (wildfire): governed ML training scaffold (hazard-only)."""

from __future__ import annotations

from gucm.stage_args import StageArgs
from perils._stage_template import write_stage_manifest

STAGE_NAME = "train_governed_ml"


def main(args: StageArgs) -> None:
    if args.skip_ml:
        write_stage_manifest(
            stage="14",
            peril_key=args.peril_key,
            run_id=args.run_id,
            stage_dir=args.stage_dir,
            quality_flags={"skipped": True, "reason": "--skip-ml"},
        )
        return
    write_stage_manifest(stage="14", peril_key=args.peril_key, run_id=args.run_id, stage_dir=args.stage_dir)

