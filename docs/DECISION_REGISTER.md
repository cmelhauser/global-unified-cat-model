# Owner decision register

Status: D0/D1/GF0 accepted; GF1--GF3 owner-review package ready but unaccepted;
regional and peril D2--D7 packages paused; not implementation-ready
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot

## How to use this register

This is the single ordered view of decisions required to move GUCM-H from
research into an approved, smallest vertical slice. It does not itself approve
anything. A decision is effective only when the owner accepts a dated record in
[`decisions/`](decisions/). Decisions marked **conditional** are intentionally
deferred until an earlier decision narrows their scope.

## Canonical decision path

```text
D0 evidence gate (accepted)
  → GF0 Global Foundation charter and all-peril re-sequencing (accepted)
  → GF1 global variable ontology
  → GF2 comparative reanalysis/source-role policy
  → GF3 dependence and regionalization protocol
  → GF4 disposition: controlled global research-data package only if separately accepted
  → GF5 Global Context Contract/evidence handoff
  → peril-local intent branch
      → D1-equivalent bounded intent
          (TC intent is already Decision 0002; other perils require their own record)
      → D2 hazard endpoint
      → D3 minimum provenance/support contract
      → D4 source-role and data-access decision
      → D5 validation/UQ plan + D7 baseline evaluation plan (draft together)
      → D6 technical contracts
      → D5/D6/D7 accepted as one compatible peril package
      → smallest vertical slice
      → D8 ML only after validated baseline results
```

No primary-data retrieval, cache creation, schema writer, or science-stage
implementation is authorized by D0, D1, GF0, or a proposal alone. A narrowly
controlled, manifested global research study requires an accepted GF4 package;
a peril cache/schema/science stage requires an accepted GF5 Global Context
Contract plus a collectively accepted peril-local package through D7.

## Current owner decisions

