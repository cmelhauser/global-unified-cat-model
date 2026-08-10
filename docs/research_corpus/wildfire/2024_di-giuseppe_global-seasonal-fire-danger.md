# Global seasonal prediction of fire danger (GEFF)

## Bibliographic and access record

Di Giuseppe, F., Vitolo, C., Barnard, C., et al. (2024), “Global seasonal
prediction of fire danger,” *Scientific Data*, 11, 128.
[https://doi.org/10.1038/s41597-024-02948-3](https://doi.org/10.1038/s41597-024-02948-3).
The current CEMS/ECMWF [user guide](https://confluence.ecmwf.int/spaces/CEMS/pages/340760643/User%2BGuide)
(updated 2024-10-15) describes the associated CEMS-Fire seasonal product and
its access paths.

The article is open access. CEMS/ECMWF describes historical seasonal data as
available through the Climate Data Store; real-time products have separate
EFFIS/GWIS access routes. A candidate input cannot be accepted until the exact
dataset identifier, current Copernicus terms and attribution requirements,
access/registration conditions, retrieval timestamp, and version/ensemble
metadata are recorded in the controlled data inventory.

## Scope and evidence

- **Peril/domain:** global, daily, weather-based seasonal fire-danger
  predictions and hindcasts, not observed ignitions, perimeters, burned area,
  suppression, emissions, exposure, or loss.
- **Inputs/public status:** GEFF drives Canadian FWI, U.S. NFDRS, and Australian
  McArthur Mark 5 index families from ECMWF SEAS5 ensembles. The service
  documentation reports 25 ensemble members through 2016 and 51 afterwards;
  it also distinguishes 1981–2016 hindcasts initialized from ERA-Interim from
  2017-onward forecasts initialized from operational analysis.
- **Candidate role:** a public operational benchmark, a source of explicit
  meteorological ensemble uncertainty, or a comparator to an independently
  reproduced physics/statistics baseline. It is not an automatically eligible
  primary input.

## What this adds beyond existing wildfire evidence

The existing GEFF/ERA5 card describes historical fire-danger reanalysis.
This newer record adds a **seasonal ensemble** product, an explicit
hindcast-to-operations discontinuity, and an official data-description/verification
reference. It therefore strengthens the requirement to separate retrospective
skill claims from prospective operational performance; it does not select GEFF
or replace the historical-reanalysis candidate.

## Candidate method options — all unselected

1. Establish a transparent, one-index weather baseline and compare it with the
   three GEFF index families, preserving their incompatible scales rather than
   pooling raw values.
2. Use the published ensemble as a benchmark uncertainty source and compare it
   with a separately specified weather/observation sensitivity ensemble.
3. Apply post-processing only after a pre-specified, time-blocked hindcast
   evaluation and retain the uncorrected physical baseline as a fallback.

No index system, bias correction, seasonal target, forcing, ensemble use, or
forecast-product role is selected by this card. A learned post-processing
method would additionally require the project ML gate: a physics/statistics
baseline, out-of-sample tolerance, OOD detector, and fallback.

## Validation implications

- The 1981–2016 reforecast period and 2017-onward operational period have
  different initialization regimes. Randomly mixing them would contaminate a
  skill assessment; report each separately and reserve a chronologically later
  operational-like period.
- Score probabilistic quantities with proper scores and calibration/reliability
  diagnostics as well as thresholded discrimination; also score event onset,
  duration, and spatial footprint against a declared independent burned-area or
  perimeter target. Fire-danger skill alone is not burned-area skill.
- Block validation by time and ecoregion/biome, stratify by season and index
  family, and freeze the actual release and ensemble membership used. Do not
  validate against a target or feature sharing undeclared upstream forcing.

## Assumptions, uncertainty, and limitations

- Seasonal meteorological fire danger represents conducive weather, not human
  ignition, suppression, fuel treatment, or final fire behavior.
- Ensemble changes, forecast-system replacement (the documentation anticipates
  a future SYS6 transition), reforecast/forecast initialization differences,
  local-time conventions, and model-index structural differences are material
  sources of nonstationarity.
- Public availability does not prove a stable operational API or unrestricted
  redistribution. The eventual manifest must capture the CDS/EFFIS/GWIS route,
  licence/attribution terms, delayed/revised data behavior, and version.

## GUCM-H decision supported

Supports a future **wildfire seasonal baseline, ensemble-uncertainty, and
hindcast-to-operations validation decision**. The decision must declare the
hazard target, index scale/threshold treatment, historical versus prospective
split, proper scoring/tolerance, upstream-dependence map, and fallback. No
product or method is adopted.
