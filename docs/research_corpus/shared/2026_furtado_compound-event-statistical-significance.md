# Furtado et al. (2026) — climate-data preprocessing for dependence research

**Status:** **UNSELECTED — research-only evidence.** Despite this file's
GF3-oriented name, the cited paper is a climate-prediction preprocessing
guideline, not a compound-event hazard model or a test of a specific
multi-peril relationship.

## Citation and access

Furtado, J. C., Molina, M. J., Arcodia, M. C., Anderson, W., Beucler, T.,
Callahan, J. A., Ciasto, L. M., Gensini, V. A., L'Heureux, M., Pegion, K.,
Pérez-Carrasquilla, J. S., Sonnewald, M., Takahashi, K., Xiang, B., &
Zimmerman, B. G. (2026). *Setting the standard: Recommended practices for
data preprocessing in data-driven climate prediction*. **Bulletin of the
American Meteorological Society**, 107(6), E1386–E1401.
https://doi.org/10.1175/BAMS-D-24-0292.1. The publisher hosts the version of
record; access checked 2026-08-10. Verify exact reuse terms before
redistributing figures or text.

## Scope, data, and proposed role

This guidance addresses anomalies, detrending, standardization,
spatiotemporal autocorrelation, effective sample size, data splits, and
extreme/non-Gaussian variables in data-driven climate prediction. It is not a
hazard dataset and names no GUCM-H reanalysis, observation product, or peril
endpoint as selected. Its ERA5 case study is methodological illustration, not
an independent-validation source or an approved GUCM-H input.

Role in accepted GF3 governance: evidence for preprocessing controls in **global
correlation/dependence research**, especially before evaluating whether
global anomaly or co-occurrence patterns are statistically distinguishable
from seasonality, trend, and autocorrelation.

## Relevance and method implications

The paper explains that anomaly definition, baseline period, trend treatment,
and feature scaling change the relationship a climate analysis estimates.
Autocorrelation and covariance reduce effective sample size, while use of
future observations in climatology, detrending, scaling, or feature selection
can inflate apparent skill.

For GF3, each global association diagnostic should record whether it uses raw
values, seasonal anomalies, detrended anomalies, or a time-varying baseline;
which spatial support is used; and whether transformations were estimated
inside each development split. A future global correlation atlas should compare
these alternatives rather than present one preprocessing choice as the
physical relationship.

Preprocessing can make an association estimate reproducible; it cannot turn
correlation into causation, establish a causal driver, or estimate spatial and
tail dependence by itself. Joint-extreme, footprint, and cross-peril claims
still need event-aligned data, appropriate extremal/spatial diagnostics,
physical interpretation, and independent validation.

## Validation, leakage, and uncertainty implications

- Use chronology-respecting development, tuning, and final-test periods; fit
  anomaly climatologies, detrending, normalization, imputation, feature
  selection, and any regionalization only within the permitted development
  data.
- Use temporal blocks with an appropriate buffer for memory and, when claiming
  geographic transfer, spatial or climate-regime blocks. Random pixel/day
  splits overstate precision in autocorrelated fields.
- Report effective-sample-size or dependence-aware uncertainty treatment,
  block definition, anomaly baseline, trend rule, transformations, and missing
  data policy with every correlation or co-occurrence result.
- Evaluate sensitivity to baseline duration, fixed versus rolling climatology,
  detrending formulation, non-Gaussian transforms, reanalysis/observation
  lineage, and the treatment of extremes. These choices can change apparent
  significance and out-of-sample behavior.

Long-term climate change and evolving observation systems make a stationary
baseline unsafe by default. Conversely, removing a trend can erase a signal
that a later retrospective or climate-conditioned question needs. The intended
estimand and time-of-availability policy must therefore be decided before a
preprocessing rule is accepted.

## GUCM-H decision supported

Supports **accepted GF3 global correlation/dependence governance
(Decision 0005)**:
require a pre-registered anomaly, trend, effective-sample-size, split, and
leakage policy for global association research before regional peril models or
cross-peril dependence options are compared. It does **not** select a
reanalysis, a climate baseline period, a statistic, a significance threshold,
a correlation model, or a hazard method.
