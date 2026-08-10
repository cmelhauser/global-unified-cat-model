# GTSM-ERA5-E 1950–2024 global tide-and-surge extension

**Record type:** data, physical-method, and extreme-value evidence; not a
method adoption
**Peril:** coastal still water level (tide, storm surge, annual mean sea-level
component); not wave/runup or inland inundation
**GUCM-H decision supported:** Coastal C-02/C-03 candidate contemporary
historical benchmark, provenance gate, and return-level uncertainty design.

## Citation and access

Aleksandrova, N., Veenstra, J., and Muis, S. (2025), *GTSM-ERA5-E dataset –
Global dataset of storm surges and extreme sea levels for 1950–2024 based on
the ERA5 climate reanalysis*, Zenodo, version 2,
[https://doi.org/10.5281/zenodo.14671593](https://doi.org/10.5281/zenodo.14671593).
The associated manuscript is an ESSD discussion preprint: Aleksandrova, N.,
Veenstra, J., and Muis, S. (2025), “Global dataset of storm surges and extreme
sea levels for 1950–2024 based on the ERA5 climate reanalysis,”
[https://doi.org/10.5194/essd-2025-471](https://doi.org/10.5194/essd-2025-471).

The Zenodo landing page provides a DOI and downloadable material, but its
displayed rights field did not identify a licence when reviewed on 2026-08-09.
The time series are also distributed through the Climate Data Store under
DOI [10.24381/cds.a6d42d60](https://doi.org/10.24381/cds.a6d42d60). Treat the
data as publicly accessible but **not yet cleared as a GUCM-H input** until the
exact version, licence/terms, data-store conditions, forcing/source lineage,
and reproducible retrieval are recorded. The manuscript was under review when
the dataset record was checked; no claim below treats it as final
peer-reviewed evidence.

## What is new versus existing coastal evidence

This is a successor-style extension of the existing 2016 GTSR card: it uses
GTSMv3.0 and ERA5/back-extension rather than the older GTSMv2/ERA-Interim
configuration, extends the historical period to 1950–2024, and exposes time
series plus fitted extreme-value statistics. The additional decades can reduce
sampling uncertainty in return levels, but do not remove reanalysis, model,
or local-process uncertainty and do not establish independent validation.

## Physical/statistical method evidence and candidate role

The released description identifies a global hydrodynamic GTSMv3.0 chain with
tides, storm surges, and annual mean sea level. It supplies 10-minute,
hourly-mean, and daily-maximum time series, percentiles, and return levels.
The listed extreme-value configuration uses peaks over threshold with the 99th
percentile threshold, a 72-hour declustering window, and maximum-likelihood
generalised-Pareto fitting; fitted parameters are supplied.

Candidate **UNSELECTED** roles are:

1. A release-pinned physical historical still-water-level benchmark for a
   coastal baseline comparison.
2. A fixed alternative to the older GTSR card for testing sensitivity to
   historical period and model/reanalysis revision.
3. Evidence for a transparent, predeclared peaks-over-threshold comparison,
   rather than an automatic decision to use its threshold, declustering, or
   return levels.

It does not represent waves/runup, fine-scale coastal hydraulics, barriers,
river interaction, vertical land motion, or inland inundation. It must not be
translated into a dense global event cube; any future event representation
remains sparse.

## Validation and uncertainty implications

- The release reports agreement checks against observed and modelled sea levels,
  but its published validation lineage is not an independent GUCM-H test.
  Hold out stations, periods, and storm classes not used in configuration,
  calibration, or selection, and check for gauge assimilation/source overlap.
- Compare time-series components, annual/block maxima, exceedance frequencies,
  and fitted return levels. Stratify by tropical/extratropical storm regime,
  tide range, coast type, record length, and data completeness.
- Pre-specify sensitivity tests for threshold, declustering interval, fit
  method, sample period, and non-stationarity/mean-sea-level treatment. Report
  parameter and sampling uncertainty alongside structural and forcing error.
- Maintain datum metadata and validate any conversion before linking water
  level to terrain or an inundation model. Water-level agreement cannot be
  counted as inundation validation.

## Limitations and decision gate

The global barotropic model omits or coarsely represents local processes;
extreme tropical-cyclone forcing, waves, and local bathymetry remain material
sources of error. A longer record does not make unprecedented or poorly
resolved extremes physically observed. Product and manuscript revisions may
change reproducibility.

Coastal C-02/C-03 must decide whether this exact release can be used, its
licence and provenance status, role relative to GESLA and older GTSR, component
scope, independent split, and tolerated error. All proposed roles and methods
remain **UNSELECTED** until an accepted decision record authorises them.
