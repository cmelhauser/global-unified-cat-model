# Pre-decision readiness review

Status: D0/D1 accepted; TC D2--D7 proposal gated; not implementation-ready
Audit date: 2026-08-09
AI contributor: theonlymuffinbot

## Outcome

No additional broad evidence pass was required before D1. The corpus now
contains 43 indexed cards across all in-scope perils, shared methodology, and
governance; targeted TC work added conditional open-ocean validation leads
without selecting a method or data product. The audit found no silent method
adoption, no accepted primary data source, and no authorized science
implementation.

The repository is **not** ready to retrieve primary data or implement a pilot.
Those intentional blockers are documented in the D2--D7 package. This is the
correct boundary, not a defect to bypass.

## What was tightened in this review

| Area | Result | Required next action |
|---|---|---|
| Decision order | One D0--D11 dependency path now controls plan, methodology, and the register | D0 is accepted; owner selects a bounded D1 intent |
| Data status | Research lead, audited lead, proposed candidate, accepted source, and screen-out now have distinct meanings | D4 assigns exact source roles and authorizes nothing until the full package is accepted |
| Authorization | D0 only authorizes decision drafting; no ambiguous Stage-01 exception remains | Accept D2--D7 collectively before retrieval or code |
| Contracts | Sparse/event/manifest invariants, high-occupancy behavior, and contract-test expectations are explicit | Resolve them in D6 for the chosen pilot |
| Validation/UQ | Lineage map, pre-registration, operational/as-of comparison, tolerance, and fallback are required artifacts | Complete D3--D5 with the baseline plan |
| Parallel work | Researchers submit isolated memos; the integrator owns shared indexes and decision records | Use the updated operating model for any pilot-design wave |

## Remaining, deliberately conditional work

1. The owner selected a bounded TC pilot intent in [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md); D2 must now select its physical/support boundary.
2. Re-check live product terms and access at the time D4 names an exact
   version; public display today is not a continuing licence.
3. Define the independent validation route at the native support of the pilot
   endpoint. If it cannot be made independent, reduce the claim or retain it as
   diagnostic-only.
4. Decide retrospective versus as-of operational behavior before using mutable
   products or any reanalysis-derived benchmark.
5. Create the first grid, schema, stage IDs, and source manifest only after the
   compatible package is accepted.

## Go/no-go rule

**Go for D2 design:** evidence, audit, D1, and ownership documents are complete
and internally sequenced. [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md)
records the remaining targeted gates.

**No-go for implementation:** any missing D2--D7 field, unresolved licence,
non-independent claimed validation, missing sparse/contract test, or absent
owner acceptance blocks primary-data retrieval and science code.

See [the decision register](DECISION_REGISTER.md) and
[pilot decision package](PILOT_DECISION_PACKAGE.md) for the controlled next
steps.
