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
| [0006 — GF4-A synthetic protocol and reproducibility rehearsal](0006-gf4a-synthetic-protocol-rehearsal.md) | Accepted, scope-limited | Christopher Melhauser | Synthetic/no-primary-data rehearsal only; its [control record](../GF4_A_SYNTHETIC_REHEARSAL.md) passed and no data-bearing GF4-DP study is accepted |
| [0007 — GF1 all-peril variable and physical-hypothesis governance](0007-gf1-global-variable-governance.md) | Accepted, governance-only | Christopher Melhauser | All-peril physical-hypothesis, support, leakage, and prohibited-role controls; no variable, source, or data selection |
| [0008 — GF2 global source-role, terms, and lineage governance](0008-gf2-global-source-role-governance.md) | Accepted, governance-only | Christopher Melhauser | Layered source-role, terms, vintage, provenance, and independence controls; no product, terms, or data acceptance |
| [0009 — GF4-DP-01 review-package preparation authorization](0009-gf4dp01-package-preparation-authorization.md) | Accepted, scope-limited | Christopher Melhauser | Documents-only preparation of one proposed GF4-DP-01 review package; no data-bearing study or source/data authorization |
| [0010 — GF4-DP-01 H01 controlled-study design acceptance and execution hold](0010-gf4dp01-h01-design-acceptance.md) | Accepted, scope-limited | Christopher Melhauser | H01 research design accepted; execution remains held pending a separate owner-approved execution manifest, with no provider terms, retrieval, or analysis authorization (manifest accepted 2026-10-04) |
| [0011 — GF4-DP-01 H01 Earthdata account and terms-review exception](0011-gf4dp01-h01-earthdata-terms-review.md) | Accepted, scope-limited | Christopher Melhauser | Owner-only Earthdata account and terms review for MERRA-2; no request, data access, retention, analysis, or execution authority |

## Evidence-card shorthand

Some older corpus and inventory records use TC-01, FLOOD-01, Drought D-01
through D-04, or Coastal C-01 through C-04 as evidence-card shorthand. They
are not decision records and do not grant authority. Their canonical
all-peril dependency path is defined in
[PERIL_DEPENDENCY_MAP.md](../PERIL_DEPENDENCY_MAP.md).

## Current routing

Decision 0004 governs the all-peril Global Foundation sequence and supersedes
the earlier **sequencing implication** of Decisions 0001 and 0002 without
rewriting their accepted historical evidence. Decisions 0007 and 0008 accept
GF1/GF2 governance only; Decision 0005 accepts GF3 governance; Decision 0006
accepts only the non-data GF4-A rehearsal; Decision 0009 authorized package
preparation; and Decision 0010 accepts the
[GF4-DP-01 H01 study design](../GF4_DP_01_REVIEW_PACKAGE.md) with a hard
pre-execution hold. H01-only owner terms decisions for OISST, ERA5 and MERRA-2 are
recorded. Decision 0011 accepts only the named owner's Earthdata account and
terms review; it does not authorize a data action. No data retrieval, cache,
analysis, or scientific result was accepted until the separate
[H01 execution manifest](../GF4_DP_01_EXECUTION_MANIFEST.md) was completed and
accepted. Update 2026-10-18: the owner accepted that manifest on 2026-10-04 and
execution is staged (Stage D, analysis, is held; see the manifest). Decision 0002 remains the
TC-only D1 intent; Decision 0003 remains a paused TC D2--D7 proposal. Use the
[decision register](../DECISION_REGISTER.md) for the current order.
