# Global dependence research protocol

Status: GF3 governance accepted by Decision 0005; descriptive and non-authorizing
Date: 2026-08-10
Decision supported: GF3

## Scope

Any future data-bearing GF4-DP research output may be a hypothesis-led
dependence atlas, not a universal correlation/covariance matrix or a generative
multi-peril model. It must separate shared drivers, within-peril spatial
structure, cross-peril mechanisms, serial clustering, and cross-region
concurrence. GF3 governance and GF4-A authorize no such output.

Every hypothesis must start from an allowed interface in the
[all-peril dependency map](PERIL_DEPENDENCY_MAP.md). The map's default
conditional-independence and endpoint/interface exclusions apply unless a
later dedicated decision supersedes them.

## Required hypothesis and estimand record

Before analysis, every relationship receives a stable `GF3-H-ID`. It records
an estimand rather than only a narrative hypothesis:

| Field | Required content |
|---|---|
| Mechanism and interface | Named mechanism class, peril/interface, endpoint or event system, and excluded neighbouring-peril components |
| Support and timing | Analysis unit, native support, temporal anchor, expected lag/sign, accumulation/declustering window, and crosswalk version |
| Conditioning and lineage | Confounders/conditioning set, season/regime, source-lineage and pairwise-independence verdict, and response/proxy boundary |
| Comparator | Null or baseline, association measure(s), threshold/tail diagnostic boundary, and hypothesis family for multiplicity control |
| Evaluation | Outer holdout, inner development/tuning split, purge/embargo length, effective-block support, and planned uncertainty method |
| Result classification | `unsupported`, `exploratory`, or `replicated descriptive`; no classification establishes causation or a generative edge |

Exploratory screens may rank questions but cannot promote a driver without a
later confirmatory blocked replication and lineage review.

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
7. Only a later accepted GF5/peril-local package may consider a persistent,
   replicated descriptive relationship for a hierarchical global-to-region
   baseline. Do not impose one global response coefficient or a
   high-dimensional generic copula.

## Transform and nonstationarity controls

Treat raw, seasonally adjusted, detrended/trend-sensitive, and
climate-regime-conditioned diagnostics as different estimands. Fit climatology,
detrending, scaling, imputation, regionalization, and selection rules only
inside the development chronology. Report instability separately in margins or
trends, residual dependence, observation/support and source-vintage eras, and
regional membership/crosswalk versions. If a result is unstable, stratify it,
leave it diagnostic-only, or report it as unsupported; do not silently pool it
into a global estimate.

## Nested and purged blocked evaluation

Use outer chronological, observing-era, climate-regime, and coherent-region
holdouts with inner development/tuning splits. Keep all records from a complete
parent event and its cross-peril window in one fold. The declared temporal
purge/embargo must be at least as long as the relevant lag, accumulation,
declustering, and parent-event window. Report effective block/sample support,
not only grid-cell counts.

## Association, tail, multiplicity, and result ladder

For a support-aligned question, report a diagnostic ladder rather than one
correlation: continuous/rank or conditional association; finite-threshold or
conditional co-exceedance; and tail diagnostics only with threshold
sensitivity, marginal diagnostics, block-resampling uncertainty, and adequate
effective support. An unsupported tail estimate is `insufficient evidence`,
not zero dependence.

Define multiplicity families before analysis, for example by mechanism/interface
× measure × lag/window × crosswalk/stratum. Use a field-significance or
false-discovery-rate approach whose assumptions are stated and calibrated with a
spatial-temporal-dependence-preserving null or resampling scheme. A held-out
blocked replication and lineage review are required before the status can be
`replicated descriptive`.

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
- No causal orientation inferred from lagged or conditional association alone.
- No pooling of insufficient tail samples or historical results into a
  future-regime claim without an explicit, supported extrapolation decision.
