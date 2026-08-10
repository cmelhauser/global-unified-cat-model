# Agent handoff — Cursor, Claude, and ChatGPT (GUCM-H v0.0.1)

This is the canonical, tracked handoff for a new Cursor, Claude, ChatGPT, or
human collaborator. It explains the project, the current decision state, what
can safely happen next, and where an agent must stop. It is intentionally
tool-neutral; repository instructions take precedence over a client's default
behavior.

Review baseline: GF3 governance and the narrowly synthetic GF4-A rehearsal are
accepted on `v0.0.1`. GF1/GF2 remain proposed, data-bearing GF4-DP-01 is
blocked, and GF5 is deferred.
Always trust `git status --short --branch` and the current decision register
over a static snapshot when beginning a new task.

## Read this first

1. Read `README.md`, `AGENTS.md`, this guide,
   [Decision 0004](decisions/0004-global-foundation-resequencing.md),
   [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md),
   [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md),
   `docs/DECISION_REGISTER.md`, and `docs/PLAN.md` in that order.
   Decision 0004 governs all-peril Global Foundation sequencing; 0005 accepts
   GF3 governance and 0006 is limited to synthetic/no-primary-data GF4-A. Read
   [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md) only
   when working on the retained TC branch; it is paused and not the current
   work authorization.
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
| Version / branch | `0.0.1` / `v0.0.1` |
| Current project phase | Phase 1 evidence complete; D1 retained; GF0/GF3 accepted; GF4-A accepted only as a synthetic, no-data rehearsal |
| Implemented pipeline | Stage `0: bootstrap` only; no peril science exists |
| Immediate objective | Resolve GF1 variables and GF2 source-role/terms governance, then prepare an exact GF4-DP-01 package; every D2 is paused; do not implement |
| AI credit | `theonlymuffinbot` |
| Scientific authority | Christopher Melhauser |
| Remote | Only `origin` → `cmelhauser/global-unified-cat-model` |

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
| GF1 | Proposed | Owner must accept, revise, or defer the source-agnostic variable/physical-hypothesis matrix. |
| GF2 | Proposed | Owner must accept, revise, or defer the source-role, terms, vintage, and lineage policy. |
| GF3 | Accepted governance | [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md) permits no source, data, code, numerical result, or method selection. |
| GF4-A | Accepted, scope-limited | [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md) permits synthetic/no-primary-data process checks only. |
| GF4-DP-01 | Requested and blocked | Requires GF1/GF2 resolution plus an exact source/terms/lineage/`GF3-H-ID`/manifest/holdout package before owner review. |
| GF5 + peril-local D2--D7 | Deferred | Required together before any peril data retrieval, cache, grid, schema, or science implementation. |

No record currently selects a reanalysis, data source, feature list, grid,
hazard endpoint, validation route, regional model, or cross-peril generative
dependence model. GF4-A may not change that state.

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

## Do next — resolve GF1/GF2, then prepare GF4-DP-01

The next scientific action is **not** a model or a data download. Present the
remaining GF1/GF2 choices in the
[all-peril owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md) and record
only an explicit owner response. The package was integrated from the existing
corpus, protocols, data audits, and
[peril dependency map](PERIL_DEPENDENCY_MAP.md):

| Workstream | Required deliverable | Must not do |
|---|---|---|
| GF1 | Source-agnostic variable/physical-hypothesis matrix for all six perils: role, support, lag/window, confounders, leakage boundary, and prohibited role | Select a product, feature list, predictor, grid, or peril method |
| GF2 | Comparative role/terms/vintage/lineage audit for candidate reanalysis, specialist, and observation families | Promote a source, accept terms/credentials, retrieve data, or claim independence by provider name alone |
| GF3 | Accepted governance: apply its named mechanisms, anomaly/trend controls, blocked tests, tail diagnostics, uncertainty, and regional crosswalk rules only in a later authorized study | Produce a raw global correlation matrix, causal claim, copula, joint generator, or peril model |
| GF4-A | Synthetic process rehearsal: test only demonstrably synthetic, no-primary-data fixtures/inputs, manifests, chunk/tile budget logic, split/purge handling, multiplicity workflow, and no-dense safeguards | Retrieve or analyze primary data; select/promote sources; create a cache/grid/schema/pipeline; claim a scientific result; advance GF5 or a peril package |
| Integrator | Record GF1/GF2 owner responses, then prepare the exact GF4-DP-01 package or an evidence correction | Let parallel researchers edit shared plans, indexes, decision records, or methodology |

### Traffic light

