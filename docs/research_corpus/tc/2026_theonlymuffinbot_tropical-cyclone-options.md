# Tropical-cyclone evidence synthesis: candidate inputs and method options

**Record type:** decision-relevant synthesis (evidence only; no method is adopted)
**Prepared by:** theonlymuffinbot
**Prepared:** 2026-08-09
**Peril:** tropical cyclone (TC)
**GUCM-H decision supported:** proposed `TC-01` — approve the initial TC hazard boundary, candidate input set, calibration period, and validation standard before a TC stage is designed. This record does **not** authorize an implementation or select a method.

## Scope and candidate peril boundary

The candidate is a global TC **meteorological hazard** component. Track, central-pressure/intensity, size/radii, near-surface wind, and TC-associated rainfall are distinct quantities and must not be treated as interchangeable. Coastal water level and inundation belong to the coastal lane unless a later accepted decision explicitly defines an interface. This separation avoids silently assigning storm surge or coastal flooding to TC.

No model choice is made in this card. Any eventual event representation must be sparse `(rows, cols, vals)` and must not construct a dense global event cube.

## Open sources and data roles

| Source | Citation and stable access | Public status, access, and licence caveat | Candidate role | Coverage / limitations |
|---|---|---|---|---|
| IBTrACS v04r01 | Gahtan, J., K. R. Knapp, C. J. Schreck, H. J. Diamond, J. P. Kossin, and M. C. Kruk (2024), *International Best Track Archive for Climate Stewardship (IBTrACS) Project, Version 4r01*, NOAA NCEI, doi:[10.25921/82ty-9e16](https://doi.org/10.25921/82ty-9e16). The [NCEI landing page](https://www.ncei.noaa.gov/products/international-best-track-archive) provides NetCDF, CSV, and shapefile access and the provider's preferred citation. Underlying archive: Knapp et al. (2010), doi:[10.1175/2009BAMS2755.1](https://doi.org/10.1175/2009BAMS2755.1). | Publicly distributed by NOAA; the NCEI landing page describes it as unified and publicly available. A formal reuse licence is **not stated on that page**. The integrator must record governing NOAA terms before accepting it as a primary input. Pin release, subset, download date, and checksum because the archive is updated. | Candidate historical track, intensity, and (where available) wind-radii record; calibration and held-out historical validation. | Global, multi-agency best track. The archive warns that some pre-1950 records are mismatched; agency practices and wind averaging periods are heterogeneous. Missingness and agency-source choice must be explicit. |
| ERA5 hourly single levels | Copernicus Climate Change Service (C3S), *ERA5 hourly data on single levels from 1940 to present*, doi:[10.24381/cds.adbb2d47](https://doi.org/10.24381/cds.adbb2d47); [dataset record](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview). Scientific reference: Hersbach et al. (2020), *The ERA5 global reanalysis*, doi:[10.1002/qj.3803](https://doi.org/10.1002/qj.3803). | The dataset record declares CC BY and access through the Climate Data Store; download requires an account and acceptance of current service terms. Preserve request parameters and product revision. | Candidate common environmental conditioning input and contextual comparison source; not an observation of TC peak winds. | Global, hourly, from 1940; atmospheric reanalysis nominal grid is 0.25 degrees. Its resolution and assimilation changes preclude treating it as a resolved inner-core wind observation. |

The source links above are openly reachable. The peer-reviewed articles are cited for provenance; their publisher access status must not be conflated with the public availability of the datasets.

## Method options retained for later comparison

1. **Historical statistical/resampling catalogue.** Fit basin- and season-aware occurrence, genesis, track, intensity, and termination distributions to a declared IBTrACS subset, then sample synthetic events. This is comparatively auditable and supplies a statistics baseline, but it needs explicit treatment of temporal non-stationarity, censoring, and multi-agency intensity conventions.
2. **Environment-conditioned statistical catalogue.** Condition occurrence and/or evolution distributions on predeclared ERA5 environmental variables, with a fixed historical conditioning period. This may represent variation with large-scale environments, but it increases leakage and covariate-shift risk; it needs an out-of-sample time block and an OOD detector before any ML is considered.
3. **Synthetic tracks plus deterministic intensity/downscaling.** Generate tracks consistent with a large-scale state and calculate storm evolution along them. Emanuel (2006), [*Climate and Tropical Cyclone Activity: A New Model Downscaling Approach*](https://doi.org/10.1175/JCLI3908.1), is a relevant method reference. This is an option, not a recommendation; reproducibility depends on complete parameter, boundary-condition, and ocean/atmosphere-input documentation.
4. **Parametric wind-footprint calculation after track generation.** A later selected wind-field formulation could convert track/intensity/size inputs to sparse grid values. It must first establish an open, globally suitable wind-radius source or a documented uncertainty model; a central pressure or maximum wind alone does not identify a full wind footprint.

The first two are the required physics/statistics baseline families. ML is not in scope for selection here. Any proposed ML extension must satisfy the repository's baseline, held-out validation, tolerance, OOD, and fallback requirements.

## Validation design implications

- Declare a release-pinned IBTrACS calibration subset and hold out complete seasons/years (and preferably basin-time blocks). Do not split individual six-hour points from the same storm across train and test.
- Evaluate occurrence and genesis rate, track density, translation speed, lifetime, lysis/landfall location, maximum intensity, and size/radii only where the corresponding observation exists. Report calibration, held-out, basin, and observing-era strata separately.
- Historical IBTrACS can support withheld validation but is not independent if it is also the calibration record. Before a wind-footprint output is selected, identify a separate, open validation source and an aggregation rule; this card identifies no accepted global independent wind-footprint validation dataset.
- Define tolerances before fitting: distributional (track and intensity), spatial (track-density/landfall), and event-level metrics must be linked to the selected output variable. Do not tune on the final holdout.

## Assumptions, uncertainty, and known limitations

- Best-track agency choices, observing-system evolution, wind averaging periods, missing radii, and early-record quality create structural and sampling uncertainty. A documented single-provider or WMO selection rule is required; pooling conflicting agency values without a rule is not valid.
- ERA5 is a reanalysis rather than a TC inner-core observation. It can supply covariates but must not be used to assert resolved peak winds or radii.
- Track, intensity, size, wind, rainfall, and coastal surge have different error structures. A later model must carry component-specific uncertainty and preserve dependence rather than claim independent hazards by default.
- A fixed historical climate distribution is an assumption, not a fact. Any climate conditioning needs a stated target period, OOD boundary, and fallback to the non-ML/statistical baseline.

## Decision gates and non-adoption statement

`TC-01` needs the scientific owner to decide:

1. Initial output scope: wind only, wind plus TC rainfall, or another explicitly defined meteorological quantity; and the boundary with coastal inundation.
2. The permitted IBTrACS subset/provider and its governing reuse terms, plus the calibration and held-out periods by basin.
3. Whether ERA5 is accepted as a conditioning/context source and the exact variables, product revision, and access workflow.
4. Which baseline family is compared first, the event intensity variable, independent validation source for any footprint product, and acceptance tolerances.

Until an accepted decision record resolves these gates, this material is research evidence only and must not be translated into TC production code.
