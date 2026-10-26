# Agent handoff — Cursor, Claude, Codex, and ChatGPT (GUCM-H v0.2.0, in development)

This is the canonical, tracked handoff for a new Cursor, Claude, Codex,
ChatGPT, or human collaborator. It explains the project, the current decision
state, what can safely happen next, and where an agent must stop. It is
intentionally tool-neutral; repository instructions take precedence over a
client's default behavior.

Review baseline: GF1/GF2/GF3 governance and the narrowly synthetic GF4-A
rehearsal are accepted on `develop`; the
[GF4-A synthetic rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md) has passed
its control-only checks. Decision 0010 accepts the GF4-DP-01-H01
research design with a hard pre-execution hold. Its candidate sources have
H01-scoped proposed roles only, not global source acceptance. H01-only owner
terms decisions for OISST, ERA5 and MERRA-2 are recorded, and Decision 0011 permits
only Christopher Melhauser's Earthdata account/terms review. Beyond the stages the owner has authorized in
the execution manifest (A and B complete, C in progress, D held), no data
request, retrieval, cache, analysis, scientific result, GF5, or peril-local
D2--D7 work is authorized.
The [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md),
[lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md), and
[pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) are
documentation-only evidence behind the accepted manifest; they do not resolve
terms, assets, retention, execution, or any later gate.
The [owner pre-execution review package](GF4_DP_01_H01_OWNER_REVIEW.md)
consolidates recorded and remaining owner choices, but is not an execution
acceptance.
The macOS ARM64 [development environment lock](ENVIRONMENT_LOCK.md) was
refreshed on 2026-10-04 (the Stage A lock, SHA-256 `65d50807…1d05`). It is an
engineering reproducibility control only and grants no data or execution
authority. The
version-independent branch/tag/release structure (`main` / `develop` /
annotated `vMAJOR.MINOR.PATCH` tags) is implemented; see
[RELEASE_PROCESS.md](RELEASE_PROCESS.md).
This handoff and its linked live-state documents were consistency-reviewed on
2026-09-29; see [DOCUMENTATION_REVIEW.md](DOCUMENTATION_REVIEW.md). The review
does not remove any owner gate.
Always trust `git status --short --branch` and the current decision register
over a static snapshot when beginning a new task.

