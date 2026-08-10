# Agent handoff — Cursor, Claude, and ChatGPT (GUCM-H v0.0.1)

This is the canonical, tracked handoff for a new Cursor, Claude, ChatGPT, or
human collaborator. It explains the project, the current decision state, what
can safely happen next, and where an agent must stop. It is intentionally
tool-neutral; repository instructions take precedence over a client's default
behavior.

Review baseline: the GF1--GF3 package is an in-flight documentation
integration on `v0.0.1`; always trust `git status --short --branch` and the
current decision register over a static snapshot when beginning a new task.

## Read this first

1. Read `README.md`, `AGENTS.md`, this guide,
   [Decision 0004](decisions/0004-global-foundation-resequencing.md),
   `docs/DECISION_REGISTER.md`, and `docs/PLAN.md` in that order.
   Decision 0004 governs the current Global Foundation work. Read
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
| Current project phase | Phase 1 evidence complete; D1 retained; GF0 accepted for an all-peril Global Foundation research/design gate |
| Implemented pipeline | Stage `0: bootstrap` only; no peril science exists |
| Immediate objective | Obtain an owner accept/revise/defer response to the all-peril GF1--GF3 package; every D2 is paused; do not implement |
| AI credit | `theonlymuffinbot` |
| Scientific authority | Christopher Melhauser |
| Remote | Only `origin` → `cmelhauser/global-unified-cat-model` |

The infrastructure and test suite are green. That is not authorization to
choose a grid, download production data, or start a peril stage: those actions
remain behind the research and decision gates.

## Decision state — read this correctly

| Record / gate | Current state | Meaning for a new agent |
|---|---|---|
| Decision 0001 / D0 | Accepted | The evidence base is sufficient to prepare decision drafts, not to implement science. |
| Decision 0002 / D1-TC | Accepted, TC-only | Retained TC local-wind design intent; it is not a prerequisite for other perils or Global Foundation work. |
| Decision 0003 / TC D2--D7 | Proposed and paused | Preserve its evidence/no-go findings; do not resume it before GF5. |
| Decision 0004 / GF0 | Accepted for all six perils | Governs current work: global variables, source roles, dependence research, and regionalization come first. |
| GF1--GF3 | Proposed; owner-review package ready | Review [GLOBAL_FOUNDATION_OWNER_REVIEW.md](GLOBAL_FOUNDATION_OWNER_REVIEW.md); there is deliberately no accepted decision record yet. |
| GF4 | Optional, separately accepted study | May authorize only the exact manifested global study named in that decision. |
| GF5 + peril-local D2--D7 | Deferred | Required together before any peril data retrieval, cache, grid, schema, or science implementation. |

No record currently selects a reanalysis, data source, feature list, grid,
hazard endpoint, validation route, regional model, or cross-peril generative
dependence model.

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

## Do next — obtain the GF1--GF3 owner response

The next scientific action is **not** a model or a data download. Present the
prepared [all-peril owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md)
and record only an explicit owner response. The package was integrated from
the existing corpus, protocols, data audits, and
[peril dependency map](PERIL_DEPENDENCY_MAP.md):

| Workstream | Required deliverable | Must not do |
|---|---|---|
| GF1 | Source-agnostic variable/physical-hypothesis matrix for all six perils: role, support, lag/window, confounders, leakage boundary, and prohibited role | Select a product, feature list, predictor, grid, or peril method |
| GF2 | Comparative role/terms/vintage/lineage audit for candidate reanalysis, specialist, and observation families | Promote a source, accept terms/credentials, retrieve data, or claim independence by provider name alone |
| GF3 | Descriptive dependence and regionalization protocol: named mechanisms, anomaly/trend controls, blocked tests, tail diagnostics, uncertainty, and regional crosswalk candidates | Produce a raw global correlation matrix, causal claim, copula, joint generator, or peril model |
| Integrator | Record an owner response, then prepare the next bounded decision record or evidence correction | Let parallel researchers edit shared plans, indexes, decision records, or methodology |

### Traffic light

| Allowed now | Stop and request an owner/integrator decision |
|---|---|
| Read public papers, provider landing pages, terms, and metadata; add a scoped corpus card or isolated audit memo; propose a bounded documentation patch | Credentials/terms acceptance; primary-data retrieval; cache or artifact creation; numerical grid; schema writer; peril code; source/method/validation selection; decision acceptance; publication or push without authority |

GF4 is the narrow exception for its exact controlled global study. Peril work
still requires an accepted GF5 Global Context Contract **and** a compatible,
accepted peril-local D2--D7 package.

The [GF4 controlled-study request](GF4_CONTROLLED_STUDY_PACKAGE.md) is ready
for review. It separates a no-primary-data rehearsal from a data-bearing study
that remains blocked; agents must not infer data access from the request.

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

### Global Foundation evidence packages — complete; owner response pending

The owner accepted a large-scale-first sequence for every in-scope peril in
[Decision 0004](decisions/0004-global-foundation-resequencing.md). These remain
documentation/evidence tasks; a later GF4 authorization is needed only to
begin a controlled global numerical study:

| ID | Task | Allowed write scope | Required result |
|---|---|---|---|
| GF1-E | Global variable/driver evidence | Complete; correction-only corpus card or memo | Physical hypothesis, role, support, lags, confounders, and leakage boundary |
| GF2-E | Reanalysis/specialist source audit | Complete; correction-only audit memo or exclusive card | Terms, vintage, lineage, source role, uncertainty, and validation limits |
| GF3-E | Dependence methods/regionalization evidence | Complete; correction-only corpus card or memo | Anomaly/trend, blocking, tail, multiplicity, nonstationarity, and regional transfer controls |
| GF-peril | All-peril dependency integration | Complete; corrections need integrator assignment | Shared context, regionalization, validation, and conditional cross-peril boundaries for all six perils |
| GF-review | Independent foundation review | Findings only | Verify no universal truth/correlation/cause claim or hidden grid/data authorization before an owner response |

The integrator alone updates the Global Foundation plans, data indexes,
methodology, decision register, and owner prompt. The review package is now
[GLOBAL_FOUNDATION_OWNER_REVIEW.md](GLOBAL_FOUNDATION_OWNER_REVIEW.md).
Corrections remain documentation/evidence tasks only; a future GF4
authorization is required only for a limited, manifested global research study,
not for GF1--GF3 review. It is not a production cache or hazard implementation.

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
scope violations, select an isolated evidence-maintenance task when authorized,
and know exactly when to stop for a decision. The evidence and recency passes
are complete, and [Decisions 0001](decisions/0001-phase-1-evidence-gate.md)
and [0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md) are
accepted (0002 is TC-local only). [Decision 0004](decisions/0004-global-foundation-resequencing.md) is
the accepted all-peril Global Foundation charter. Every regional/peril package,
including [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md),
remains non-authorizing and paused until the Global Foundation handoff; neither
record authorizes science implementation. The immediate safe goal is an
explicit owner response to the single GF1--GF3 owner-review package described
above, followed by an owner decision on the optional GF4 study and the GF5
handoff.
