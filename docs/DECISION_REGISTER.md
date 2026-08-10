# Owner decision register

Status: ready for D0/D1 owner review; not implementation-ready
Date: 2026-08-09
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
D0 evidence gate
  → D1 bounded pilot intent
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
| D0 | Evidence gate and pilot-decision path | **Proposed** | Accept, revise, or reject [Decision 0001](decisions/0001-phase-1-evidence-gate.md) | Confirms evidence is sufficient to draft a bounded pilot package; it does not select a peril, data, grid, schema, or method |
| D1 | Bounded pilot intent | **Required after D0** | Choose one conditional peril, endpoint family, geographic domain, retrospective/operational mode, and confirm this is a decision-design draft only. Or direct targeted evidence work/scope revision. Flood remains not ready | [Pilot comparison](PILOT_PERIL_COMPARISON.md); a peril name alone is not authorization or a global implementation claim |
| D2 | Pilot hazard endpoint | **Conditional on D1** | State one hazard-only quantity, spatial/temporal support, event definition, units, exclusions, historical period, stationarity/conditioning assumption, and observing-system-shift treatment | [Literature review](literature_review.md); no method or product may define the endpoint by convenience |
| D3 | Minimum provenance and support contract | **Conditional on D2** | Approve coordinate/time/units conventions, source-manifest fields, event/split identity, checksum policy, retention boundary, and as-of/operational policy needed to evaluate sources | [Pilot decision package](PILOT_DECISION_PACKAGE.md); no numeric grid or schema writer is approved here |
| D4 | Pilot source-role and data-access decision | **Conditional on D2--D3** | Propose exact versioned research leads and assign input, calibration, independent-validation, or diagnostic roles with a lineage verdict | [Data inventory](DATA_AVAILABILITY.md); official landing-page/terms metadata checks are allowed, but credentials acceptance, primary-data retrieval, caches, and persistent artifacts remain blocked |
| D5 | Pilot validation and UQ plan | **Conditional on D2--D4** | Approve holdouts, baseline comparison, metrics/tolerances, weighting, uncertainty intervals, strata, failure conditions, and fallback/no-release action | [Validation pre-specification](VALIDATION_PRE_SPECIFICATION.md) and [uncertainty taxonomy](UNCERTAINTY_TAXONOMY.md); draft with D7 because thresholds depend on the baseline |
| D6 | Pilot technical contracts | **Conditional on D2--D5** | Approve grid identity, sparse-event and manifest schemas, compatibility tests, deterministic RNG scope, and a pilot-only ClimateState boundary if needed | [Architecture](ARCHITECTURE.md); constants only in `scripts/_config.py`; no dense global cubes |
| D7 | Pilot physics/statistics baseline | **Conditional on D4--D6** | Approve one cited baseline and its reproducible implementation boundary together with D5 | [Methodology](methodology.md); D5/D6/D7 collectively authorize only the smallest vertical slice |
| D8 | ML eligibility | **Optional; after validated D7 baseline results** | Approve or decline an ML comparison after the untouched final evaluation demonstrates the baseline result | Requires baseline comparison, tolerance, OOD detector, and fallback |
| D9 | Peril scale-out | **Deferred** | Approve each next peril separately after its evidence/data/validation package is ready | [Plan](PLAN.md); no blanket multi-peril method approval |
| D10 | Multi-peril integration and UQ | **Deferred** | Approve ClimateState/dependence and outer-loop UQ only after compatible peril catalogs exist | Shared conditioning must be explicit; no post-hoc unsupported dependence claims |
| D11 | Operational release | **Deferred** | Approve operational data, retention, cloud parity, environment lock, release scope, and review criteria | Requires reproducible validation and maintainer sign-off |

## Decision prompt response template

Reply using the IDs below. A partial response is sufficient: undecided items
remain blocked rather than assumed.

```text
D0: accept | revise | reject
D1: <peril>; <endpoint family>; <domain>; <retrospective|operational>;
    design draft only | targeted evidence on <gap> | scope revision
D2--D7: request a proposed pilot decision package after D1
D8: decline for pilot | evaluate ML only after validated baseline  # optional
```

## Current recommendation

Make **D0** first. If accepting it, make **D1** in the same response. The
project will then prepare one reviewable D2--D7 package for that pilot rather
than requesting speculative decisions for every peril.
