# Run notes

No science pipeline run exists yet (v0.2.0 substrate only).

Canonical bootstrap:

```bash
python3 run_pipeline.py --dry-run
```

This command prints a non-mutating bootstrap status record. It does not create
a provenance manifest, data cache, log, or science artifact.

H01 Stage C (dynamic data) is complete; it was prepared and owner-run: `python -m
scripts.h01_stage_c` writes the request records and fetch lists, and the owner
runs `scripts/h01_stage_c_fetch.sh` (the MERRA-2 fetch reads `EARTH_DATA_TOKEN`
from the owner's environment; an AI never runs it). The AI then verified the
retained files and recorded the Stage C gate (2026-10-29). The Stage D runbook,
held until the owner's go-ahead, is in the
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md); no analysis has been
run.

Status 2026-10-29: the OISST days, MERRA-2 months and the ERA5 winds are retained
and verified, and the Stage C gate is recorded.
