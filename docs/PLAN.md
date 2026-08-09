# GUCM-H project plan (v0.0.1)

This is the single delivery plan for the Global Unified Catastrophe Hazard Model.
It controls sequencing; `docs/ARCHITECTURE.md` controls code and data contracts;
`docs/AGENT_OPERATING_MODEL.md` controls parallel execution. The project is
hazard-only, public-data-only, sparse end-to-end, and credits AI work as
**theonlymuffinbot**.

## Delivery rules

- **Research gate:** no peril method, primary input, or science stage is
  implemented until its corpus evidence, public licence/access, validation
  design, uncertainty treatment, and fallback behavior are documented.
- **Decision gate:** grid, ClimateState, schemas, shared data, and every method
  choice require an accepted record in `docs/decisions/`.
- **Engineering gate:** each change includes tests and documentation, preserves
  100% coverage, and passes `./scripts/quality_gate.sh` before commit.
- **Release gate:** no release is made without independent observational
  validation, reproducible manifests, and a stated uncertainty scope.

## Work breakdown and exit criteria

### 0. Foundation — complete

The repository has governance, a dry-run orchestrator, local/AWS test gates,
and a sparse-first rule. The remaining foundation work is contract-led and is
scheduled in Phase 2, rather than pre-creating unapproved science modules.

**Exit evidence:** CI and quality gate green; sole `origin` remote; branch
protection/review workflow in use; no loss or excluded-peril code.

### 1. Evidence and data inventory

Run the parallel evidence wave described in the agent operating model.

1. Create corpus records for shared multi-peril topics, each in-scope peril,
   and scientific/ML governance.
2. Build the data inventory with product identifiers, publisher, access route,
   licence/terms, native coverage, update behavior, intended role, and citation.
3. Separate inputs, calibration data, and independent validation data. No
   observational data may silently serve two roles without a documented split.
4. Draft each peril's method options, validation design, and uncertainty
   taxonomy; record rejected sources/options as well as preferred ones.

**Exit evidence:** all corpus folders contain reviewable records; every proposed
primary input passes the public-access check; methodology contains citations
rather than unsupported assertions; decision-ready options exist for each
shared contract and first pilot peril.

### 2. Shared contracts and physical backbone

After approval, add versioned schemas for sparse events, artifacts, runs,
features, and validation results. Define grid identity, coordinate convention,
missing-data policy, units/time standard, deterministic randomness, checksum
policy, and data-retention layout. Implement the shared ERA5/ERA5-Land feature
cache only after the relevant data decision is accepted.

Define a testable `ClimateState` interface for inter-peril dependence without
inventing a dependence model. The implementation must retain enough metadata to
audit conditioning and reproduce a catalog.

**Exit evidence:** accepted decisions; schemas with contract tests; no dense
global allocation in tests or implementation; deterministic manifest and cache
smoke run using approved public sample data.

### 3. First vertical slice — one approved peril

Choose a pilot only after Phase 1 review; do not assume priority from this plan.
Implement the smallest complete path:

`01 ingest → 02 feature cache → 03 independent validation ingest → historical event representation → baseline frequency/intensity → sparse catalog → validation report`

Implement the physics/statistics baseline first. Any ML addition requires an
explicit baseline comparison, out-of-sample design, tolerance, OOD detector,
and fallback.

**Exit evidence:** reproducible local dry run, versioned manifests, contract
tests, independent validation output, uncertainty statement, and scientific
acceptance review.

### 4. Peril scale-out

Apply the vertical-slice template to tropical cyclone wind, severe convection/
hail, riverine/pluvial flood, wildfire, drought, and coastal inundation. Each
peril receives isolated code, tests, data manifests, validation, and a decision
record before integration. Coupled hazards are modeled only when their shared
data/method decision is accepted.

**Exit evidence per peril:** all Phase 3 evidence plus documented interface
compatibility with the shared grid, ClimateState, sparse catalog, and UQ APIs.

### 5. Multi-peril integration and uncertainty quantification

Integrate approved catalogs through shared contracts, retaining climate-state
conditioning and provenance. Implement outer-loop uncertainty sampling and
cross-peril consistency audits. Demonstrate that aggregation does not turn
sparse events into dense global cubes.

**Exit evidence:** reproducible integrated catalog; co-occurrence diagnostics;
uncertainty decomposition; performance/memory benchmark; independent review.

### 6. Operational hardening and release

Add resumable orchestration, artifact registry/retention, public-data access
monitoring, cloud parity, and a reproducible release bundle. Prepare manuscript,
Zenodo archive, model card, and tagged `v1.0.0` only after validation scope is
accepted.

**Exit evidence:** clean-room reproduction, security review, full validation
report, release provenance, and maintainer sign-off.

## Decision sequence

1. Corpus/data acceptance and pilot-peril selection.
2. Grid, coordinate, sparse-event, manifest, and ClimateState contracts.
3. First-stage data and validation decision.
4. Baseline method acceptance.
5. Peril expansion decisions.
6. Multi-peril dependence/UQ decision.
7. Release scope decision.

## What can run in parallel

Corpus and data work may run in parallel by peril/data family, as may later
peril-local vertical slices. Contracts, shared constants, shared indexes,
dependency files, CI, and release artifacts have one owner at a time. See
`docs/AGENT_OPERATING_MODEL.md` for the concrete lane and handoff model.

## Immediate next action

Start Phase 1 with corpus records and a data-source inventory. Do not add an
ERA5 download stage, grid selection, or peril implementation until that evidence
wave has been reviewed and the corresponding decisions are accepted.
