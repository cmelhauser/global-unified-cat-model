# Owner decision register

Status: D0/D1 accepted; targeted TC D2--D7 proposal blocked; not implementation-ready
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
  → D1 bounded pilot intent (accepted)
  → D2 hazard endpoint
  → D3 minimum provenance/support contract
  → D4 source-role and data-access decision
  → D5 validation/UQ plan + D7 baseline evaluation plan (draft together)
  → D6 technical contracts
  → D5/D6/D7 accepted as one compatible pilot package
  → smallest vertical slice
  → D8 ML only after validated baseline results
```

No primary-data retrieval, cache creation, schema writer, or science-stage
implementation is authorized by D0, D1, or a proposal alone. Those actions
require a collectively accepted pilot package through D7.

## Current owner decisions

| ID | Decision | Status | Owner choice required now | Evidence and implementation boundary |
|---|---|---|---|---|
| D0 | Evidence gate and pilot-decision path | **Accepted 2026-08-10** | [Decision 0001](decisions/0001-phase-1-evidence-gate.md) accepted | Confirms evidence is sufficient to draft a bounded pilot package; it does not select a peril, data, grid, schema, or method |
| D1 | Bounded pilot intent | **Accepted 2026-08-10** | [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md): global retrospective TC local-wind-footprint design intent | It does not approve a final physical endpoint, data, grid, schema, method, or implementation |
| D2 | Pilot hazard endpoint | **Proposed; owner path choice required** | Select a validation-first open-ocean footprint path or retain all-surface scope pending land-wind evidence | [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md); no method or product may define the endpoint by convenience |
| D3 | Minimum provenance and support contract | **Proposed; conditional on D2** | Review the semantic/provenance contract after D2 support is selected | [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md); no numeric grid or schema writer is approved here |
| D4 | Pilot source-role and data-access decision | **Blocked pending terms and lineage audit** | Resolve exact IBTrACS and independent wind-source terms, source roles, and lineage verdicts | [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md); official landing-page/terms metadata checks are allowed, but credentials acceptance, primary-data retrieval, caches, and persistent artifacts remain blocked |
| D5 | Pilot validation and UQ plan | **Blocked pending D2/D4/D7** | Freeze final heldouts, support-aligned metrics/tolerances, UQ, no-release action, and fallback | [Validation pre-specification](VALIDATION_PRE_SPECIFICATION.md); a global validation claim is not currently supportable |
| D6 | Pilot technical contracts | **Proposed; conditional on D2--D5** | Approve grid identity, sparse-event and manifest schemas, compatibility tests, deterministic RNG scope, and a pilot-only ClimateState boundary if needed | [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md); constants only in `scripts/_config.py`; no dense global cubes |
| D7 | Pilot physics/statistics baseline | **Blocked pending complete footprint/radius strategy** | Select one cited, reproducible non-ML track-to-footprint baseline with D5 | [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md); D5/D6/D7 collectively authorize only the smallest vertical slice |
| D8 | ML eligibility | **Optional; after validated D7 baseline results** | Approve or decline an ML comparison after the untouched final evaluation demonstrates the baseline result | Requires baseline comparison, tolerance, OOD detector, and fallback |
| D9 | Peril scale-out | **Deferred** | Approve each next peril separately after its evidence/data/validation package is ready | [Plan](PLAN.md); no blanket multi-peril method approval |
| D10 | Multi-peril integration and UQ | **Deferred** | Approve ClimateState/dependence and outer-loop UQ only after compatible peril catalogs exist | Shared conditioning must be explicit; no post-hoc unsupported dependence claims |
| D11 | Operational release | **Deferred** | Approve operational data, retention, cloud parity, environment lock, release scope, and review criteria | Requires reproducible validation and maintainer sign-off |

## Decision prompt response template

Reply using the IDs below. A partial response is sufficient: undecided items
remain blocked rather than assumed.

```text
D0: accepted 2026-08-10
D1: accepted — tropical cyclone; local maximum-wind footprint; global TC basins; retrospective; design draft only
D2: A (open-ocean validation-first) | B (all-surface; request land-validation evidence)
D3--D7: authorize targeted public terms/lineage and baseline/radius evidence audit | revise scope
D8: decline for pilot | evaluate ML only after validated baseline  # optional
```

## Current recommendation

D0 and D1 are accepted. Make **D2** next: choose the validation-first
open-ocean path or keep all-surface scope and request the necessary land-wind
evidence. Decision 0003 keeps the remaining D2--D7 package transparent and
non-authorizing.
