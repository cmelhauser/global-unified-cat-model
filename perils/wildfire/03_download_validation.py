"""Stage 03 (wildfire): validation-only data scaffold."""

from __future__ import annotations

from gucm.stage_args import StageArgs
from perils._stage_template import write_stage_manifest

STAGE_NAME = "download_validation"


def main(args: StageArgs) -> None:
    write_stage_manifest(
        stage="03",
        peril_key=args.peril_key,
        run_id=args.run_id,
        stage_dir=args.stage_dir,
        quality_flags={"validation_only": True},
    )

