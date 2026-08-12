# 0011 — GF4-DP-01 H01 Earthdata account and terms-review exception

Status: accepted, scope-limited
Date: 2026-08-11
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decision 0010 accepted
Evidence snapshot: `c9145ae`
Acceptance: 2026-08-11 — Christopher Melhauser, explicit `Decision 0011:
accept exact Earthdata account and terms-review exception` response in this task

## Context and corpus evidence

Decision 0010 accepts the H01 design but explicitly holds account or credential
use, provider terms acceptance, requests, retrieval, cache creation, analysis,
and scientific results until a completed execution manifest receives a separate
owner acceptance. H01 retains MERRA-2 `M2IMNPASM_5.12.4` only as a structural-
sensitivity path; it is not a globally selected product or independent
validation source.

The H01 [access audit](../GF4_DP_01_H01_ACCESS_AUDIT.md) records that the GES
DISC collection uses Earthdata Login for data access. Christopher Melhauser is
the H01 terms decision-maker, but no Earthdata account currently exists. The
exact account terms and named-holder record therefore cannot be documented from
the existing account state. This proposal resolves only that documentation
impasse. It does not alter H01's source role, period, scientific question,
support, method, or execution hold.

## Options considered

| Option | Description | Consequence |
|---|---|---|
| A | Authorize one narrow Earthdata account creation and terms-review action for the named H01 owner | Allows the owner to inspect and accept the account terms needed to document a future MERRA-2 access conclusion; no data action is authorized |
| B | Retain the current account/terms hold | Keeps H01 no-go because the account-specific terms record cannot be completed |
| C | Remove MERRA-2 from H01 | Requires a revision to the accepted H01 design and removes the structural-sensitivity path |

## Proposed decision and rationale

**Option A is accepted.** Christopher Melhauser may personally create or use
one Earthdata Login and
review/accept only the then-current account terms required for it. The account
must be in Christopher Melhauser's name and used only to document the future
H01 MERRA-2 terms/access conclusion.

This narrow exception ends immediately after the account and terms evidence is
recorded in the H01 execution manifest. It does not itself conclude that
MERRA-2 may be used, retained, transformed, or redistributed for H01. Those
conclusions remain manifest fields requiring the owner's later execution-
manifest decision.

## Validation and uncertainty consequences

This accepted administrative action creates no data, analysis, association,
validation, or uncertainty result. It does not change the H01 restrictions:
OISST-to-MERRA-2 independence remains `unproven`; ERA5-to-MERRA-2 remains
structural sensitivity only; and no agreement can be called validation or
truth.

## Data licence/access consequences

This record authorizes only these owner-performed actions:

1. create or use the named Earthdata Login and review/accept its then-current
   account terms; and
2. record the account-holder identity, official terms URL/version or captured
   text, review/acceptance date, collection-access requirement, attribution,
   and any stated restrictions in the H01 execution manifest.

It does **not** authorize a collection/granule request, download, browse or
enumeration of data assets, subsetting, API call, token or credential sharing,
data retention, checksum, cache, transformation, analysis, or result. The AI
must never receive, store, or use a credential. If any presented term is
incompatible with the H01-only, private five-year retention and no-
redistribution intent, stop and return the manifest to the owner as `revise`.

## Implementation boundary

This accepted record authorizes no code, synthetic fixture, data-bearing
implementation, source request, cache, grid, schema, pipeline, GF5 handoff,
or peril-local D2--D7 work. Its acceptance would be a narrow exception to the
account/terms-review portion of Decision 0010's hold only. All other Decision
0010 controls remain in force, and H01 still requires a complete independently
reviewed execution manifest and a separate explicit owner acceptance before
any data-bearing action.

Any changed scope requires a new decision record. The Earthdata account/terms
record must be attached to the H01 execution manifest before its separate,
complete-manifest acceptance can be requested.
