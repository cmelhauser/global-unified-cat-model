"""Stage 13 (wildfire): stochastic catalog generation scaffold."""

from __future__ import annotations

from gucm._schema import SPARSE_EVENT_SCHEMA_VERSION
from gucm.stage_args import StageArgs
from perils._stage_template import require_stage13_climate_state, write_stage_manifest

STAGE_NAME = "generate_stochastic_catalog"


def main(args: StageArgs) -> None:
    require_stage13_climate_state(args)
    write_stage_manifest(
        stage="13",
        peril_key=args.peril_key,
        run_id=args.run_id,
        stage_dir=args.stage_dir,
        schema_versions={"sparse_event": SPARSE_EVENT_SCHEMA_VERSION},
        extra_outputs={
            "climate_state_stream_id": args.climate_state_stream_id,
            "climate_state_years": args.climate_state_year_entries,
        },
    )

