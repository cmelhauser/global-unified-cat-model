# ERA5 evidence card for tropical-cyclone conditioning

**Record type:** source evidence; not a method adoption
**Peril:** tropical cyclone
**GUCM-H decision supported:** `TC-01` candidate conditioning-data choice and provenance requirements.

## Citation and access

Hersbach, H., et al. (2020), *The ERA5 global reanalysis*, Quarterly Journal of the Royal Meteorological Society, 146, 1999–2049, doi:[10.1002/qj.3803](https://doi.org/10.1002/qj.3803). The citable dataset is Copernicus Climate Change Service, [*ERA5 hourly data on single levels from 1940 to present*](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview), doi:[10.24381/cds.adbb2d47](https://doi.org/10.24381/cds.adbb2d47).

The dataset record declares CC BY. Access is public through the Climate Data Store but requires an account and agreement to then-current terms. Record product revision, CDS request, variables, time range, grid, retrieval time, and checksums. The paper supplies scientific context; its access status is separate from dataset reuse.

## Data role and method relevance

ERA5 is a global hourly reanalysis from 1940, supplied on a 0.25-degree atmospheric grid. It is a candidate environmental-conditioning or contextual input for a TC catalogue, for example to compare fixed-climate and environment-conditioned statistics. It is not a direct observation of inner-core maximum wind, wind radii, or rainfall footprint.

Retained options are: (1) use ERA5 only as contextual stratification for an IBTrACS-based statistical baseline; or (2) condition declared occurrence/evolution variables on a limited, physically motivated set of ERA5 covariates. Neither option is selected. Both require a non-conditioned baseline first.

## Validation and uncertainty

Use complete time/basin blocks for held-out validation; do not allow hourly fields from a held-out storm period to influence feature selection. Evaluate whether conditioning improves predefined out-of-sample TC track/intensity metrics relative to the baseline, and reject it if it does not meet tolerance. An eventual ML variant must add OOD detection and a baseline fallback.

Reanalysis resolution cannot resolve TC inner-core structure, assimilation systems and observations change through time, and variables can be mutually inconsistent at a storm scale. These uncertainties prohibit using ERA5 to validate peak winds or to derive a wind footprint without a separately accepted model and independent observations.

## Non-adoption gate

The owner must approve variables, temporal coverage, revision pinning, conditioning purpose, and holdout/tolerance design in `TC-01`. Until then, ERA5 is a candidate source only and no TC implementation is authorized.
