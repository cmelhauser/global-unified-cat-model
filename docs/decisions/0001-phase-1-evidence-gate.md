# 0001 — Phase 1 evidence gate and pilot-decision path

Status: accepted
Date: 2026-08-09
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: none
Evidence snapshot: `0ce34fea12f7b04a71a105db4f5a944989f33de0`
Acceptance: 2026-08-10 — Christopher Melhauser, owner instruction in this task

## Context and corpus evidence

GUCM-H has completed the repository substrate, its initial evidence/data
inventory, and the 2023--2026 recency pass. The shared evidence covers ERA5 as
a candidate common physical-context input, compound-event terminology for a
neutral ClimateState contract, modular event-based architecture, and current ML
evaluation discipline. Peril evidence cards are indexed in
`docs/literature_review.md`; their controlled implications are summarized in
`docs/RECENT_EVIDENCE_SYNTHESIS.md`.

This record is a review gate. It does not approve a peril method, grid,
dataset, schema, or download.

## Acceptance record

Christopher Melhauser accepted option 2 on 2026-08-10. This authorizes only a
bounded D1 pilot-intent decision and the preparation of a proposed D2--D7
package. It does not select a peril or authorize data retrieval, code, a grid,
schema, or a method.

## Options considered

1. Select a pilot peril and begin implementation before completing the evidence
   and data-inventory review.
2. Complete the evidence/data review, compare candidate pilot perils against
   explicit readiness criteria, then approve one bounded vertical slice.
3. Defer all pilot selection until a full multi-peril corpus is complete.

## Proposed decision and rationale

Propose option 2. The evidence gate authorizes preparation of one bounded D1
pilot-intent decision and its proposed D2--D7 package. It does **not** select a
pilot or conclude that a pilot can move to implementation. A later package must
identify an open-access method evidence card, exact auditable public-data leads,
a distinct validation route, uncertainty treatment, and an implementable
hazard-only physics/statistics baseline.

## Validation and uncertainty consequences

The selected pilot must pre-specify time/geographic/event splits before fitting,
separate input/calibration from independent validation where practical, report
the known scale and observing-system limitations, and state what its first
baseline does not model. No cross-peril dependence claim is approved here.

## Data licence/access consequences

Every product remains a research lead or audited lead under the
[data-admission state machine](../DATA_AVAILABILITY.md#data-admission-state-machine)
until D4 and the compatible D2--D7 package are accepted. Product identifier,
official access route, applicable terms, attribution, source lineage, and
as-of/revision policy must be checked then. Credentials or terms acceptance are
never committed.

## Implementation boundary

Allowed after acceptance: a bounded D1 pilot-intent record and a proposed
D2--D7 decision package. Not allowed under this decision alone: data download,
credentials/terms acceptance, cache creation, grid or schema finalization,
Stage-01 code, or peril hazard generation. A science vertical slice requires
the complete accepted D2--D7 package described in
[the decision register](../DECISION_REGISTER.md).

## Acceptance checklist

- [x] Each in-scope peril has a complete first evidence card.
- [x] Pilot-specific source roles, licence clearance, source-lineage map, and
  holdout controls are explicitly deferred to D2--D7.
- [x] `docs/literature_review.md` links every card.
- [x] [Candidate pilot-peril comparison](../PILOT_PERIL_COMPARISON.md) is attached.
- [x] [Recency evidence synthesis](../RECENT_EVIDENCE_SYNTHESIS.md) is attached.
- [x] Christopher Melhauser accepted this record on 2026-08-10.