No owner-only evidence item remains. On 2026-10-03 the terms rows and the
Decision 0011 Earthdata evidence were recorded, closing that exception, and the
WD retention volume was re-secured and re-verified. The same day, independent
review round 1 returned `revise`. The owner then decided R1 (adopted), R2
(option (b)), and R5 (accepted). The owner confirmed the RONI specifics (2026-10-03) and the RONI terms row
(2026-10-04), and round 2 accepted. **On 2026-10-04 the owner accepted the exact
manifest (section 5): the hold is lifted for Stage A only.** Stage A covers
code and synthetic tests, a new environment lock, and the configuration digest.
Stages B--D each need a recorded gate and the owner's go-ahead. **Stage A was
completed and its gate recorded on 2026-10-05** (end of the manifest). Stage B
was completed on 2026-10-14 (ledger `1.0.0` frozen), Stage C was authorized the
same day and is in progress, and Stage D is held. Stage A listed owner decisions O1--O6 for before Stage D; all six were decided by
2026-10-12 and are recorded in the manifest. An agent must not change those
choices. An agent may prepare supporting documentation or option
sets for any of them, but must not make the choice or perform the action itself. Settled
on 2026-09-15: release `v0.1.0` (see [RELEASE_PROCESS.md](RELEASE_PROCESS.md)),
SHA-256 as the checksum algorithm, the disclosed-conflict reviewer
arrangement, and force-push/deletion protection on `main`. Settled on
2026-09-22: release `v0.1.1` and the full statistical pre-registration, from
the [pre-registration option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md),
recorded in [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3, reviewed (round 2
`accept`), and accepted with the manifest. Settled on 2026-10-01: release `v0.1.2` and the basin/ocean-mask selection
(owner choice 3). The owner explicitly delegated the pick to the AI
contributor, choosing from the
[basin ledger option set](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md), and adopted
the result. It is recorded in the same section. That delegation was specific
to choice 3; it is not a standing permission for an agent to make owner
choices.

## Read this first

1. Read `README.md`, `AGENTS.md`, this guide,
   [Decision 0004](decisions/0004-global-foundation-resequencing.md),
   [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md),
   [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md),
   [Decision 0007](decisions/0007-gf1-global-variable-governance.md),
   [Decision 0008](decisions/0008-gf2-global-source-role-governance.md),
   [Decision 0009](decisions/0009-gf4dp01-package-preparation-authorization.md),
   [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md),
   [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md),
   [the accepted H01 research design](GF4_DP_01_REVIEW_PACKAGE.md),
   [the H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md),
   [the H01 owner pre-execution review package](GF4_DP_01_H01_OWNER_REVIEW.md),
   [the H01 access audit](GF4_DP_01_H01_ACCESS_AUDIT.md),
   [the H01 lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md),
   [the H01 pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md),
   [the development environment lock](ENVIRONMENT_LOCK.md),
   [the latest documentation review](DOCUMENTATION_REVIEW.md),
   `docs/DECISION_REGISTER.md`, and `docs/PLAN.md` in that order.
   Decision 0004 governs all-peril Global Foundation sequencing; 0005 accepts
   GF3 governance and 0006 is limited to synthetic/no-primary-data GF4-A.
   Decisions 0007 and 0008 accept governance only; 0009 permits preparation of
   H01 review documents, while 0010 accepts H01's research design subject to a
   hard pre-execution hold. Decision 0011 is limited to the owner's Earthdata
   account/terms review and is not a data action. Candidate sources retain
   H01-scoped proposed roles only. Use the manifest's records to prepare Stage C
   and stop at the Stage C gate; do not infer execution authority. Read
   [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md) only when
   working on the retained TC branch; it is paused and not the current work
   authorization.
2. Read task-specific docs: `docs/ARCHITECTURE.md` for contracts,
   `docs/AGENT_OPERATING_MODEL.md` for parallel work,
   `docs/DATA_AVAILABILITY.md` for data, and `docs/research_corpus/README.md`
   for research work. Before any regional/peril proposal, read
   `docs/PERIL_DEPENDENCY_MAP.md`.
3. Inspect `git status --short --branch` before editing. Treat existing changes
   as belonging to the current collaborator unless ownership is explicit.
4. State the task boundary, files you will own, evidence required, and the
   condition requiring an owner decision before making changes.

## Project snapshot

| Item | Current state |
|---|---|
| Version / branch | `0.2.0` in development (last tag `v0.1.2`; the `v0.2.0` tag follows the Stage C gate and is the owner's call) / `develop` (releases are `vX.Y.Z` tags on `main`) |
| Current project phase | Phase 1 evidence complete; D1 retained; GF0/GF1/GF2/GF3 governance and H01 research design accepted; GF4-A synthetic control rehearsal passed with no data |
| Implemented pipeline | Stage `0: bootstrap` only in `run_pipeline`; no peril science exists. The H01 Stage A analysis package `scripts/h01` exists, and Stage C tooling (`scripts/h01_stage_c.py`, `scripts/h01_stage_c_fetch.sh`) is in progress |
| Development environment | Immutable macOS ARM64 Conda lock available (refreshed 2026-10-04, the Stage A lock); verify its hash before use and do not mistake it for H01 approval |
| Immediate objective | H01 Stage C (authorized 2026-10-14). OISST and MERRA-2 are downloaded and verified (2026-10-21); the ERA5 winds are the one outstanding item (on 2026-10-26 the CDS showed no such job, so the request has not been submitted; the owner submits it, then saves the file). Then plan, freeze ledger `1.1.0`, record the Stage C gate, and stop for the Stage D go-ahead. Never use a credential. Steps: [NEXT_STEPS.md](NEXT_STEPS.md) |
| AI credit | `theonlymuffinbot` |
| Scientific authority | Christopher Melhauser |
| Remote | Only `origin` → `cmelhauser/global-unified-cat-model` |
| Branch / tag structure | `main` trunk, `develop` active, topic branches off `develop`; versions exist only as annotated `vX.Y.Z` tags on `main`. See [RELEASE_PROCESS.md](RELEASE_PROCESS.md) |

For manuscript and report attribution, `theonlymuffinbot` means the composite
AI collaboration spanning Anthropic Claude Opus 5, Opus 5.5, Sonnet 5, and Sonnet 5.5, OpenAI GPT-5.6 Terra and
Sol, the Cursor coding assistant, and xAI Grok 4.5 models. Use the [reusable attribution statement](MANUSCRIPT_ATTRIBUTION.md);
Christopher Melhauser remains the scientific/accountability identity.

The repository provides a quality gate and CI workflow, but a historical green
result is not evidence for the current SHA. Verify the current branch's local
gate and CI status before relying on it. Neither result authorizes choosing a
grid, downloading production data, or starting a peril stage: those actions
remain behind the research and decision gates.

## Decision state — read this correctly

| Record / gate | Current state | Meaning for a new agent |
|---|---|---|
| Decision 0001 / D0 | Accepted | The evidence base is sufficient to prepare decision drafts, not to implement science. |
| Decision 0002 / D1-TC | Accepted, TC-only | Retained TC local-wind design intent; it is not a prerequisite for other perils or Global Foundation work. |
| Decision 0003 / TC D2--D7 | Proposed and paused | Preserve its evidence/no-go findings; do not resume it before GF5. |
| Decision 0004 / GF0 | Accepted for all six perils | Governs current work: global variables, source roles, dependence research, and regionalization come first. |
| GF1 | Accepted governance | [Decision 0007](decisions/0007-gf1-global-variable-governance.md) accepts source-agnostic physical-variable and leakage guardrails only; it selects nothing. |
| GF2 | Accepted governance | [Decision 0008](decisions/0008-gf2-global-source-role-governance.md) accepts source-role, terms, vintage, and lineage guardrails only; it selects and accepts nothing. |
| GF3 | Accepted governance | [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md) permits no source, data, code, numerical result, or method selection. |
| GF4-A | Accepted, scope-limited; control record passed | [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md) permits synthetic/no-primary-data process checks only. The [GF4-A synthetic rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md) passed its fixed control checks and provides no data or science authority. |
| GF4-DP-01 | H01 research design accepted; hard pre-execution hold | [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts the [H01 design](GF4_DP_01_REVIEW_PACKAGE.md), not execution. Candidate source roles are proposed within H01 only; H01-only OISST, ERA5 and MERRA-2 owner terms decisions are recorded and [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) permits only the owner's Earthdata account/terms review. The [owner review](GF4_DP_01_H01_OWNER_REVIEW.md), [access](GF4_DP_01_H01_ACCESS_AUDIT.md), [lineage](GF4_DP_01_H01_LINEAGE_AUDIT.md), [design-lock](GF4_DP_01_H01_EXECUTION_DESIGN.md), and [dated development lock](ENVIRONMENT_LOCK.md) support—but do not complete—the [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md). The owner accepted the manifest on 2026-10-04: Stage A and B complete, Stage C in progress, and the hold applies to Stage D (needs the Stage C gate and the owner's go-ahead). |
| GF5 + peril-local D2--D7 | Deferred | Required together before any peril data retrieval, cache, grid, schema, or science implementation. |

No record globally selects a reanalysis, data source or product, feature list,
grid, hazard endpoint, validation route, regional model, or cross-peril
generative dependence model. H01 has candidate source roles in its accepted
research design, but those roles are proposed and H01-scoped only. The recorded
H01-only OISST, ERA5 and MERRA-2 owner terms decisions and Decision 0011's narrowly scoped
Earthdata account/terms review do not authorize data retrieval, cache,
analysis, scientific result, GF5 handoff, or peril-local D2--D7 work. Neither
GF4-A nor H01 design acceptance changes that state.

## Non-negotiable scope

- Use public/open data only. Record source, licence/terms, access method, and
  citation before proposing it as a primary input.
- Deliver hazard only. Do not add exposure, vulnerability, MDR, financial loss,
  policy, or treaty code.
- Exclude earthquake, tsunami, and volcanic eruption.
- Store events sparsely as `(rows, cols, vals)`; never materialize a dense
  global event cube.
- Keep grid and physical constants in `scripts/_config.py` only.
- Do not invent citations or present a candidate source as an accepted method.
- Build physics/statistics baselines before ML. ML needs a baseline, OOS split,
  tolerance, OOD detector, and fallback.
- Do not commit secrets, credentials, downloaded source data, or generated
  artifacts. Use environment variables for credentials.

## Do next — H01 Stage C (authorized 2026-10-14): ERA5, then the gate

Stage C was authorized on 2026-10-14 (the manifest's "Stage C go-ahead"). The
AI wrote all 16 223 request records and prepared the fetch lists and script (the
manifest's "Stage C progress record"). The owner downloaded all 15,706 OISST
days and 516 MERRA-2 months, and the AI verified both on 2026-10-21. An AI never
uses a credential and runs no provider request (the AI's public OISST fetch on
2026-10-21 is disclosed in the manifest, Stage C gate disclosure 4). What is left,
in order (the full list is [NEXT_STEPS.md](NEXT_STEPS.md)):
1. **The owner submits and saves the ERA5 winds** (CDS web form, record
   `era5-winds-request-v1`; not yet submitted as of 2026-10-26) and sends the request ID, the submitted
   and completed times, and the file path.
2. **The AI then** runs `python -m scripts.h01_stage_c verify-era5` (checking
   every message is `expver 0001`), `plan OUT`, and
   `python -m scripts.h01.runner --stage-c PLAN` to freeze ledger `1.1.0`; runs
   `compare-ledgers` (the ERA5 and MERRA-2 entries must equal ledger `1.0.0`'s)
   and the operator step 1 checks over the study period; computes the OISST
   static water set; and records the Stage C gate. The owner decided on
   2026-10-14 that `L-RONI-01` and the ERSST.v6 attribution close at this gate,
   and that the named AI reviewer, with an adversarial agent panel, reviews the
   Stage D outputs.
3. Stop for the Stage D go-ahead. A Stage D plan binds ledger `1.1.0`'s digest
   and the `source_sha256` of the Stage A gate record (revision A.5,
   `0be2d5c7…03bd`). Open at the Stage C gate: `L-OI-02`,
   `L-E5-02`, `L-OI-04`, `L-RONI-01`, and the ERSST.v6 attribution details.

As of 2026-10-14 the owner's CDS session was signed in in the built-in browser
pane. An agent never signs out, and the owner may.

Never use a credential or read `.env`. Every other workstream below stays
held.

| Workstream | Required deliverable | Must not do |
|---|---|---|
| GF1 | Apply accepted source-agnostic physical-hypothesis, support, leakage, and prohibited-role guardrails to future proposals | Select a variable/product, feature list, predictor, grid, or peril method |
| GF2 | Apply accepted source-role, terms, vintage, lineage, and independence guardrails to future proposals | Promote a source, accept terms/credentials outside the narrow Decision 0011 action, retrieve data, or claim independence by provider name alone |
| GF3 | Accepted governance: apply its named mechanisms, anomaly/trend controls, blocked tests, tail diagnostics, uncertainty, and regional crosswalk rules only in a later authorized study | Produce a raw global correlation matrix, causal claim, copula, joint generator, or peril model |
| GF4-A | [Passed synthetic control record](GF4_A_SYNTHETIC_REHEARSAL.md): demonstrably synthetic, no-primary-data manifest, chunk/tile budget, split/purge, multiplicity, resume, and no-dense checks | Retrieve or analyze primary data; select/promote sources; create a cache/grid/schema/pipeline; claim a scientific result; advance GF5 or a peril package |
| GF4-DP-01 Stage C | The owner runs every provider download (the AI's public OISST fetch on 2026-10-21 is disclosed in the manifest, Stage C gate disclosure 4); the AI verifies the files, freezes ledger `1.1.0`, records the Stage C gate, then stops | Use a credential or run a provider request; start Stage D before the Stage C gate and the owner's go-ahead; treat the companion records as asset/execution approval; accept provider terms/credentials outside the narrow Decision 0011 action; retrieve/analyze data; create a cache/grid/schema/pipeline; claim a result; advance GF5 or a peril package |
| Integrator | Maintain the accepted decision, H01 design, and execution manifest; record the Stage C gate, then stop | Let parallel researchers edit shared plans, indexes, decision records, or methodology |

### Traffic light

| Allowed now | Stop and request an owner/integrator decision |
|---|---|
| Read public papers, provider landing pages, terms, and metadata; owner-run Stage C downloads; AI verification and records; add a scoped corpus card or isolated audit memo; perform only the synthetic GF4-A checks stated in Decision 0006; Christopher may perform only the Decision 0011 Earthdata account/terms review | Provider credentials/terms acceptance outside Decision 0011; primary-data retrieval or analysis; cache or artifact creation; numerical grid; schema writer; peril code; source/method/validation selection; H01 Stage D (the analysis run) before the Stage C gate and the owner's go-ahead; GF5 or peril-local D2--D7 work; publication or push without authority |

GF4-A is the narrow exception for synthetic controls only. Decision 0010
accepts H01's research design; the hard pre-execution hold now applies to
Stage D. Recording the Stage C gate is the final bounded task in this sequence;
record it and stop. Peril work still requires an
accepted GF5 Global Context Contract **and** a compatible, accepted peril-local
D2--D7 package.

The [GF4 controlled-study package](GF4_CONTROLLED_STUDY_PACKAGE.md),
[accepted H01 research design](GF4_DP_01_REVIEW_PACKAGE.md), and its three
companion audit/lock records distinguish the accepted GF4-A rehearsal and H01
design from data-bearing execution; agents
must not infer data access from any of them. The
[H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) authorizes only the
stages the owner has recorded in it.

## Repository map and ownership

| Location | Purpose | Ownership rule |
|---|---|---|
| `docs/research_corpus/<lane>/` | Evidence cards and source notes | One researcher per lane |
| `docs/DATA_AVAILABILITY.md` | Controlled public-data inventory | Single writer; others submit findings |
| `docs/decisions/` | Proposed/accepted decisions | Integrator drafts; owner accepts |
| `docs/methodology.md` | Method status, cited options, and accepted methods | Single writer; only accepted methods may be stated as selected |
| `schemas/vN/` | Versioned machine-readable contracts | Single writer plus contract review |
| `scripts/_config.py`, `run_pipeline.py` | Shared constants and orchestration | Single writer |
| `scripts/h01/*.py`, `scripts/h01_stage_c.py`, `scripts/h01_stage_c_fetch.sh` | H01 analysis package, Stage C verifier, and the owner's fetch script | Single writer. `scripts/__init__.py`, `scripts/_config.py`, `scripts/_logging.py`, and `scripts/h01/*.py` are the frozen source set bound by digest into the Stage D plan: do not edit it without an owner-approved Stage A revision |
| `scripts/stages/`, `scripts/perils/` | Approved implementation only | Peril owner after approval |
| `tests/contracts/`, `tests/integration/` | Contract and opt-in smoke tests | Offline by default |
| `aws/` | Execution adapter only | No scientific logic |

## Phase 1 and Global Foundation work packages

The initial and recency work packages below are complete. Reopen a lane only
for a bounded, authorized evidence correction or update; it produces evidence,
not production code.

| ID | Task | Allowed write scope | Required result |
|---|---|---|---|
| R1 | Tropical cyclone evidence | `docs/research_corpus/tc/` | Open sources, data roles, method options, validation implications |
| R2 | Severe convection/hail evidence | `docs/research_corpus/hail/` | Same evidence card set |
| R3 | Flood evidence | `docs/research_corpus/flood/` | Riverine/pluvial separation where justified |
| R4 | Wildfire evidence | `docs/research_corpus/wildfire/` | Method/data/validation cards |
| R5 | Drought evidence | `docs/research_corpus/drought/` | Method/data/validation cards |
| R6 | Coastal evidence | `docs/research_corpus/coastal/` | Inundation/SLR context and validation cards |
| R7 | Shared dependence/UQ/ML governance | `shared/`, `governance/` corpus lanes | Evidence for contracts and governance choices |
| R8 | Data-access audit | Findings only; no shared-index edit | Complete an audit memo for integrator promotion review |

Each evidence card follows `docs/research_corpus/README.md`. The integrator
updates the literature review and data inventory, prepares options in
`docs/decisions/`, and requests the owner's decision. Stop there; do not begin
implementation on an assumed approval.

### Global Foundation evidence packages — H01 design accepted; pre-execution hold

The owner accepted a large-scale-first sequence for every in-scope peril in
[Decision 0004](decisions/0004-global-foundation-resequencing.md). Decisions
0005, 0007, and 0008 accept GF3/GF1/GF2 governance, and Decision 0006 accepts
only a synthetic, no-primary-data GF4-A rehearsal. Decision 0010 accepts the
[H01 research design](GF4_DP_01_REVIEW_PACKAGE.md) with a hard pre-execution
hold. Its candidate source roles are H01-scoped and proposed only; no provider
terms or credentials are accepted. The owner accepted the manifest on
2026-10-04; the bounded work now is Stage C (OISST and MERRA-2 are downloaded and
verified; the ERA5 file is outstanding; then the AI records the Stage C gate),
then stop:

| ID | Task | Allowed write scope | Required result |
|---|---|---|---|
| GF1-E | Global variable/driver evidence | Complete; correction-only corpus card or memo | Physical hypothesis, role, support, lags, confounders, and leakage boundary |
| GF2-E | Reanalysis/specialist source audit | Complete; correction-only audit memo or exclusive card | Terms, vintage, lineage, source role, uncertainty, and validation limits |
| GF3-E | Dependence methods/regionalization evidence | Complete; governed by Decision 0005 | Anomaly/trend, blocking, tail, multiplicity, nonstationarity, and regional transfer controls |
| GF4-A | Synthetic rehearsal | [Passed control record](GF4_A_SYNTHETIC_REHEARSAL.md) under Decision 0006 | No scientific result or data access |
| GF4-DP-01 | Accepted H01 research design; manifest accepted 2026-10-04; Stage D held | Prepare and verify Stage C under the [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md), using [access](GF4_DP_01_H01_ACCESS_AUDIT.md), [lineage](GF4_DP_01_H01_LINEAGE_AUDIT.md), and [design-lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) evidence | Record the Stage C gate, then stop; no Stage D analysis, scientific result, GF5, or peril work |
| GF-peril | All-peril dependency integration | Complete; corrections need integrator assignment | Shared context, regionalization, validation, and conditional cross-peril boundaries for all six perils |
| GF-review | Independent foundation review | Findings only | Verify no universal truth/correlation/cause claim or hidden grid/data authorization before an owner response |

The integrator alone updates the Global Foundation plans, data indexes,
methodology, decision register, and owner prompt. The accepted H01 design is
[GF4_DP_01_REVIEW_PACKAGE.md](GF4_DP_01_REVIEW_PACKAGE.md); the
[owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md) remains supporting
evidence. Corrections remain documentation/evidence tasks only. GF4-A is not a
data-bearing study, and H01 design acceptance is not H01 execution. Neither
permits a production cache, analysis, scientific result, GF5 handoff, or hazard
implementation.

## Client-specific operating notes

These notes do not replace the common rules above.

### Cursor

- Start with the repository state and this tracked handoff. The project has no
  Cursor-only policy files; use the same tracked instructions and checks as
  every other client.
- Run `./scripts/quality_gate.sh` yourself before every commit. An editor
  integration or a pre-commit hook is never proof that the full gate ran.
- Do not use a background agent to edit a file owned by the integrator or an
  agent with an active exclusive lane.

### Claude

- Use `AGENTS.md` and this tracked handoff as the project instructions. The
  repository intentionally does not track a root `CLAUDE.md`; do not make an
  ignored personal file the source of project policy.
- If the environment does not provide a writable worktree, shell, or git
  authority, return scoped findings or a proposed patch and state that no
  execution, test, commit, or push occurred.

### Codex

- Read `AGENTS.md` and this handoff before acting, and treat the current
  decision register and `git status --short --branch` as authoritative over
  conversation history or a stale task summary.
- Use repository-local instructions and the full quality gate before every
  commit. Do not create a data action, account action, or remote side effect
  unless the owner has explicitly authorized that exact action; Decision 0011
  is limited to Christopher Melhauser's personal Earthdata account/terms
  review.

### ChatGPT

- Attach or paste this handoff, `AGENTS.md`, the current `git status`, and the
  task boundary when starting a fresh chat.
- If shell/git access is unavailable, limit the result to review, citations,
  and proposed diffs. Do not represent suggested commands as completed work.

### All clients

- Do not claim a test, commit, push, data retrieval, or decision acceptance
  occurred unless it actually occurred and can be reported.
- Do not publish, push, alter remotes, accept terms, or use credentials without
  explicit authority from the owner or the task that grants it.

## Known review findings and maintenance boundary

These findings do not authorize a change by themselves. Treat each as a
separate bounded maintenance task after the owner/integrator assigns it.

- **Containerization is deferred.** No Docker delivery surface is maintained
  during the research-first substrate phase. A later operational task must
  design, test, and document a container release path before relying on one.
- **The pre-commit configuration is opt-in.** `.pre-commit-config.yaml` exists,
  but a fresh clone may have no installed native git hook. The quality gate is
  mandatory regardless of client or hook availability.
- **Policy checks are structural, not a scientific acceptance engine.** The
  local checker verifies files, phrases, links, corpus indexing, and version
  parity; an integrator/reviewer must still check GF gates, science claims,
  lineage, and owner acceptance.
- **Release packaging is deferred.** Editable source-tree use works, but the
  current wheel discovery covers only the AWS adapter and does not expose the
  core pipeline runner. Add an install-from-wheel smoke test before treating a
  packaged release as ready.
- **Logging needs reconciliation before provenance-bearing runs.** The shared
  logger returns an existing logger without adding a newly requested file
  handler. Resolve that order-dependent behavior before materialized logs are
  relied on as science provenance.

## Implementation protocol after approval

1. Reference the accepted GF5 context-contract version, the
   [peril dependency map](PERIL_DEPENDENCY_MAP.md) boundary, and the compatible
   accepted D2--D7 peril-local package in the task and commit message.
2. Add the smallest end-to-end slice, including manifest/provenance and sparse
   behavior; do not pre-build future stages.
3. Add or update offline unit/contract tests and user/operator documentation.
4. Run focused tests while iterating, then the full gate:

   ```bash
   ./scripts/quality_gate.sh
   python3 run_pipeline.py --dry-run
   PYTHONPATH=aws python3 aws/run_pipeline_aws.py --dry-run
   ```

5. Confirm `git diff --check` and `git status --short` before staging.
6. Never use `--no-verify` unless Christopher Melhauser explicitly directs it.

## Parallel-agent coordination

- Give every agent one observable deliverable, exclusive file ownership,
  required evidence, and a stop condition.
- Do not run concurrent edits to shared indexes, contracts, configuration, CI,
  dependency files, or plans. The integrator is their single writer.
- Keep research, implementation, and review separate. Research gathers evidence;
  implementation works only from an accepted GF5 handoff plus a compatible
  accepted peril-local package; review reports findings.
- Review citations, public-data status, sparse safety, tests, and documentation
  before integration.
- Use `docs/AGENT_OPERATING_MODEL.md` for recommended waves and task templates.

## Handoff format

Leave the next collaborator a concise handoff with:

```text
Objective completed / remaining:
Files changed and ownership:
Decision or corpus evidence used:
Commands run and results:
Open risks, assumptions, or owner decisions required:
Recommended next bounded task:
```

If blocked by a method, source licence, validation design, grid, shared schema,
or credentials decision, stop and request direction rather than guessing.

## Commit and push protocol — only when authorized

When the owner or task explicitly authorizes a commit/push, use the active
branch unless the owner requests a new `codex/<topic>` branch. Commit only a
coherent, tested change. Before committing, run the quality gate; after
committing, verify the branch and push only to `origin`:

```bash
git status --short --branch
pre-commit install  # optional extra local guard after dev dependencies exist
./scripts/quality_gate.sh
git add <explicit paths>
git commit -m "docs: describe change"
git push origin HEAD
```

The only pull request against `main` is the promote PR in
[RELEASE_PROCESS.md](RELEASE_PROCESS.md); otherwise follow the active-branch
workflow in `CONTRIBUTING.md`. Do not add remotes or
change remote URLs.

## Definition of ready

This handoff is ready when a new agent can identify the current phase, avoid
scope violations, select an isolated evidence-maintenance, synthetic GF4-A, or
H01 Stage C task, and know exactly when to stop. The evidence
and recency passes are complete, and
[Decisions 0001](decisions/0001-phase-1-evidence-gate.md),
[0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md) (TC-local),
[0004](decisions/0004-global-foundation-resequencing.md),
[0005](decisions/0005-gf3-descriptive-dependence-governance.md),
[0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md),
[0007](decisions/0007-gf1-global-variable-governance.md),
[0008](decisions/0008-gf2-global-source-role-governance.md),
[0009](decisions/0009-gf4dp01-package-preparation-authorization.md), and
[0010](decisions/0010-gf4dp01-h01-design-acceptance.md), and
[0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) are accepted
within their stated limits. The [GF4-A synthetic rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md)
has passed only its synthetic process controls. [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md)
remains paused/non-authorizing. The immediate safe goal is H01 Stage C under the owner-accepted
[H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md): OISST and MERRA-2 are
done; once the owner has saved the ERA5 file, the AI verifies it, freezes ledger
`1.1.0`, records the Stage C gate, and stops. Stage D, GF5, and peril-local D2--D7 work remain out of scope until
their own gates.
