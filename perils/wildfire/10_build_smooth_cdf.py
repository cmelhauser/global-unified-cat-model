"""Stage 10 (wildfire): smoothing scaffold."""

from __future__ import annotations

from gucm.stage_args import StageArgs
from perils._stage_template import write_stage_manifest

STAGE_NAME = "build_smooth_cdf"


def main(args: StageArgs) -> None:
    write_stage_manifest(stage="10", peril_key=args.peril_key, run_id=args.run_id, stage_dir=args.stage_dir)

