# 0007 — GF1 all-peril variable and physical-hypothesis governance

Status: accepted
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decision 0004 accepted
Evidence snapshot: `d81493f7a4a9bba7da3cc22b3aa8effa4d1f91cb`
Acceptance: 2026-08-10 — Christopher Melhauser, explicit `1` response to the
plain-language GF1 owner prompt in this task; governance-only acceptance

## Context and corpus evidence

The all-peril [Global variable ontology](../GLOBAL_VARIABLE_ONTOLOGY.md) and
[Global Foundation owner-review package](../GLOBAL_FOUNDATION_OWNER_REVIEW.md)
translate the accepted GF0 large-scale-first sequence into source-agnostic
physical-context controls. They are supported by the
[all-peril dependency map](../PERIL_DEPENDENCY_MAP.md) and the indexed research
corpus. They require a named physical question, native spatial/temporal support,
reference time, lag/window, confounders, target/proxy verdict, leakage controls,
and prohibited roles before a variable/source pair can be proposed.

The package keeps material hazard distinctions explicit: rainfall is not flood;
fire danger is not ignition, spread, perimeter, or burned area; water level is
not coastal inundation; and a reanalysis is not local hazard truth or
independent validation by default.

## Options considered

| Option | Description | Consequence |
|---|---|---|
| A | Accept the GF1 all-peril physical-hypothesis, support, and leakage governance as written | Establishes mandatory research guardrails without selecting variables, sources, or methods |
| B | Revise GF1 | Retains the gate while specific guardrails are reconsidered |
| C | Defer GF1 | Keeps data-bearing GF4-DP and GF5 blocked |

## Decision and rationale

**Option A is accepted.** Every later shared-context proposal must start from a
source-agnostic physical hypothesis and the required field record in
`GLOBAL_VARIABLE_ONTOLOGY.md`. It must preserve the peril-specific endpoint
distinctions, support/crosswalk limits, confounders, as-of boundary, complete
event/block integrity, and target/proxy and lineage checks defined there.

This decision accepts governance only. It does **not** select a variable family,
feature list, data product, grid, ClimateState, source role, endpoint, method,
or validation route. It does not authorize credentials, terms acceptance, data
retrieval, caching, analysis, or implementation.

## Validation and uncertainty consequences

Any future use must pre-register native support, temporal orientation,
development-only preprocessing, final holdouts, regionalization crosswalk, and
the relevant confounder/observing-era strata. A variable cannot be promoted by
correlation alone, regridding cannot create event-scale information, and a
target proxy cannot be disguised as an upstream driver.

## Data licence/access consequences

No product or provider terms are accepted. Exact collection/version, access,
licence, provenance, and pairwise-independence findings remain a separate GF2
and later data-bearing-package requirement.

## Implementation boundary

GF1 closes the all-peril variable-governance gate only. It does not authorize
the data-bearing GF4-DP-01 study, GF5, any peril-local D2--D7 package, a cache,
grid, schema, pipeline stage, peril model, or numerical result.
