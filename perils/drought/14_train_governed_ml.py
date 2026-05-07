"""Stage 14 (drought): governed ML training scaffold (hazard-only).

The implementation plan specifies no Layer-4 ML for drought in v1.0; this stage is a no-op
unless future phases add governed ML components.
"""

from __future__ import annotations

from gucm.stage_args import StageArgs
from perils._stage_template import write_stage_manifest

STAGE_NAME = "train_governed_ml"


def main(args: StageArgs) -> None:
    write_stage_manifest(
        stage="14",
        peril_key=args.peril_key,
        run_id=args.run_id,
        stage_dir=args.stage_dir,
        quality_flags={"noop": True, "reason": "No Layer-4 ML for drought in v1.0"},
    )

