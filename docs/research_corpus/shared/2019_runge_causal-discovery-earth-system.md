# Runge et al. (2019) — causal discovery in Earth-system time series

**Status:** **UNSELECTED — research-only evidence.** This card does not
select a causal-discovery package, a reanalysis, a `ClimateState` variable, or
a multi-peril dependence model.

## Citation and access

Runge, J., Bathiany, S., Bollt, E., et al. (2019). *Inferring causation from
time series in Earth system sciences*. **Nature Communications**, 10, 2553.
https://doi.org/10.1038/s41467-019-10105-3. The publisher's version of record
is open access under CC BY 4.0; access and licence checked 2026-08-10.

## Scope, data, and proposed role

This is an Earth-system-science perspective on causal inference from time
series, including causal hypothesis testing, causal-network analysis, driver
discovery, and physical-model evaluation. It is not a peril-hazard method,
event catalogue, reanalysis product, or validation dataset. Its examples draw
on observational and simulated Earth-system data, but it introduces no
GUCM-H candidate input and makes no public-data admission claim.

Role in accepted GF3 governance: evidence for a **research-only GF3 global
correlation/dependence workflow** that keeps exploratory correlation,
candidate causal drivers, and later hazard-dependence modeling separate.

## Relevance and method implications

The paper stresses that a statistical association can arise from a direct
effect, an indirect path, or a shared driver. Accordingly, a global
correlation atlas can be a descriptive screen, but cannot by itself establish
that one climate variable, region, or peril causes another. Causal-discovery
results also depend on explicit assumptions such as temporal ordering,
observed common drivers, time resolution, and the causal graph class.

For GF3, a future authorized research package must retain a hypothesis record for each
candidate relationship: variables, physical mechanism, spatial and temporal
support, lag convention, putative common drivers, conditioning set, and the
assumptions that would make a causal interpretation identifiable. Physical
review and independent evidence remain required before any relationship is
used in a hazard generator.

This evidence concerns **causal interpretation of time-series associations**.
It does not establish ordinary correlation as causal, does not model the
spatial footprint of an event, and does not estimate tail or cross-peril
extremal dependence. Those are distinct statistical questions requiring
event- and support-aligned analysis.

## Validation, leakage, and uncertainty implications

- Fit anomaly, trend, standardization, feature-selection, and causal-screen
  settings only on the development portion of a chronology; future information
  in a conditioning field, detrending rule, or hyperparameter search would
  leak into the apparent relationship.
- Hold out contiguous time blocks and, where transfer is claimed, spatial or
  climate-regime blocks. Preserve all records from a shared physical event in
  the same split.
- Report association uncertainty with dependence-aware resampling or another
  declared effective-sample-size treatment; adjacent gridded samples and
  autocorrelated time steps are not independent replicates.
- Test driver hypotheses against known physics and alternative plausible
  confounder sets. A result that changes materially under reasonable
  conditioning choices is a sensitivity finding, not an adopted edge.

Non-stationarity, observing-system changes, reanalysis assimilation changes,
unobserved confounding, sampling interval, and nonlinear/multiscale dynamics
all limit causal interpretation and out-of-regime transfer. A causal-screen
result is therefore neither independent validation of a peril model nor a
licence to extrapolate beyond observed climate states.

## GUCM-H decision supported

Supports **accepted GF3 global correlation/dependence governance
(Decision 0005)**:
require an auditable distinction between descriptive association, shared-driver
conditioning, and causal hypotheses before any regional peril model or
cross-peril dependence representation is proposed. It does **not** select a
method, a correlation threshold, a driver graph, a grid, a data source, or a
dependence distribution.
