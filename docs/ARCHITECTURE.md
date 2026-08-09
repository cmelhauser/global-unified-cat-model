# Architecture and repository structure

This is the target architecture for GUCM-H. The repository remains deliberately
small until each science increment clears the research gate; empty peril modules
are not created merely to mirror this diagram.

```text
global-unified-cat-model/
|-- docs/
|   |-- research_corpus/<peril>/   # evidence and method cards
|   |-- decisions/                 # accepted decision records
|   |-- PLAN.md                    # single project delivery plan
|   `-- ARCHITECTURE.md             # this contract-oriented map
|-- schemas/vN/                     # versioned JSON/Parquet contract definitions
|-- scripts/
|   |-- _config.py                  # sole physical/grid constant registry
|   |-- _io.py, _logging.py         # shared engineering services
|   |-- stages/                     # only approved, numbered pipeline stages
|   |-- perils/<peril>/             # peril-local implementation after approval
|   `-- diagnostics/                # validation and audit outputs
|-- tests/
|   |-- unit/                       # pure, offline behavior tests
|   |-- contracts/                  # schema, sparse, manifest invariants
|   `-- integration/                # opt-in public-data smoke tests
|-- aws/                            # cloud adapter; no scientific logic
|-- data/                           # ignored, checksum-addressed artifacts
`-- run_pipeline.py                 # orchestration, selection, manifests
```

## Ownership boundaries

`scripts/_config.py` remains the sole location for version, grid, and physical
constants. Shared code owns serialization, deterministic seeding, manifests,
and the sparse-contract validator. Peril code owns only transformations that
are specific to its approved evidence base. AWS code may schedule or transfer
artifacts, but must not duplicate scientific transformations.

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

### Research gate

Before a stage is implemented, its method card, primary-input licence/access
notes, independent validation design, uncertainty treatment, and fallback
behavior must be reviewed and recorded. ML additionally requires the baseline,
out-of-sample split, tolerance, OOD detector, and fallback stated in
`AGENTS.md`.

## Current state

Only the substrate stage (`0: bootstrap`) exists. `schemas/v1/`,
`scripts/stages/`, `scripts/perils/`, and the test subdirectories now exist as
governed locations, not authorization to create science code. The current
runner rejects requested stages that are not registered rather than silently
ignoring them.
