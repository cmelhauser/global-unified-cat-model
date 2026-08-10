# 0006 — GF4-A synthetic protocol and reproducibility rehearsal

Status: accepted
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decisions 0004 and 0005 accepted
Evidence snapshot: `b0fd974d528dcc22f8e59a9396a42e0810c30967`
Acceptance: 2026-08-10 — Christopher Melhauser, explicit instruction in this
task to request/review GF4 and accept GF3--GF4; scope is deliberately limited
to the safe no-primary-data GF4-A lane

## Context and corpus evidence

The completed [GF4 controlled-study request](../GF4_CONTROLLED_STUDY_PACKAGE.md)
shows that a data-bearing GF4 study is not acceptance-ready: GF1 and GF2 are
still unresolved, and no exact source/run/terms/lineage package, `GF3-H-ID`,
crosswalk, holdout, manifest, retention plan, or resource envelope exists.

The same review identifies a safe, zero-data intermediate: a synthetic
protocol/reproducibility rehearsal that verifies required controls without
estimating any scientific relationship or promoting any source.

## Options considered

| Option | Description | Consequence |
|---|---|---|
| A | Accept GF4-A: synthetic/no-primary-data rehearsal only | Verifies process controls; cannot produce scientific or data-bearing output |
| B | Accept GF4-DP-01: data-bearing descriptive pilot | Rejected as not acceptance-ready because prerequisite governance and exact study inputs are unresolved |
| C | Defer all GF4 work | Leaves feasibility controls untested until a future package is drafted |

## Decision and rationale

**Option A is accepted.** GF4-A may use only synthetic inputs or existing
repository test fixtures that are demonstrably synthetic and contain no
primary data, to rehearse manifest completeness, chunk/tile resource logic,
no-dense-allocation safeguards, synthetic complete-event splits,
purge/embargo handling, and a synthetic multiplicity-family workflow. It may
produce only a reproducibility/control memo with synthetic inputs and pass/fail
invariants.

GF4-DP-01 remains a **requested, not accepted** data-bearing study. It cannot
start until GF1 and GF2 are accepted or otherwise resolved and an exact dated
package satisfies every requirement in the GF4 request.

## Validation and uncertainty consequences

GF4-A may test whether the process can preserve declared blocks, purges,
crosswalk-ledger fields, and resource limits. It may not calculate, interpret,
or validate an environmental, peril, tail, or cross-peril relationship. A
future GF4-DP-01 still needs its own pre-registered `GF3-H-ID`, source and
lineage verdicts, holdouts, uncertainty plan, and independent reproducibility
review.

## Data licence/access consequences

This decision accepts no source, terms, credential, download, external primary
data, or retention permission. It does not change the state of any item in
[DATA_AVAILABILITY.md](../DATA_AVAILABILITY.md).

## Implementation boundary

GF4-A authorizes no production cache, output grid, schema, pipeline stage,
peril method, data-bearing numerical study, causal claim, generative model,
GF5 handoff, or D2--D7 work. Any synthetic implementation remains separately
scoped, tested, and documented; it must stop if real data, a source decision,
or scientific interpretation becomes necessary.
