# Owner decision register

Status: D0/D1/GF0/GF3 and no-data GF4-A accepted; GF1/GF2 and data-bearing
GF4-DP-01 remain unresolved; regional and peril D2--D7 packages paused; not
implementation-ready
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
      ├→ GF1 global variable ontology (proposed; resolve before GF4-DP/GF5)
      ├→ GF2 comparative reanalysis/source-role policy (proposed; resolve before GF4-DP/GF5)
      └→ GF3 dependence and regionalization protocol (accepted governance)
          → GF4-A synthetic protocol rehearsal (accepted; no data and no scientific result)
      [GF1 + GF2 + GF3 resolved] → GF4-DP-01 data-bearing descriptive study
          (requested; exact package and owner acceptance required)
      [GF1/GF2/GF3 + GF4-DP disposition/results complete] → GF5 Global Context Contract/evidence handoff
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
implementation is authorized by D0, D1, GF0, or a proposal alone. Decision
0006 accepts only a synthetic/no-primary-data GF4-A rehearsal. A narrowly
controlled, manifested data-bearing global research study still requires an
accepted GF4-DP package; a peril cache/schema/science stage requires an
accepted GF5 Global Context Contract plus a collectively accepted peril-local
package through D7.

## Current owner decisions

| ID | Decision | Status | Owner choice required now | Evidence and implementation boundary |
|---|---|---|---|---|
| D0 | Evidence gate and pilot-decision path | **Accepted 2026-08-10** | [Decision 0001](decisions/0001-phase-1-evidence-gate.md) accepted | Confirms evidence is sufficient to draft a bounded pilot package; it does not select a peril, data, grid, schema, or method |
| D1 | Bounded peril-local intent | **Accepted for TC only, 2026-08-10** | [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md): global retrospective TC local-wind-footprint design intent | It is one TC branch, not a prerequisite for GF0--GF5 or other perils; it does not approve a final physical endpoint, data, grid, schema, method, or implementation |
| GF0 | Global Foundation charter and all-peril re-sequencing | **Accepted 2026-08-10** | [Decision 0004](decisions/0004-global-foundation-resequencing.md) accepted | Applies shared global variables, comparative source roles, dependence research, and regionalization to every current in-scope peril; still no source/model/data authorization |
| GF1 | Global variable ontology | **Proposed; owner-review package ready** | Accept, revise, or defer source-agnostic variables, roles, physical hypotheses, support, and leakage rules across every peril | [Owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md), [variable ontology](GLOBAL_VARIABLE_ONTOLOGY.md), and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no source, grid, cache, or feature list is selected |
| GF2 | Comparative reanalysis/source-role policy | **Proposed; owner-review package ready** | Accept, revise, or defer reference, sensitivity, specialist, observation roles, provenance, terms, and lineage boundaries across every peril | [Owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md) and [selection protocol](REANALYSIS_SELECTION_PROTOCOL.md); no product is accepted |
| GF3 | Global dependence and regionalization protocol | **Accepted 2026-08-10** | [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md) accepted descriptive research governance | [Dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md), [regionalization framework](REGIONALIZATION_FRAMEWORK.md), and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no correlation model, source, or numerical result is selected |
| GF4 | Controlled global research-study package | **GF4-A accepted; GF4-DP-01 requested and blocked** | [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md) accepts synthetic/no-primary-data controls only; review [GF4-DP-01 requirements](GF4_CONTROLLED_STUDY_PACKAGE.md) after GF1/GF2 resolution | Not a production cache, grid, schema, peril stage, GF5 handoff, or data authorization |
| GF5 | Global Context Contract/evidence handoff | **Deferred pending GF1/GF2 resolution and GF4-DP-01 disposition/results** | Approve shared semantics/evidence limits for later regional/peril packages only after its prerequisites close | [Context contract](GLOBAL_CONTEXT_CONTRACT.md); does not approve a hazard method or generative dependence model |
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
GF3: accepted — Decision 0005; descriptive governance only
GF4-A: accepted — Decision 0006; synthetic/no-primary-data rehearsal only
GF4-DP-01: prepare exact data-bearing package only after GF1/GF2 resolve
D2: every regional/peril endpoint decision paused until GF5
D8: decline for pilot | evaluate ML only after validated baseline  # optional
```

## Current recommendation

D0 and GF0 are accepted; D1 is separately accepted for the TC branch only.
GF3 and the non-data GF4-A rehearsal are now accepted through Decisions 0005
and 0006. The next owner decisions are GF1 and GF2; only then can the exact
data-bearing GF4-DP-01 package be reviewed. Decision 0003 remains transparent
and non-authorizing, but its TC D2 choice—and every other regional/peril D2
package—remains paused until the Global Context Contract/evidence handoff is
complete.
