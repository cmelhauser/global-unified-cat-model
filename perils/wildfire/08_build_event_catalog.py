"""Stage 08 (wildfire): historical sparse event catalog scaffold."""

from __future__ import annotations

from gucm._schema import SPARSE_EVENT_SCHEMA_VERSION
from gucm.stage_args import StageArgs
from perils._stage_template import write_stage_manifest

STAGE_NAME = "build_event_catalog"


def main(args: StageArgs) -> None:
    write_stage_manifest(
        stage="08",
        peril_key=args.peril_key,
        run_id=args.run_id,
        stage_dir=args.stage_dir,
        schema_versions={"sparse_event": SPARSE_EVENT_SCHEMA_VERSION},
    )

