# Agent operating model

AI contributors are credited as **theonlymuffinbot**. Christopher Melhauser
retains scientific authority for scope, methods, citations, release, and
credentials. This model is designed for parallel investigation with controlled
integration, not parallel editing of the same scientific decision.

Theonlymuffinbot is a composite collaboration identity spanning Anthropic
Claude Opus 5, Opus 5.5, Sonnet 5, and Sonnet 5.5, OpenAI GPT-5.6 Terra and Sol, the Cursor coding assistant, and xAI Grok 4.5 models. Use the
[manuscript attribution statement](MANUSCRIPT_ATTRIBUTION.md) when documenting
AI-assisted publications or reports.

## Work lanes

| Lane | Parallel work | Shared write boundary | Completion evidence |
|---|---|---|---|
| Corpus | One agent per peril plus shared/governance | Its own `research_corpus/<lane>/` directory | Complete source records and synthesis |
| Data | One agent per data family (reanalysis, tracks, radar, hydro, fire, coastal) | Isolated audit memo only; integrator owns `DATA_AVAILABILITY.md` | Product IDs, terms/metadata check, citation, and no-retrieval finding |
| Validation | One agent per peril | Isolated validation memo only; integrator owns decision records | Independent holdout design and metrics |
| Engineering | One agent per bounded contract or stage | Claimed package/file set | Tests, manifest, docs, quality gate |
| Review | Independent agent after implementation | No direct implementation files | Evidence-backed review findings |
| H01 Stage C | The owner runs every provider download (an AI never uses a credential; the AI's public OISST fetch on 2026-10-21 is disclosed in the manifest, Stage C gate disclosure 4); the AI verifier checked, recorded, and froze ledger `1.1.0`; complete (gate recorded 2026-10-29) | `scripts/h01_stage_c*` and Stage C records only; the frozen H01 source set stays unedited | Stage C gate record (done), then stop for the owner's Stage D go-ahead |

## Parallelism rules

1. Assign a bounded deliverable, file ownership, acceptance criteria, and a
   stop condition to every agent.
2. Use a **single-writer** rule for shared indexes, `scripts/_config.py`,
   schemas, `docs/methodology.md`, `docs/PLAN.md`, dependency files, and CI.
   Other agents submit findings or focused patches to the integrator.
3. Parallel research agents may not decide a method. They produce comparable
   evidence cards or isolated validation/data memos; the integrator alone
   updates shared indexes and prepares decision records for human approval.
4. Run implementation agents only after the relevant decision record is
   accepted. Keep agents on disjoint packages and tests to avoid merge churn.
5. A reviewer agent verifies citations, public-data status, sparse safety, and
   test evidence before the integrator runs the mandatory quality gate.

Read-only official landing-page, terms, and metadata citation checks may be
recorded in a data-audit memo before data-bearing GF4-DP/D4; they are not a
terms conclusion or access authorization. Decision 0010 accepts the H01 research
design with a hard pre-execution hold. The owner accepted the exact
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) on 2026-10-04, which
authorizes only the stages the owner records in it: Stages A, B and C are complete
(the Stage C gate was recorded on 2026-10-29), and Stage D (the analysis run) is
held until the owner's separate go-ahead. Apart from those
stages and the owner-only Earthdata account/terms review permitted by
[Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md), credentials acceptance,
primary-data retrieval, cache creation, and persistent artifacts remain
prohibited. An accepted GF5 handoff plus a compatible D2--D7 package is still
required for any named peril use.

## Recommended execution waves

**Wave GF — shared global foundation (before regional/peril pilots):** four
independent evidence lanes: global variable/physical-driver ontology,
reanalysis/specialist-source comparison, dependence-statistics methods, and
regionalization/teleconnections. A second review wave audits terms/lineage,
validation/leakage, and scientific overclaiming. Only the integrator updates
the Global Foundation plan, methodology, indexes, data inventory, decision
records, and the [all-peril dependency map](PERIL_DEPENDENCY_MAP.md). GF0 is
accepted; GF1/GF2 governance is accepted through Decisions 0007/0008; GF3
governance is accepted through Decision 0005; and Decision 0006 permits only a
synthetic/no-primary-data GF4-A rehearsal. Decision 0009 authorized H01
package preparation, and [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts its research design with a hard pre-execution hold. Candidate sources
have H01-scoped design roles only; they are not global product selections. This
wave produces no provider-terms conclusion, credential acceptance, request,
retrieval, cache, code, numerical analysis/result, grid, schema, pipeline, or
generative dependence model.

**Wave 1 — evidence (6–8 agents):** six peril corpus lanes, one shared
multi-peril/dependence lane, and one data-access lane. The single writer merges
their summaries into the review and inventory.

**Wave 2 — design (up to 4 agents):** a shared-contract author, a validation/UQ
author, an engineering feasibility reviewer, and an independent research
reviewer. The Stage C gate is recorded (2026-10-29); the next step is the owner's separate
Stage D go-ahead; design acceptance is not execution approval. The
all-peril GF5 handoff and a peril-local D2--D7 package remain separate human
approval gates.

**Wave 3 — vertical slice (3 agents):** one Stage-01 implementation owner, one
contract/test owner, and one documentation/validation owner. A fourth agent may
review, but only the integrator changes shared files.

**Wave 4 — scale-out:** repeat a three-agent vertical slice for each approved
peril. Do not run two changes that edit the same shared schema, grid registry,
or orchestrator concurrently.

**Wave GF4-A — synthetic rehearsal (accepted; [control record passed](GF4_A_SYNTHETIC_REHEARSAL.md)):** an analysis-feasibility
owner, statistical-protocol owner, and independent reproducibility reviewer may
exercise only demonstrably synthetic, no-primary-data fixtures, manifest
fields, chunk/tile budgets, split/purge handling, multiplicity controls, and
sparse-safety checks. No
source, credentials, primary data, cache, numerical result, shared contract,
or peril model is allowed. H01's design acceptance under Decision 0010 does
not lift those restrictions: only the owner-accepted execution manifest
authorizes H01's exact controlled study, stage by stage, and it does not
authorize GF5, a grid, schema, pipeline, production cache, or a peril package.

## Agent task template

```text
Objective: <one verifiable result>
Scope: <allowed directories/files; explicit exclusions>
Inputs: <corpus records, decision IDs, data-source rules>
Deliverables: <files, tests, evidence>
Acceptance: <observable checks and required citations>
Stop condition: <what requires human/integrator decision>
```

Use a short handoff containing changed files, commands run, evidence links, and
unresolved assumptions. Never use agents to bypass secrets, licence terms, or
the corpus-first approval gate.