| ID | Decision | Status | Owner choice required now | Evidence and implementation boundary |
|---|---|---|---|---|
| D0 | Evidence gate and pilot-decision path | **Accepted 2026-08-10** | [Decision 0001](decisions/0001-phase-1-evidence-gate.md) accepted | Confirms evidence is sufficient to draft a bounded pilot package; it does not select a peril, data, grid, schema, or method |
| D1 | Bounded peril-local intent | **Accepted for TC only, 2026-08-10** | [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md): global retrospective TC local-wind-footprint design intent | It is one TC branch, not a prerequisite for GF0--GF5 or other perils; it does not approve a final physical endpoint, data, grid, schema, method, or implementation |
| GF0 | Global Foundation charter and all-peril re-sequencing | **Accepted 2026-08-10** | [Decision 0004](decisions/0004-global-foundation-resequencing.md) accepted | Applies shared global variables, comparative source roles, dependence research, and regionalization to every current in-scope peril; still no source/model/data authorization |
| GF1 | Global variable ontology | **Proposed; owner-review package ready** | Accept, revise, or defer source-agnostic variables, roles, physical hypotheses, support, and leakage rules across every peril | [Owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md), [variable ontology](GLOBAL_VARIABLE_ONTOLOGY.md), and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no source, grid, cache, or feature list is selected |
| GF2 | Comparative reanalysis/source-role policy | **Proposed; owner-review package ready** | Accept, revise, or defer reference, sensitivity, specialist, observation roles, provenance, terms, and lineage boundaries across every peril | [Owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md) and [selection protocol](REANALYSIS_SELECTION_PROTOCOL.md); no product is accepted |
| GF3 | Global dependence and regionalization protocol | **Proposed; owner-review package ready** | Accept, revise, or defer hypothesis, anomaly/trend, blocked validation, tail, UQ, regionalization, and cross-peril boundaries | [Owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md), [dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md), [regionalization framework](REGIONALIZATION_FRAMEWORK.md), and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no correlation model is selected |
| GF4 | Controlled global research-study package | **Requested; data-bearing study blocked pending GF1--GF3 and separate owner acceptance** | Review the [GF4 controlled-study package](GF4_CONTROLLED_STUDY_PACKAGE.md); authorize or decline only a limited, manifested, chunked/tiled descriptive study | Not a production cache, grid, schema, peril stage, or GF5 handoff |
| GF5 | Global Context Contract/evidence handoff | **Deferred pending GF1--GF3 and GF4 disposition** | Approve shared semantics/evidence limits for later regional/peril packages | [Context contract](GLOBAL_CONTEXT_CONTRACT.md); does not approve a hazard method or generative dependence model |
| D2 | Peril hazard endpoint | **Paused pending all-peril GF5** | Resume the TC choice or draft another peril endpoint only after the foundation handoff and that peril's D1-equivalent intent | [Peril decision package](PILOT_DECISION_PACKAGE.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md) is the TC-only instance; no method or product may define an endpoint by convenience |
| D3 | Peril provenance and support contract | **Paused pending GF5/peril D2** | Review the peril-local semantic/provenance contract after shared and endpoint support are selected | [Peril decision package](PILOT_DECISION_PACKAGE.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no numeric grid or schema writer is approved here |
| D4 | Peril source-role and data-access decision | **Blocked pending GF5/peril D2, terms, and lineage audit** | Resolve exact peril source roles, terms, and lineage verdicts | [Peril decision package](PILOT_DECISION_PACKAGE.md); credentials acceptance, primary-data retrieval, caches, and persistent artifacts remain blocked |
| D5 | Peril validation and UQ plan | **Blocked pending GF5/peril D2/D4/D7** | Freeze final heldouts, support-aligned metrics/tolerances, UQ, no-release action, and fallback | [Validation pre-specification](VALIDATION_PRE_SPECIFICATION.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); claims remain limited to their supported validation domain |
| D6 | Peril technical contracts | **Paused pending GF5/peril D2--D5** | Approve grid identity, sparse-event and manifest schemas, compatibility tests, deterministic RNG scope, and a peril-local ClimateState boundary if needed | [Peril decision package](PILOT_DECISION_PACKAGE.md); constants only in `scripts/_config.py`; no dense global cubes |
| D7 | Peril physics/statistics baseline | **Blocked pending GF5 and a compatible endpoint, source, and validation contract** | Select one cited, reproducible non-ML peril baseline with D5 | [Peril decision package](PILOT_DECISION_PACKAGE.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); GF5 plus D5/D6/D7 collectively authorize only the smallest vertical slice |
| D8 | ML eligibility | **Optional; after validated D7 baseline results** | Approve or decline an ML comparison after the untouched final evaluation demonstrates the baseline result | Requires baseline comparison, tolerance, OOD detector, and fallback |
| D9 | Peril scale-out | **Deferred** | Approve each next peril separately after its GF5-linked evidence/data/validation package is ready | [Plan](PLAN.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no blanket multi-peril method approval |
| D10 | Multi-peril integration and UQ | **Deferred** | Approve ClimateState/dependence and outer-loop UQ only after compatible peril catalogs exist | Shared conditioning must be explicit; no post-hoc unsupported dependence claims |
| D11 | Operational release | **Deferred** | Approve operational data, retention, cloud parity, environment lock, release scope, and review criteria | Requires reproducible validation and maintainer sign-off |

## Decision prompt response template

Reply using the IDs below. A partial response is sufficient: undecided items
remain blocked rather than assumed.

```text
D0: accepted 2026-08-10
D1 (TC branch): accepted — tropical cyclone; local maximum-wind footprint; global TC basins; retrospective; design draft only
GF0: accepted — Global Foundation applies to all in-scope perils
GF1: accept | revise | defer — all-peril variable/physical-hypothesis governance
GF2: accept | revise | defer — layered source-role, terms, vintage, and lineage governance
GF3: accept | revise | defer — descriptive dependence/regionalization governance
GF4: request a controlled-study package later | decline/defer
D2: every regional/peril endpoint decision paused until GF5
D8: decline for pilot | evaluate ML only after validated baseline  # optional
```

## Current recommendation

D0 and GF0 are accepted; D1 is separately accepted for the TC branch only.
The **all-peril GF1--GF3 owner-review package is ready**; its three outcomes
and a separate GF4 disposition must be recorded before preparing GF5. Decision
0003 remains transparent and non-authorizing, but its TC D2 choice—and every
other regional/peril D2 package—remains paused until the Global Context
Contract/evidence handoff is complete.