| Allowed now | Stop and request an owner/integrator decision |
|---|---|
| Read public papers, provider landing pages, terms, and metadata; add a scoped corpus card or isolated audit memo; perform only the synthetic GF4-A checks stated in Decision 0006 | Credentials/terms acceptance; primary-data retrieval; cache or artifact creation; numerical grid; schema writer; peril code; source/method/validation selection; data-bearing GF4-DP work; decision acceptance; publication or push without authority |

GF4-A is the narrow exception for synthetic controls only. A data-bearing GF4
study requires a separately accepted GF4-DP-01 package after GF1/GF2 resolve.
Peril work still requires an accepted GF5 Global Context Contract **and** a
compatible, accepted peril-local D2--D7 package.

The [GF4 controlled-study package](GF4_CONTROLLED_STUDY_PACKAGE.md) distinguishes
the accepted GF4-A rehearsal from the blocked data-bearing GF4-DP-01 study;
agents must not infer data access from either the request or the rehearsal.

## Repository map and ownership

| Location | Purpose | Ownership rule |
|---|---|---|
| `docs/research_corpus/<lane>/` | Evidence cards and source notes | One researcher per lane |
| `docs/DATA_AVAILABILITY.md` | Controlled public-data inventory | Single writer; others submit findings |
| `docs/decisions/` | Proposed/accepted decisions | Integrator drafts; owner accepts |
| `docs/methodology.md` | Method status, cited options, and accepted methods | Single writer; only accepted methods may be stated as selected |
| `schemas/vN/` | Versioned machine-readable contracts | Single writer plus contract review |
| `scripts/_config.py`, `run_pipeline.py` | Shared constants and orchestration | Single writer |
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

### Global Foundation evidence packages — GF3/GF4-A accepted; GF1/GF2 pending

The owner accepted a large-scale-first sequence for every in-scope peril in
[Decision 0004](decisions/0004-global-foundation-resequencing.md). Decision
0005 accepts GF3 governance and Decision 0006 accepts only a synthetic,
no-primary-data GF4-A rehearsal. These remain documentation/evidence tasks;
a later data-bearing GF4-DP authorization is needed to begin a controlled
global numerical study:

| ID | Task | Allowed write scope | Required result |
|---|---|---|---|
| GF1-E | Global variable/driver evidence | Complete; correction-only corpus card or memo | Physical hypothesis, role, support, lags, confounders, and leakage boundary |
| GF2-E | Reanalysis/specialist source audit | Complete; correction-only audit memo or exclusive card | Terms, vintage, lineage, source role, uncertainty, and validation limits |
| GF3-E | Dependence methods/regionalization evidence | Complete; governed by Decision 0005 | Anomaly/trend, blocking, tail, multiplicity, nonstationarity, and regional transfer controls |
| GF4-A | Synthetic rehearsal | Authorized by Decision 0006 | Control/reproducibility memo; no scientific result or data access |
| GF4-DP-01 | Data-bearing study | Blocked | Exact package after GF1/GF2 resolution |
| GF-peril | All-peril dependency integration | Complete; corrections need integrator assignment | Shared context, regionalization, validation, and conditional cross-peril boundaries for all six perils |
| GF-review | Independent foundation review | Findings only | Verify no universal truth/correlation/cause claim or hidden grid/data authorization before an owner response |

The integrator alone updates the Global Foundation plans, data indexes,
methodology, decision register, and owner prompt. The review package is now
[GLOBAL_FOUNDATION_OWNER_REVIEW.md](GLOBAL_FOUNDATION_OWNER_REVIEW.md).
Corrections remain documentation/evidence tasks only. GF4-A is not a
data-bearing study; a future GF4-DP authorization is required for a limited,
manifested global research study. Neither is a production cache or hazard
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

Open pull requests against `main` only when stabilizing a release; otherwise
follow the active-branch workflow in `CONTRIBUTING.md`. Do not add remotes or
change remote URLs.

## Definition of ready

This handoff is ready when a new agent can identify the current phase, avoid
scope violations, select an isolated evidence-maintenance or synthetic GF4-A
task when authorized, and know exactly when to stop for a decision. The
evidence and recency passes are complete, and [Decisions 0001](decisions/0001-phase-1-evidence-gate.md),
[0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md) (TC-local),
[0004](decisions/0004-global-foundation-resequencing.md),
[0005](decisions/0005-gf3-descriptive-dependence-governance.md), and
[0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md) are accepted.
[Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md) remains
paused/non-authorizing. The immediate safe goal is an explicit owner response
on GF1 and GF2, then disposition of the exact data-bearing GF4-DP-01 package
if requested, then GF5 before any peril D2--D7 resume.
