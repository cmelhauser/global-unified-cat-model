# Hersbach et al. (2020) — ERA5 global reanalysis

## Citation and access

Hersbach, H., Bell, B., Berrisford, P., et al. (2020). *The ERA5 global
reanalysis*. Quarterly Journal of the Royal Meteorological Society, 146,
1999–2049. https://doi.org/10.1002/qj.3803. The collection is publicly
discoverable through the Copernicus Climate Data Store's
[`reanalysis-era5-single-levels`](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview)
entry; a user must comply with and accept the applicable CDS terms before
retrieval. Access status: public with account/terms acceptance; do not treat it
as licence-free.

## Relevance and proposed role

The paper describes ERA5's global, hourly reanalysis record and its ensemble
uncertainty information. It supports evaluating ERA5/ERA5-Land as a common
conditioning-feature candidate for GUCM-H, not as sufficient hazard truth for
any peril. Candidate role: shared physical-context input and uncertainty
context. It is not independent validation when it is also used as a feature.

## Method and validation implications

The record supports a versioned feature-cache interface that records dataset
collection, retrieval request, time coverage, variable list, grid handling, and
checksums. Peril stages must assess scale mismatch and known product limitations
against independent observations. A final-vs-preliminary data policy must be
stated before any reproducible historical run.

## Limitations and uncertainty

Reanalysis is model- and assimilation-dependent; resolution and observation
changes constrain local extremes and long-record comparability. The ensemble is
one source of uncertainty, not an all-inclusive peril-model uncertainty estimate.

## GUCM-H decision supported

Supports a future shared-reanalysis data and cache decision. It does **not**
select a grid, variables, interpolation rule, or any peril method.
