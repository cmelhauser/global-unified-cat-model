# 0009 — GF4-DP-01 review-package preparation authorization

Status: accepted, scope-limited
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decisions 0004, 0005, 0007, and 0008 accepted
Evidence snapshot: `d81493f7a4a9bba7da3cc22b3aa8effa4d1f91cb`
Acceptance: 2026-08-10 — Christopher Melhauser, explicit `1` response to the
plain-language next-step prompt in this task; authorizes review-package
preparation only

## Context and corpus evidence

GF1 and GF2 are now accepted as governance-only decisions, and Decision 0005
already accepts GF3 descriptive dependence/regionalization governance. The
[GF4 controlled-study request](../GF4_CONTROLLED_STUDY_PACKAGE.md) defines the
fields that must be present before the owner can separately accept or decline a
data-bearing GF4-DP study.

The owner selected the safe next action: prepare that exact review package.
The work may consolidate existing corpus evidence, official product metadata,
terms pages, candidate source-lineage findings, and a proposed `GF3-H-ID`.

## Options considered

| Option | Description | Consequence |
|---|---|---|
| A | Prepare an exact GF4-DP-01 review package | Produces a reviewable proposal; a separate owner decision is still required before any data-bearing work |
| B | Run only the already accepted GF4-A synthetic rehearsal | Allows no-primary-data process checks but does not prepare the study decision |
| C | Defer GF4 work | Leaves the data-bearing package unprepared |

## Decision and rationale

**Option A is accepted, with a strict scope limit.** The integrator may prepare
one proposed, context-only GF4-DP-01 package with a candidate scientific
question, candidate exact sources, terms/access register, lineage and
pairwise-independence matrix, blocked study design, reproducibility/resource
plan, and explicit stop criteria.

This is **not** acceptance of the GF4-DP-01 study. The later package must be
returned to Christopher Melhauser for an explicit accept, revise, or decline
decision. It must not treat preparation as a source selection, a terms outcome,
or an authorization to retrieve or analyze data.

## Validation and uncertainty consequences

The proposed package must specify, but not execute, a pre-registered
`GF3-H-ID`, native-support/crosswalk boundary, complete blocks, holdouts,
purge/embargo, uncertainty and multiplicity controls, stability/abstention
rules, and independent reproducibility review. No numerical result or
validation claim is permitted during package preparation.

## Data licence/access consequences

Candidate sources remain research leads. Preparation may inspect public terms
and metadata, but it may not accept a licence, credential, account agreement,
or permitted-use conclusion; download or retain primary data; or create a
cache or data artifact. The final package must name the owner-authorized person
who may make any future terms decision.

## Implementation boundary

This decision authorizes documents only. It does not authorize a data-bearing
study, primary-data retrieval, cache, grid, schema, pipeline stage, peril
method, source role, validation claim, scientific result, GF5, or any
peril-local D2--D7 work.
