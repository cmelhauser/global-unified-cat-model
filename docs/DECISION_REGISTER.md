# Owner decision register

Status: D0/D1/GF0/GF1/GF2/GF3 and no-data GF4-A accepted; the
[GF4-A control record](GF4_A_SYNTHETIC_REHEARSAL.md) passed; the H01 study
design is accepted and its hard pre-execution hold is lifted in stages (Stages A,
B and C complete, Stage D held); GF5 is deferred and
regional/peril D2--D7 packages are paused
Date: 2026-08-10
Last updated: 2026-10-31 — Stage C gate recorded 2026-10-29 and accepted by the owner; Stages A to C are complete and Stage D is held (2026-10-18 — H01 execution is staged under the manifest the owner
accepted on 2026-10-04: Stages A and B were complete, Stage C was authorized and
in progress, and Stage D was held). 2026-10-01 — basin/ocean-mask selection noted; 2026-09-29 Decision
0011 added to the response template and the owner-only items named. No
decision record changed.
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
      ├→ GF1 global variable ontology (accepted governance; Decision 0007)
      ├→ GF2 comparative reanalysis/source-role policy (accepted governance; Decision 0008)
      └→ GF3 dependence and regionalization protocol (accepted governance)
          → GF4-A synthetic protocol rehearsal (accepted; [control record passed](GF4_A_SYNTHETIC_REHEARSAL.md); no data and no scientific result)
      [GF1 + GF2 + GF3 accepted] → GF4-DP-01 review-package preparation
          (accepted, documents only; Decision 0009)
          → H01 study design (accepted with hard pre-execution hold;
            Decision 0010)
          → H01 execution manifest (accepted 2026-10-04; staged A to D, Stage D held)
      [authorized H01 execution, results, and independent review complete]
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
implementation is authorized by D0, D1, GF0, GF1, GF2, or a proposal alone.
Decision 0006 accepts only a synthetic/no-primary-data GF4-A rehearsal, whose
[control record has passed](GF4_A_SYNTHETIC_REHEARSAL.md), and
Decision 0009 accepted documents-only preparation of an exact GF4-DP-01 review
package. Decision 0010 accepts the H01 design and held execution until the
owner accepted its completed execution manifest (accepted 2026-10-04; execution
is staged and Stage D remains held). The documentation-only
[H01 access audit](GF4_DP_01_H01_ACCESS_AUDIT.md),
[lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md), and
[pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) support that
manifest but do not resolve terms, assets, retention, execution, or any later
gate; a peril
cache/schema/science stage requires an accepted GF5 Global Context Contract
plus a collectively accepted peril-local package through D7.

## Current owner decisions

