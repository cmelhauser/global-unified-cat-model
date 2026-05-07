"""Stage 09 (wildfire): regional frequency/severity fit scaffold."""

from __future__ import annotations

from gucm.stage_args import StageArgs
from perils._stage_template import write_stage_manifest

STAGE_NAME = "fit_cdf_regional"


def main(args: StageArgs) -> None:
    write_stage_manifest(stage="09", peril_key=args.peril_key, run_id=args.run_id, stage_dir=args.stage_dir)

