# GUCM-H project plan (v0.2.0)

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
- **Release gate:** no scientific or model release (hazard outputs, `v1.0.0`)
  is made without independent observational validation, reproducible
  manifests, and a stated uncertainty scope. Engineering and documentation
  tags follow [RELEASE_PROCESS.md](RELEASE_PROCESS.md) and move no research
  gate.

## Work breakdown and exit criteria

### 0. Foundation — complete

The repository has governance, a dry-run orchestrator, local/AWS test gates,
and a sparse-first rule. The remaining foundation work is contract-led and is
scheduled in Phase 2, rather than pre-creating unapproved science modules.

**Exit evidence:** CI and quality gate green; sole `origin` remote; no loss or
excluded-peril code. `main` has carried branch protection since 2026-09-15
(force-push and deletion blocked, enforced for administrators) and, since
2026-10-16, requires the `Python 3.10` and `Python 3.12` CI checks, so
promotion is a pull request merged with a merge commit; see
[RELEASE_PROCESS.md](RELEASE_PROCESS.md).

### 1. Evidence and data inventory

**Status:** complete for the initial, recency, targeted TC-pilot, and Global
Foundation evidence passes; D0/D1/GF0/GF1/GF2/GF3 are accepted, as is the
narrow synthetic/no-primary-data GF4-A rehearsal, whose
[control record has passed](GF4_A_SYNTHETIC_REHEARSAL.md). Decision 0010 accepts the
GF4-DP-01 H01 research design with a hard pre-execution hold. The owner accepted
the exact [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) on 2026-10-04,
and execution is staged: A and B are complete, C (dynamic data, owner-run
downloads) is in progress, and D (the analysis run) is held. H01 precedes GF5 and
every paused regional/peril D2--D7 package, whose support, terms,
independent-validation, and complete-baseline decisions remain open.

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

### 1A. Global Foundation — required before regional/peril pilot design

**Status:** GF0/GF1/GF2/GF3 governance is accepted, and Decision 0006 accepts
only a synthetic/no-primary-data GF4-A rehearsal; its
[control record has passed](GF4_A_SYNTHETIC_REHEARSAL.md). Decision 0010 accepts the
[GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md) as a research
design, with a hard pre-execution hold lifted in stages by the owner-accepted
(2026-10-04) [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md): Stages A
and B are complete, Stage C is in progress, and Stage D is held. Candidate
sources have H01-scoped design roles only, not global product selection. The
accepted global retrospective TC intent remains valid but is paused before its
D2 endpoint choice. Common global variables, reanalysis roles, dependence
research, and regionalization come first for every in-scope peril.

Complete the Global Foundation sequence in
[GLOBAL_FOUNDATION_PLAN.md](GLOBAL_FOUNDATION_PLAN.md):

1. Apply the accepted shared variable ontology and physical-hypothesis/role
   matrix (GF1, Decision 0007), without choosing a source or a production
   feature list.
2. Apply the accepted global reanalysis, specialist, and observation source-
   role controls (GF2, Decision 0008), including final-vintage, terms,
   source-lineage, and validation boundaries; no product or terms conclusion
   is accepted by that governance.
3. Follow the accepted descriptive dependence and regionalization protocol
   (GF3, Decision 0005).
   It must distinguish shared drivers, event footprints, cross-peril mechanisms,
   serial clustering, and cross-region concurrence; it must not create a
   universal correlation matrix or a generative dependence model.
