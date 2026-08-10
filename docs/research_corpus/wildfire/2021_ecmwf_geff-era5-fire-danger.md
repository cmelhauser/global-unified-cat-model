# ECMWF/EFFIS global fire-danger reanalysis (GEFF with ERA5)

## Bibliographic and access record

ECMWF Copernicus Knowledge Base (accessed 2026-08-09), *User Guide: Fire danger
indices historical data from the Copernicus Emergency Management Service*.
[PDF](https://confluence.ecmwf.int/download/attachments/239344103/Fire_In_CDS.pdf?api=v2&modificationDate=1634645741421&version=1).
The guide describes daily EFFIS modelled fire-danger data driven by ECMWF ERA5
historical reanalysis and the publicly available Global ECMWF Fire Forecast
Model (GEFF). It states that GEFF implements the Canadian FWI, U.S. NFDRS, and
Australian McArthur Mark 5 systems. The guide cites Van Wagner (1987),
*Development and structure of the Canadian Forest Fire Weather Index System*,
Canadian Forestry Service Technical Report 35.

Data availability is through the Copernicus/ECMWF ecosystem and requires the
exact dataset landing page, current licence, registration/API conditions,
version, and retrieval limits to be recorded before acceptance. Copernicus terms
are product-specific; availability is not assumed from this guide alone.

## Scope and evidence

- **Peril/domain:** global daily weather-based fire-danger indices over the
  ERA5 period; fire weather, not observed ignition or burned area.
- **Inputs:** ERA5 meteorological forcing. The guide describes FWI inputs as
  noon local-standard-time temperature, relative humidity, wind speed, and
  preceding 24-hour precipitation, with recursive fuel-moisture codes.
- **Candidate role:** reproducible physics/statistics baseline feature or an
  independent implementation benchmark, subject to source-access acceptance.

## Candidate roles and method options — not selected

- Compare a Canadian-FWI-based baseline with NFDRS- or McArthur-based fire
  danger features and with direct ERA5-derived weather features.
- Use an existing GEFF reanalysis as a benchmark only, or compute indices from
  approved meteorological data; these choices have different reproducibility and
  dependence implications.
- Keep fire-danger conditioning separate from an observed burned-area target,
  ignition process, and event-size/footprint model. No approach is selected.

## Validation implications

- Validate the numeric index reproduction separately from the relation between
  an index and observed fire occurrence/burned area.
- Use temporally and geographically blocked evaluation; recursive moisture
  codes require correct state initialization/warm-up handling and make random
  daily splits invalid.
- Evaluate across fuel/biome and hemispheric seasonal regimes. A global score
  can conceal systematic regional failure.

## Assumptions, uncertainty, and limitations

- Fire-weather indices express relative danger under their system assumptions;
  they are not fire occurrence, suppression, emissions, loss, or a complete
  representation of fuel/topography/human ignition.
- Reanalysis weather, local-noon conversions, accumulated precipitation,
  initialization, and regional calibration all contribute uncertainty.
- This comparison source does not establish that any one index transfers
  globally without OOS evidence.

## GUCM-H decision supported

Supports the future **wildfire physics/statistics baseline and weather-feature
provenance decision**. Required owner choices include index family, local-time
convention, state initialization, eligible forcing product, and the observation
target used for OOS validation. No method is adopted.
