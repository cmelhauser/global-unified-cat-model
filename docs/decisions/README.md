# Decision records

Use this directory for reviewable decisions that cross a peril, contract, data
source, or validation boundary. A proposal is editable until the owner accepts
it; an accepted record is immutable and may change only through a new,
superseding record. Drafts do not authorize implementation.

Every accepted record must state its acceptance date, approver, approval
reference (for example, an issue, PR, or owner message), prerequisite decision
IDs, and the evidence-snapshot commit. Pilot selection (D1) must be captured
either in its own accepted record or as an explicit, accepted section of the
pilot D2--D7 package.

Create `NNNN-short-title.md` using this structure:

```markdown
# NNNN — Decision title

Status: proposed | accepted | rejected | superseded
Date: YYYY-MM-DD
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: <decision IDs or none>
Evidence snapshot: <commit SHA or pending while proposed>
Acceptance: pending | <date, approver, reference>

## Context and corpus evidence
## Options considered
## Decision and rationale
## Validation and uncertainty consequences
## Data licence/access consequences
## Implementation boundary
```

Record grid, ClimateState, sparse schema, primary-data, method, validation, ML,
and release decisions here. Link supporting corpus records and the affected
sections of `docs/PLAN.md`.

## Decision index

| ID | Status | Owner | Scope |
|---|---|---|---|
| [0001 — Phase 1 evidence gate and pilot-decision path](0001-phase-1-evidence-gate.md) | Accepted | Christopher Melhauser | Evidence gate accepted; enabled the subsequently accepted bounded D1 intent |
| [0002 — Global retrospective tropical-cyclone wind pilot intent](0002-global-retrospective-tc-wind-pilot-intent.md) | Accepted | Christopher Melhauser | D1 selected: global retrospective TC local-wind-footprint design intent only |
| [0003 — Proposed TC wind-pilot D2--D7 package and readiness gates](0003-tc-wind-pilot-package-readiness.md) | Proposed, paused | Christopher Melhauser | Retained D2--D7 draft; resumes after the Global Foundation handoff and still requires support, terms, independent validation, and baseline gates |
| [0004 — Global Foundation re-sequencing and all-peril applicability](0004-global-foundation-resequencing.md) | Accepted | Christopher Melhauser | GF0 accepted: shared global variables, reanalysis roles, dependence research, and regionalization before every regional/peril pilot |
| [0005 — GF3 descriptive dependence and regionalization governance](0005-gf3-descriptive-dependence-governance.md) | Accepted | Christopher Melhauser | Descriptive, pre-registered, regionalized governance only; no source, data, model, or numerical result |
| [0006 — GF4-A synthetic protocol and reproducibility rehearsal](0006-gf4a-synthetic-protocol-rehearsal.md) | Accepted, scope-limited | Christopher Melhauser | Synthetic/no-primary-data rehearsal only; GF4-DP-01 data-bearing study remains requested and blocked |

## Evidence-card shorthand

Some older corpus and inventory records use TC-01, FLOOD-01, Drought D-01
through D-04, or Coastal C-01 through C-04 as evidence-card shorthand. They
are not decision records and do not grant authority. Their canonical
all-peril dependency path is defined in
[PERIL_DEPENDENCY_MAP.md](../PERIL_DEPENDENCY_MAP.md).

## Current routing

Decision 0004 governs the all-peril Global Foundation sequence and supersedes
the earlier **sequencing implication** of Decisions 0001 and 0002 without
rewriting their accepted historical evidence. Decision 0005 accepts GF3
governance and Decision 0006 accepts only the non-data GF4-A rehearsal; GF1,
GF2, and data-bearing GF4-DP-01 remain open. Decision 0002 remains the
TC-only D1 intent; Decision 0003 remains a paused TC D2--D7 proposal. Use the
[decision register](../DECISION_REGISTER.md) for the current order.