4. The [GF4 package](GF4_CONTROLLED_STUDY_PACKAGE.md) and [passed GF4-A control
   record](GF4_A_SYNTHETIC_REHEARSAL.md) separate the accepted synthetic/no-primary-data
   rehearsal from the H01 research design
   accepted by [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md).
   The design had a hard pre-execution hold; the owner accepted the exact
   [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) on 2026-10-04, and the
   hold is lifted stage by stage (A and B complete, C in progress, D held until
   the Stage C gate and the owner's go-ahead). Neither GF4-A nor H01 design
   acceptance authorizes provider terms, credentials, requests, retrieval,
   cache, analysis/results, a global source product, grid, schema, pipeline,
   GF5, or peril implementation; the manifest governs H01 only, the owner runs
   every provider download, and an AI never uses a credential. Decision
   0011 separately permits only Christopher Melhauser's Earthdata
   account/terms review.
5. Review a versioned Global Context Contract (GF5) that later peril-local
   packages may reference.

**Exit evidence:** accepted GF0 charter; source-agnostic all-peril variable
ontology; comparative reanalysis/source-role audit; accepted GF3 dependence/
regionalization protocol with blocked-validation and uncertainty controls; a
linked all-peril dependency map; and a documented boundary between descriptive
global research and later generative multi-peril/UQ work. These artifacts are
assembled in [the owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md).
No output grid, cache, schema, pipeline, or science-stage work is authorized
by GF1, GF2, GF3, the accepted GF4-A rehearsal, or H01 design acceptance.
Primary data are limited to the H01 retrievals the owner-accepted (2026-10-04)
manifest stages (Stage C in progress; no H01 analysis exists, and Stage D is
held); peril implementation still requires the GF5 handoff and a compatible
accepted D2--D7 package.

### 1B. Pilot decision package — required before implementation

The evidence scan is complete; it is not a data or method authorization. After
D0, any bounded D1 intent, and the accepted all-peril GF5 handoff, prepare one
proposed package in the canonical order in
[the decision register](DECISION_REGISTER.md): endpoint (D2), minimum
provenance/support contract (D3), source-role/access decision (D4),
validation/UQ plan (D5), technical contracts (D6), and a physics/statistics
baseline (D7). D5 and D7 are drafted together because tolerances and fallback
depend on the baseline being evaluated.

**Current TC package:** [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md)
contains the targeted proposal and its no-go gates. It is not an implementation
authorization.

**Hard stop:** do not accept credentials, retrieve primary data, create a
cache, write a schema producer, select a numeric grid, or implement a science
stage until the all-peril GF5 handoff and compatible D2--D7 package are
accepted. Read-only official landing-page, terms, and metadata citation checks
may inform a future D4 audit, but they do not accept provider terms or confer
access authorization.

**Required package artifacts:** a source-lineage map, validation
pre-registration, operational-versus-retrospective/as-of policy, contract test
checklist, and stage charter. Templates and exact acceptance fields are in
[PILOT_DECISION_PACKAGE.md](PILOT_DECISION_PACKAGE.md).

### 2. Shared contracts and physical backbone

After GF5 and a compatible D2--D7 peril-local package are accepted, add versioned schemas for
sparse events, artifacts, runs, features, and validation results. Define grid
identity, coordinate convention, missing-data policy, units/time standard,
deterministic randomness, checksum policy, and data-retention layout.
Do not implement a shared context cache under the present H01 design
acceptance. The H01 manifest governs only its own retained assets and results;
any other non-production artifact would need its own owner-approved execution
manifest, while a production shared cache still requires an accepted GF5 handoff and compatible
peril-local D2--D7 package (including D4). GF4-A never authorizes a cache.
Never assume ERA5 or ERA5-Land is automatically that cache.

Use the accepted Global Context Contract, if one exists, as the semantic input
to any peril-local, testable `ClimateState` metadata interface. It must not
invent an inter-peril dependence model; that decision remains deferred to D10.
Any accepted interface must retain enough metadata to audit conditioning and
reproduce a catalog.

**Exit evidence:** accepted decisions; schemas with contract tests; no dense
global allocation in tests or implementation; deterministic manifest and cache
smoke run using approved public sample data. Contract tests must cover cell
indexing/order and dtypes, duplicate-cell resolution, values/units/missingness,
event IDs/order, schema compatibility, checksums, code/environment/terms/as-of
metadata, parent-manifest lineage, retention path, and RNG algorithm/seed scope.

### 3. First vertical slice — one approved peril

Choose one peril-local vertical slice only after the all-peril GF5 handoff; do
not assume priority from this plan.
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
peril receives isolated code, tests, data manifests, validation, a GF5
context/dependency declaration, and a decision record before integration.
Coupled hazards are modeled only when their shared data/method decision is
accepted.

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

1. Evidence gate (D0), accepted.
2. Accepted Global Foundation charter (GF0), all-peril variable governance
   (GF1), source-role governance (GF2), and dependence/regionalization
   governance (GF3).
3. Retain the passed [synthetic GF4-A control record](GF4_A_SYNTHETIC_REHEARSAL.md)
   and the H01 design. Its exact execution manifest was owner-accepted on
   2026-10-04 and runs in stages (A and B complete, C in progress, D held for
   the Stage C gate and the owner's go-ahead); only later study evidence and
   independent review can inform the Global Context Contract/evidence handoff
   (GF5).
4. Peril-local bounded intent (D1-equivalent; Decision 0002 is the already
   accepted TC branch), then endpoint and minimum provenance/support contract
   (D2--D3).
5. Source-role/access decision (D4).
6. Validation/UQ plan and baseline evaluation plan, drafted together (D5, D7).
7. Peril technical contracts, including grid/schema/manifest (D6).
8. Accept one compatible D2--D7 package, then implement the vertical slice.
9. Optional ML only after validated baseline results (D8), then scale-out,
   multi-peril UQ, and release decisions (D9--D11).

## What can run in parallel

Global Foundation evidence may run in parallel by variable/physical-driver,
reanalysis/source family, dependence methods, and regionalization lanes. Later
peril-local vertical slices can also run in parallel. Contracts, shared
constants, shared indexes, dependency files, CI, and release artifacts have
one owner at a time. See `docs/AGENT_OPERATING_MODEL.md` for the concrete lane
and handoff model.

## Immediate next action

D0/D1/GF0/GF1/GF2/GF3 and synthetic GF4-A are accepted; the GF4-A
[control record has passed](GF4_A_SYNTHETIC_REHEARSAL.md). The
[GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md) is accepted as a
research design by [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md),
and the owner accepted its exact
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) on 2026-10-04. Stages A
and B are complete; Stage C (dynamic data) is in progress: the owner runs every
provider download, and the AI then verifies, freezes ledger `1.1.0`, records the
gate, and stops. Stage D (the analysis run) stays held until that gate and the
owner's go-ahead. Beyond those H01 stages, do not accept provider terms or
credentials, issue requests, retrieve data, create a cache, analyze data,
publish results, select a global product, add a reanalysis download stage,
select a grid, define a schema/pipeline, begin GF5, or implement a peril until
the applicable later gates are satisfied. An AI never uses a credential.
