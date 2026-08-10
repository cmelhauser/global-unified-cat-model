# 0004 — Global Foundation re-sequencing and all-peril applicability

Status: accepted
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decision 0001 accepted; Decision 0002 is contextual only
Evidence snapshot: 587e3eec3b91f652657f9ca67930015b905bfcf3
Acceptance: 2026-08-10 — Christopher Melhauser, owner messages in this task
establishing global-first sequencing and applying it to all in-scope perils

## Context and corpus evidence

Decision 0002 remains a valid, accepted design intent for a future global
retrospective TC wind pilot, but it is not a prerequisite for the Global
Foundation or any other peril. The owner has requested that the project first
work at the global scale: common variables, reanalysis selection, dependence
research, then regional/peril-specific models. The owner further directed that
this sequence applies to every current in-scope peril: tropical cyclone, severe
convection/hail, flood, wildfire, drought, and coastal inundation.

The shared corpus supports this order. ERA5/ERA5-Land/MERRA-2/JRA-3Q evidence
supports role-specific global context rather than a universal truth source.
Compound-event, causal-discovery, and spatial-extremes evidence supports
mechanism-specific, blocked, regionalized dependence research rather than a
single global correlation model. See
[GLOBAL_FOUNDATION_EVIDENCE_SYNTHESIS.md](../GLOBAL_FOUNDATION_EVIDENCE_SYNTHESIS.md)
and [GLOBAL_FOUNDATION_PLAN.md](../GLOBAL_FOUNDATION_PLAN.md).

## Options considered

| Option | Description | Consequence |
|---|---|---|
| A | Accept Global Foundation first | Pause the next TC D2 choice; create GF0--GF5 research/design gates before regional/peril packages |
| B | Retain TC-first sequence | Continue the current D2 open-ocean versus all-surface TC endpoint choice before shared global foundation work |

## Decision and rationale

**Option A is accepted.** Insert the following non-implementation path before
any new regional/peril-specific D2 package:

    GF0 charter -> GF1 variables -> GF2 source roles -> GF3 dependence/regionalization
      -> GF4 disposition: controlled research-data package only with separate owner acceptance
      -> GF5 Global Context Contract
      -> one peril-local D1-equivalent intent
      -> D2--D7 peril package

The rationale is to establish auditable shared context and avoid designing any
peril method around unexamined reanalysis assumptions or misleading global
correlations. The path is research-first and preserves the project’s
physics-to-statistics-to-ML rule.

This acceptance does not turn the Global Foundation into a universal method:
each peril retains its own endpoint, event definition, inputs, regional
support, validation source, uncertainty model, and physics/statistics baseline.
Every later D2--D7 package and D9 scale-out proposal must reference the
accepted Global Context Contract when one exists and the
[all-peril dependency map](../PERIL_DEPENDENCY_MAP.md).

## Validation and uncertainty consequences

GF3 must distinguish shared drivers, within-peril spatial dependence,
cross-peril mechanisms, serial clustering, and cross-region concurrence.
It must pre-register seasonal/anomaly/trend handling, support, lags,
autocorrelation/multiplicity treatment, blocked stability tests, source
sensitivity, and uncertainty. The default is conditional independence after
shared climate context; residual coupling requires later evidence.

## Data licence/access consequences

No source is selected or retrieval-authorized here. GF2/GF4 must audit exact
versions, terms, final/preliminary vintages, source lineage, manifests, and
retention. This record does not authorize credentials acceptance, data
retrieval, a cache, or any generated artifact.

## Implementation boundary

This record changes planning order only. It does not authorize a numeric grid,
schema, constants, feature cache, model code, pipeline stage, regional/peril
implementation, or generative multi-peril dependence model. GF4 remains the
separate authorization boundary for any controlled global research study; D10
remains the future decision for generative multi-peril dependence/UQ.
