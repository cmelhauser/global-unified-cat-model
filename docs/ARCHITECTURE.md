# Architecture and repository structure

This is the target architecture for GUCM-H. The repository remains deliberately
small until each science increment clears the research gate; empty peril modules
are not created merely to mirror this diagram.

```text
global-unified-cat-model/
|-- docs/
|   |-- research_corpus/<peril>/   # evidence and method cards
|   |-- data_inventory/            # product-level public-data audit records
|   |-- decisions/                 # proposed/accepted/paused decision records
|   |-- PLAN.md                    # single project delivery plan
|   `-- ARCHITECTURE.md             # this contract-oriented map
|-- schemas/vN/                     # versioned JSON/Parquet contract definitions
|-- scripts/
|   |-- _config.py                  # sole physical/grid constant registry
|   |-- _io.py, _logging.py         # shared engineering services
|   |-- gf4a_synthetic_rehearsal.py # Decision 0006-only, pure in-memory control checks
|   |-- h01/                        # GF4-DP-01-H01 analysis package (frozen code; Stage D held)
|   |-- h01_stage_c.py              # Stage C request records, fetch lists, asset verification
|   |-- h01_stage_c_fetch.sh        # owner-run provider fetch; an AI never runs it with a credential
|   |-- stages/                     # only approved, numbered pipeline stages
|   |-- perils/<peril>/             # peril-local implementation after approval
|   `-- diagnostics/                # validation and audit outputs
|-- tests/
|   |-- test_substrate.py           # root-level pure, offline substrate tests
|   |-- test_gf4a_synthetic_rehearsal.py # GF4-A synthetic control invariants
|   |-- test_h01_*.py               # H01 package and Stage C tooling, on synthetic fixtures
|   |-- contracts/                  # schema, sparse, manifest invariants
|   `-- integration/                # opt-in public-data smoke tests
|-- aws/                            # cloud adapter; no scientific logic
|-- data/                           # ignored, checksum-addressed artifacts
`-- run_pipeline.py                 # orchestration, selection, manifests
```

## Ownership boundaries

`scripts/_config.py` remains the sole code location for the model version and
for grid and physical constants. Shared code owns serialization, deterministic seeding, manifests,
and the sparse-contract validator. Peril code owns only transformations that
are specific to its approved evidence base. AWS code may schedule or transfer
artifacts, but must not duplicate scientific transformations.

At v0.2.0, `GRID_RESOLUTION_DEG` is intentionally `None`. It becomes a numeric
constant only after D6 in the decision register is accepted; no stage may infer
or substitute a default grid before then.

## Contracts

### Sparse event contract

The canonical event payload uses aligned `(rows, cols, vals)` arrays plus
event-level metadata. `rows`, `cols`, and `vals` have equal length; duplicate
cells are resolved before persistence; no operation may allocate a dense global
event cube. The exact machine-readable schema is versioned under `schemas/vN/`
before a writer or reader is added.

### Artifact and manifest contract

Every materialized input, feature cache, event catalog, figure, and validation
result receives a manifest containing its schema version, producing stage,
code revision, parameters, RNG seed, input checksums, time coverage, grid
version, and public-source attribution. A run manifest links all artifacts and
records the selected stage range.

Before the first schema writer is added, the peril-local D6 decision must resolve:
coordinate reference and cell indexing; row/column ordering and dtypes;
duplicate-cell operator; value/unit/missing-value policy; event ID and ordering;
schema compatibility; checksum algorithm; code/environment/terms/as-of
metadata; parent-manifest lineage; retention path; and deterministic RNG
algorithm/seed scope. Contract tests must assert every chosen invariant using
synthetic, sparse fixtures.

The current `run_pipeline.py --dry-run` output is a bootstrap **status record**,
not a contract-compliant run or artifact manifest. It is non-mutating and
cannot be cited as provenance for any science result.

### Research gate

Before a stage is implemented, its method card, primary-input licence/access
notes, independent validation design, uncertainty treatment, and fallback
behavior must be reviewed and recorded. ML additionally requires the baseline,
out-of-sample split, tolerance, OOD detector, and fallback stated in
`AGENTS.md`.

Before shared global-context or dependence work is implemented, the accepted
all-peril GF0/GF1/GF2/GF3 governance must define the variable role/hypothesis,
source-role and lineage boundary, native-support/analysis crosswalk rules,
blocked validation and uncertainty plan, and the distinction between
descriptive association and a future generative dependence model. The
[all-peril dependency map](PERIL_DEPENDENCY_MAP.md) supplies the required
peril/interface exclusions. GF0/GF1/GF2/GF3 authorize neither data retrieval
nor code. Decision 0006 authorizes only the separate synthetic-only
[GF4-A control rehearsal](GF4_A_SYNTHETIC_REHEARSAL.md), not data-bearing or
pipeline code. [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts the H01 research design only, with a hard pre-execution hold. The owner
accepted the exact
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) on 2026-10-04, which
lifted the hold in stages: A (code, lock, configuration digest) and B (three
assets, ledger `1.0.0`) are complete, C (dynamic data) is authorized and in
progress, and D (the analysis run) stays held. H01 candidate sources
have study-scoped design roles only and are not global product selections.
The owner-only Earthdata account/terms review is permitted by
[Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md). Beyond
H01 Stages A to C, no provider terms, credentials, retrieval, cache, numerical
analysis or result, grid, schema, or pipeline is authorized; the owner runs
every Stage C provider download, and an AI never uses a credential. A
production cache, output grid, schema, and peril stage remain later GF5-linked/D2--D7-gated.

## Current state

Only the substrate stage (`0: bootstrap`) is registered in `run_pipeline.py`;
the H01 package (`scripts/h01/`) and the Stage C tools sit outside that stage
registry; they have run only on synthetic fixtures and to verify retained files. No
H01 analysis or result exists. `schemas/v1/`,
`scripts/stages/`, `scripts/perils/`, and the test subdirectories now exist as
governed locations, not authorization to create science code. The current
runner rejects requested stages that are not registered rather than silently
ignoring them.
