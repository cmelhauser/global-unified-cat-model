# Cross-agent handoff guide — GUCM-H v0.0.1

This guide is intentionally tool-neutral. A new ChatGPT, Cursor, Claude, or
human collaborator can use it as the operational starting point for the Global
Unified Catastrophe Hazard Model (GUCM-H).

## Read this first

1. Read `README.md`, `AGENTS.md`, this guide, `docs/DECISION_REGISTER.md`,
   the active decision record, and `docs/PLAN.md` in that order.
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
| Immediate objective | Complete the all-peril GF1--GF3 variable, source-role, dependence, and regionalization package; every D2 is paused; do not implement |
| AI credit | `theonlymuffinbot` |
| Scientific authority | Christopher Melhauser |
| Remote | Only `origin` → `cmelhauser/global-unified-cat-model` |

The infrastructure and test suite are green. That is not authorization to
choose a grid, download production data, or start a peril stage: those actions
remain behind the research and decision gates.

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

### Active Global Foundation packages

The owner accepted a large-scale-first sequence for every in-scope peril in
[Decision 0004](decisions/0004-global-foundation-resequencing.md). These remain
documentation/evidence tasks; a later GF4 authorization is needed only to
begin a controlled global numerical study:

| ID | Task | Allowed write scope | Required result |
|---|---|---|---|
| GF1-E | Global variable/driver evidence | Exclusive shared corpus cards or memo | Physical hypothesis, role, support, lags, confounders, and leakage boundary |
| GF2-E | Reanalysis/specialist source audit | Isolated audit memo or exclusive card | Terms, vintage, lineage, source role, uncertainty, and validation limits |
| GF3-E | Dependence methods/regionalization evidence | Exclusive shared corpus cards or memo | Anomaly/trend, blocking, tail, multiplicity, nonstationarity, and regional transfer controls |
| GF-peril | All-peril dependency integration | Exclusive [PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) or memo | Shared context, regionalization, validation, and conditional cross-peril boundaries for all six perils |
| GF-review | Independent foundation review | Findings only | No universal truth/correlation/cause claim; no hidden grid/data authorization |

The integrator alone updates the Global Foundation plans, data indexes,
methodology, decision register, and owner prompt. These are documentation and
evidence tasks only; a future GF4 authorization is required only for a limited,
manifested global research study, not for continued GF1--GF3/GF5 design work.
It is not a production cache or hazard implementation.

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

## Commit and push protocol

Use the active branch unless the owner requests a new `codex/<topic>` branch.
Commit only a coherent, tested change. Before committing, run the quality gate;
after committing, verify the branch and push only to `origin`:

```bash
git status --short --branch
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
record authorizes science implementation.
