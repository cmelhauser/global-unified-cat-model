"""Stage 11 (coastal): occurrence/frequency model scaffold.

Coastal inundation frequency is driven by scenario SLR draws and by the TC surge catalog.
In the Phase 2 scaffold we record the shared ClimateState dependency for synchronization.
"""

from __future__ import annotations

from gucm.stage_args import StageArgs
from perils._stage_template import write_stage_manifest

STAGE_NAME = "build_occurrence_probs"


def main(args: StageArgs) -> None:
    write_stage_manifest(
        stage="11",
        peril_key=args.peril_key,
        run_id=args.run_id,
        stage_dir=args.stage_dir,
        assumptions={"climate_dependencies": {"frequency_fields": ["ENSO34"], "severity_fields": []}},
    )

