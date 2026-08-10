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

**Exit evidence:** CI and quality gate green; sole `origin` remote; no loss or
excluded-peril code. Branch-protection/review settings require separate host
configuration verification before any release; they are not inferred from this
repository alone.

### 1. Evidence and data inventory

**Status:** complete for the initial, recency, and targeted TC-pilot evidence
passes; D0/D1 are accepted. The TC D2--D7 proposal is intentionally blocked on
support, terms, independent-validation, and complete-baseline decisions.

Run the parallel evidence wave described in the agent operating model.

1. Create corpus records for shared multi-peril topics, each in-scope peril,
   and scientific/ML governance.
2. Build the data inventory with product identifiers, publisher, access route,
   licence/terms, native coverage, update behavior, intended role, and citation.
3. Separate inputs, calibration data, and independent validation data. No
   observational data may silently serve two roles without a documented split.
4. Draft each peril's method options, validation design, and uncertainty
   taxonomy; record rejected sources/options as well as preferred ones. See
   `docs/VALIDATION_PRE_SPECIFICATION.md` and `docs/UNCERTAINTY_TAXONOMY.md`.

**Exit evidence:** all corpus folders contain reviewable records using
`docs/RESEARCH_PROTOCOL.md`; every lead has a recorded public-access/terms
status (including screen-outs); methodology contains citations rather than
unsupported assertions; and decision-ready options exist for each shared
contract and first pilot peril. Only the exact products selected for a pilot
must pass the full access, licence, provenance, and manifest review before
they can become accepted sources/retrieval authorizations.

### 1A. Pilot decision package — required before implementation

The evidence scan is complete; it is not a data or method authorization. After
D0 and a bounded D1 intent, prepare one proposed package in the canonical
order in [the decision register](DECISION_REGISTER.md): endpoint (D2), minimum
provenance/support contract (D3), source-role/access decision (D4),
validation/UQ plan (D5), technical contracts (D6), and a physics/statistics
baseline (D7). D5 and D7 are drafted together because tolerances and fallback
depend on the baseline being evaluated.

**Current TC package:** [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md)
contains the targeted proposal and its no-go gates. It is not an implementation
authorization.

**Hard stop:** do not accept credentials, retrieve primary data, create a
cache, write a schema producer, select a numeric grid, or implement a science
stage until the compatible D2--D7 package is accepted. Official landing-page,
terms, and metadata checks remain permissible research activity before D4.

**Required package artifacts:** a source-lineage map, validation
pre-registration, operational-versus-retrospective/as-of policy, contract test
checklist, and stage charter. Templates and exact acceptance fields are in
[PILOT_DECISION_PACKAGE.md](PILOT_DECISION_PACKAGE.md).

### 2. Shared contracts and physical backbone

After the D2--D7 pilot package is accepted, add versioned schemas for sparse
events, artifacts, runs, features, and validation results. Define grid identity,
coordinate convention, missing-data policy, units/time standard, deterministic
randomness, checksum policy, and data-retention layout. Implement the shared
ERA5/ERA5-Land feature cache only after D4 is part of a compatible accepted
D2--D7 package.

Define a pilot-local, testable `ClimateState` metadata interface only if D6
needs it. It must not invent an inter-peril dependence model; that decision is
deferred to D10. Any accepted interface must retain enough metadata to audit
conditioning and reproduce a catalog.

**Exit evidence:** accepted decisions; schemas with contract tests; no dense
global allocation in tests or implementation; deterministic manifest and cache
smoke run using approved public sample data. Contract tests must cover cell
indexing/order and dtypes, duplicate-cell resolution, values/units/missingness,
event IDs/order, schema compatibility, checksums, code/environment/terms/as-of
metadata, parent-manifest lineage, retention path, and RNG algorithm/seed scope.

### 3. First vertical slice — one approved peril

Choose a pilot only after Phase 1 review; do not assume priority from this plan.
Before implementation, publish a non-authorizing stage charter naming each
stage ID, input/output contract, owner, prerequisite decision, manifest, and
test gate. The first vertical slice must then implement this smallest complete
path (these are workflow steps, not pre-approved stage IDs):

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

The canonical dependency order is maintained in
[DECISION_REGISTER.md](DECISION_REGISTER.md):

1. Evidence gate and bounded pilot intent (D0--D1).
2. Pilot endpoint and minimum provenance/support contract (D2--D3).
3. Source-role/access decision (D4).
4. Validation/UQ plan and baseline evaluation plan, drafted together (D5, D7).
5. Pilot technical contracts, including grid/schema/manifest (D6).
6. Accept one compatible D2--D7 package, then implement the vertical slice.
7. Optional ML only after validated baseline results (D8), then scale-out,
   multi-peril UQ, and release decisions (D9--D11).

## What can run in parallel

Corpus and data work may run in parallel by peril/data family, as may later
peril-local vertical slices. Contracts, shared constants, shared indexes,
dependency files, CI, and release artifacts have one owner at a time. See
`docs/AGENT_OPERATING_MODEL.md` for the concrete lane and handoff model.

## Immediate next action

D0/D1 are accepted. Resolve D2 for the TC pilot: select an open-ocean
validation-first footprint support or retain all-surface scope pending a
separate land-wind validation route. Do not add an ERA5 download stage, grid
selection, or peril implementation until a compatible D2--D7 package is
accepted.
