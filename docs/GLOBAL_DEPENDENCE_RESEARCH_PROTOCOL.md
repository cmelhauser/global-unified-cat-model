# Global dependence research protocol

Status: proposed, descriptive, and non-authorizing
Date: 2026-08-10
Decision supported: GF3

## Scope

The first global product is a hypothesis-led dependence atlas, not a universal
correlation/covariance matrix or a generative multi-peril model. It separates
shared drivers, within-peril spatial structure, cross-peril mechanisms,
serial clustering, and cross-region concurrence.

Every hypothesis must start from an allowed interface in the
[all-peril dependency map](PERIL_DEPENDENCY_MAP.md). The map's default
conditional-independence and endpoint/interface exclusions apply unless a
later dedicated decision supersedes them.

## Required hypothesis record

Before analysis, each tested relationship records its named variables or event
systems, physical mechanism, temporal/spatial support, expected lag/sign,
confounders, region(s), season/regime, source lineage, and intended decision
use. Exploratory screens must be labelled exploratory and cannot promote a
driver without a later confirmatory blocked test.

## Analysis sequence

1. Preserve source-native support and build an auditable analysis crosswalk
   using variable-aware transformations, masks, area weighting, and explicit
   aggregation. This does not choose a production output grid.
2. Create seasonal anomalies using only the development-period climatology.
   Report raw, seasonally adjusted, and trend-sensitive/detrended results
   where scientifically meaningful.
3. Compare linear/rank association, lagged association, conditional
   association, threshold co-exceedance, and tail dependence only when the
   variable/event support makes each measure meaningful.
4. Account for spatial and temporal autocorrelation with block resampling or
   effective sample-size methods; control field-wise multiplicity with
   spatially suitable resampling/field-significance procedures.
5. Evaluate association stability across withheld time blocks, climate regimes,
   regions, observing eras, and independently structured source families.
6. Keep correlation separate from causation. A causal/discovery analysis, if
   later useful, is a physically constrained hypothesis screen with its
   assumptions documented.
7. Move any persistent relationship into a hierarchical global-to-region
   baseline. Do not impose one global response coefficient or a high-dimensional
   generic copula.

## Dependence categories and default treatment

| Category | First treatment | Minimum evidence before a later model edge |
|---|---|---|
| Shared climate drivers | Versioned ClimateState/anomaly/regime metadata | Physical hypothesis, stable blocked association, source/lineage review |
| Within-peril spatial dependence | Event-system/footprint physics first | Observed support and a regional spatial-extremes/residual comparison |
| Cross-peril dependence | Conditional independence after shared state | Named mechanism, aligned support, independent lineage, tail/conditional diagnostic, blocked stability, UQ |
| Serial clustering | Seasonal/climate-state-varying occurrence plus clustering diagnostic | Complete-event splits, inter-arrival evidence, and an alternative baseline |
| Cross-region concurrence | Explicit region-pair/time-window co-occurrence and tail diagnostics | Stable regional result and multiplicity-controlled uncertainty |

## Validation and uncertainty

Use whole-event, time-block, spatial-block, basin/region, climate-regime, and
observing-era holdouts. All hazards from one parent event window stay in one
fold. Report uncertainty for source choice, anomaly baseline, trend method,
region map, threshold, lag, dependence family, sampling/coverage, and
nonstationarity. A relationship that is not stable under this protocol remains
a diagnostic only.

## Prohibitions

- No raw worldwide Pearson matrix presented as causation or tail dependence.
- No random grid-cell/day split.
- No selection of variables only because their correlation is high.
- No universal copula, joint event generator, or ML dependence model under GF3.
- No primary-data retrieval, feature cache, grid, schema, or peril-stage code.
