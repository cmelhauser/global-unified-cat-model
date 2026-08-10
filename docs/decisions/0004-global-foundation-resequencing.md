# 0004 — Proposed Global Foundation re-sequencing

Status: proposed
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decisions 0001 and 0002 accepted
Evidence snapshot: pending current documentation commit
Acceptance: pending

## Context and corpus evidence

Decision 0002 remains a valid, accepted design intent for a future global
retrospective TC wind pilot. The owner has requested that the project first
work at the global scale: common variables, reanalysis selection, dependence
research, then regional/peril-specific models.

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

## Proposed decision and rationale

Accept Option A. Insert the following non-implementation path between the
accepted D1 intent and pilot D2:

    GF0 charter -> GF1 variables -> GF2 source roles -> GF3 dependence/regionalization
      -> GF4 controlled research-data package (separate owner acceptance required)
      -> GF5 Global Context Contract
      -> D2--D7 pilot package

The rationale is to establish auditable shared context and avoid designing
peril methods around unexamined reanalysis assumptions or misleading global
correlations. The path is research-first and preserves the project’s
physics-to-statistics-to-ML rule.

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
implementation, or generative multi-peril dependence model. D10 remains the
future decision for the latter.