| ID | Decision | Status | Owner choice required now | Evidence and implementation boundary |
|---|---|---|---|---|
| D0 | Evidence gate and pilot-decision path | **Accepted 2026-08-10** | [Decision 0001](decisions/0001-phase-1-evidence-gate.md) accepted | Confirms evidence is sufficient to draft a bounded pilot package; it does not select a peril, data, grid, schema, or method |
| D1 | Bounded peril-local intent | **Accepted for TC only, 2026-08-10** | [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md): global retrospective TC local-wind-footprint design intent | It is one TC branch, not a prerequisite for GF0--GF5 or other perils; it does not approve a final physical endpoint, data, grid, schema, method, or implementation |
| GF0 | Global Foundation charter and all-peril re-sequencing | **Accepted 2026-08-10** | [Decision 0004](decisions/0004-global-foundation-resequencing.md) accepted | Applies shared global variables, comparative source roles, dependence research, and regionalization to every current in-scope peril; still no source/model/data authorization |
| GF1 | Global variable ontology | **Accepted governance, 2026-08-10** | [Decision 0007](decisions/0007-gf1-global-variable-governance.md) accepts source-agnostic variables, roles, physical hypotheses, support, and leakage rules across every peril | [Owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md), [variable ontology](GLOBAL_VARIABLE_ONTOLOGY.md), and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no variable family, source, grid, cache, or feature list is selected |
| GF2 | Comparative reanalysis/source-role policy | **Accepted governance, 2026-08-10** | [Decision 0008](decisions/0008-gf2-global-source-role-governance.md) accepts layered role, provenance, terms, and lineage controls across every peril | [Owner-review package](GLOBAL_FOUNDATION_OWNER_REVIEW.md) and [selection protocol](REANALYSIS_SELECTION_PROTOCOL.md); no product, source role, terms conclusion, or data request is accepted |
| GF3 | Global dependence and regionalization protocol | **Accepted 2026-08-10** | [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md) accepted descriptive research governance | [Dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md), [regionalization framework](REGIONALIZATION_FRAMEWORK.md), and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no correlation model, source, or numerical result is selected |
| GF4 | Controlled global research-study package | **GF4-A control passed; H01 design accepted; H01 manifest accepted, Stages A to C complete (gate recorded 2026-10-29), Stage D held** | [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md) accepts synthetic/no-primary-data controls and its [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md) passed; [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) fixes H01 design only. The [owner review](GF4_DP_01_H01_OWNER_REVIEW.md), [access](GF4_DP_01_H01_ACCESS_AUDIT.md), [lineage](GF4_DP_01_H01_LINEAGE_AUDIT.md), and [design-lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) record partial completion. [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) accepts only owner Earthdata account/terms review; the [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) was accepted by the owner on 2026-10-04 (staged execution; Stage D held) | Not a production cache, grid, schema, peril stage, GF5 handoff, provider credentials except the narrow Decision 0011 action, data authorization, or scientific result |
| GF5 | Global Context Contract/evidence handoff | **Deferred pending authorized H01 execution, results, and independent review** | Approve shared semantics/evidence limits for later regional/peril packages only after the applicable H01 evidence prerequisites close | [Context contract](GLOBAL_CONTEXT_CONTRACT.md); does not approve a hazard method or generative dependence model |
| D2 | Peril hazard endpoint | **Paused pending all-peril GF5** | Resume the TC choice or draft another peril endpoint only after the foundation handoff and that peril's D1-equivalent intent | [Peril decision package](PILOT_DECISION_PACKAGE.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md) is the TC-only instance; no method or product may define an endpoint by convenience |
| D3 | Peril provenance and support contract | **Paused pending GF5/peril D2** | Review the peril-local semantic/provenance contract after shared and endpoint support are selected | [Peril decision package](PILOT_DECISION_PACKAGE.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no numeric grid or schema writer is approved here |
| D4 | Peril source-role and data-access decision | **Blocked pending GF5/peril D2, terms, and lineage audit** | Resolve exact peril source roles, terms, and lineage verdicts | [Peril decision package](PILOT_DECISION_PACKAGE.md); credentials acceptance, primary-data retrieval, caches, and persistent artifacts remain blocked |
| D5 | Peril validation and UQ plan | **Blocked pending GF5/peril D2/D4/D7** | Freeze final heldouts, support-aligned metrics/tolerances, UQ, no-release action, and fallback | [Validation pre-specification](VALIDATION_PRE_SPECIFICATION.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); claims remain limited to their supported validation domain |
| D6 | Peril technical contracts | **Paused pending GF5/peril D2--D5** | Approve grid identity, sparse-event and manifest schemas, compatibility tests, deterministic RNG scope, and a peril-local ClimateState boundary if needed | [Peril decision package](PILOT_DECISION_PACKAGE.md); constants only in `scripts/_config.py`; no dense global cubes |
| D7 | Peril physics/statistics baseline | **Blocked pending GF5 and a compatible endpoint, source, and validation contract** | Select one cited, reproducible non-ML peril baseline with D5 | [Peril decision package](PILOT_DECISION_PACKAGE.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); GF5 plus D5/D6/D7 collectively authorize only the smallest vertical slice |
| D8 | ML eligibility | **Optional; after validated D7 baseline results** | Approve or decline an ML comparison after the untouched final evaluation demonstrates the baseline result | Requires baseline comparison, tolerance, OOD detector, and fallback |
| D9 | Peril scale-out | **Deferred** | Approve each next peril separately after its GF5-linked evidence/data/validation package is ready | [Plan](PLAN.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md); no blanket multi-peril method approval |
| D10 | Multi-peril integration and UQ | **Deferred** | Approve ClimateState/dependence and outer-loop UQ only after compatible peril catalogs exist | Shared conditioning must be explicit; no post-hoc unsupported dependence claims |
| D11 | Operational release | **Deferred** | Approve operational data, retention, cloud parity, production/release environment policy, release scope, and review criteria | Requires reproducible validation and maintainer sign-off; the checked-in development lock is not this release decision |

## Decision prompt response template

Reply using the IDs below. A partial response is sufficient: undecided items
remain blocked rather than assumed.

```text
D0: accepted 2026-08-10
D1 (TC branch): accepted — tropical cyclone; local maximum-wind footprint; global TC basins; retrospective; design draft only
GF0: accepted — Global Foundation applies to all in-scope perils
GF1: accepted — Decision 0007; governance only, no variable/source/product selection
GF2: accepted — Decision 0008; governance only, no source role, terms, or data acceptance
GF3: accepted — Decision 0005; descriptive governance only
GF4-A: accepted — Decision 0006; [synthetic control record passed](GF4_A_SYNTHETIC_REHEARSAL.md); no data-bearing authority
GF4-DP-01-H01: study design accepted — Decision 0010; execution held until the manifest was accepted (2026-10-04); now staged, Stage D held
GF4-DP-01-H01 Earthdata review: accepted — Decision 0011; owner-only account/terms review, no data action
GF4-DP-01-H01 execution manifest: accept exact manifest — 2026-10-04; Stage A only (code on synthetic fixtures, new lock, configuration digest), complete (2026-10-05); Stage B complete (2026-10-14); Stage C authorized 2026-10-14, complete (gate recorded 2026-10-29); Stage D held
D2: every regional/peril endpoint decision paused until GF5
D8: decline for pilot | evaluate ML only after validated baseline  # optional
```

## Current recommendation

D0 and GF0 are accepted; D1 is separately accepted for the TC branch only.
GF1, GF2, and GF3 governance are accepted through Decisions 0007, 0008, and
0005, while Decision 0006 accepts only the non-data GF4-A rehearsal and its
[control record has passed](GF4_A_SYNTHETIC_REHEARSAL.md). Decision
0010 accepts the [GF4-DP-01 H01 study design](GF4_DP_01_REVIEW_PACKAGE.md) and held
execution until a separately accepted [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
resolved its access and reproducibility controls; the owner accepted it on
2026-10-04, and execution is staged with Stage D held. Its companion
[access](GF4_DP_01_H01_ACCESS_AUDIT.md),
[lineage](GF4_DP_01_H01_LINEAGE_AUDIT.md), and
[design-lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) documents are evidence only.
Decision 0011 permits only Christopher Melhauser's Earthdata account/terms
review. The owner recorded the H01 statistical pre-registration in the manifest
on 2026-09-22 and the basin/ocean-mask selection, by delegation, on 2026-10-01.
The terms rows, the WD retention re-verification, and the Decision 0011
evidence were recorded on 2026-10-03, and the reviewer accepted the review
plan. No owner-only evidence item remains.
Decision 0003 remains
transparent and non-authorizing, but its TC D2 choice—and every other
regional/peril D2 package—remains paused until authorized H01 execution, its
independent review, and the Global Context Contract/evidence handoff are
complete.
