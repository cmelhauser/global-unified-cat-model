# SPEI: a multiscalar precipitation–evaporative-demand drought indicator

## Citation and access

Vicente-Serrano, S. M., Beguería, S., and López-Moreno, J. I., 2010. “A
Multiscalar Drought Index Sensitive to Global Warming: The Standardized
Precipitation Evapotranspiration Index.” *Journal of Climate*, 23(7),
1696–1718. <https://doi.org/10.1175/2009JCLI2909.1>.

Open method summary: National Center for Atmospheric Research, *Climate Data
Guide — Standardized Precipitation Evapotranspiration Index (SPEI)*,
<https://climatedataguide.ucar.edu/climate-data/standardized-precipitation-evapotranspiration-index-spei>.

**Open-access status:** the NCAR method summary is openly accessible. Confirm
the article's current reuse terms before redistributing it; this card cites the
method and does not include the paper. SPEI is a method, not a primary input
dataset.

## Scope and evidence

- **Peril/domain:** meteorological and climate-related drought; intended to
  express accumulated climatic water balance at multiple time scales.
- **Spatial/temporal domain:** applicable wherever consistent precipitation and
  potential-evapotranspiration inputs and an adequate reference record exist;
  time scale is an explicit model choice.
- **Inputs:** precipitation and potential evapotranspiration (PET), converted
  to a climatic water-balance series and standardized over a reference period.
  Both inputs can be sourced from public products, but each product's licence,
  coverage, revisions, and independence must be recorded separately.

## Candidate public-data roles

- **Method evidence:** candidate temperature/evaporative-demand-sensitive
  standardized drought baseline.
- **Hazard inputs to evaluate:** public gauge/satellite precipitation or public
  reanalysis precipitation plus public reanalysis variables used to estimate
  PET.
- **Calibration:** the fitting period and distribution parameters are
  calibration artifacts, not observations; preserve their time range and code
  version in a manifest.
- **Independent validation:** assess against data not used to construct the
  selected precipitation or PET product, such as independent soil moisture,
  streamflow/groundwater, or impact observations matched to the selected
  timescale.

## Method options supported (none selected)

1. Use a standardized precipitation-only indicator as a comparator baseline.
2. Use SPEI over one or more accumulation windows, with an explicitly chosen
   PET formulation and reference period.
3. Use precipitation and PET as separate features in a later transparent
   physics/statistics model rather than collapsing them into a single index.
4. Pair an SPEI-like meteorological state with separately validated soil-water
   or hydrological states.

This card does **not** select SPEI, a PET algorithm, a reference period, a
distribution, thresholds, or an event definition.

## Independent-validation implications

- A validation set made from the same reanalysis or assimilated station network
  is not independent; split by source family, station, time, or region and
  disclose the split.
- Test multiple timescales because an index can agree for seasonal anomalies
  but fail to reproduce onset or persistence at the event timescale.
- Evaluate dry and wet-climate, high-elevation, snow-dominated, irrigated, and
  data-sparse regions separately; PET-related structural error is not globally
  uniform.

## Assumptions, limitations, and uncertainty

- PET is a modelled quantity, so temperature-only or simplified PET estimates
  can embed structural assumptions about radiation, humidity, wind, vegetation,
  and water availability.
- Standardization assumes a defensible reference climatology; non-stationarity
  and short/inhomogeneous records affect tail estimates.
- A climatic water-balance index is not a direct measure of soil moisture,
  streamflow, groundwater, crop stress, or losses. GUCM-H remains hazard-only
  and must not infer vulnerability or damage from it.

## GUCM-H decision supported

**Drought D-02 — choose whether a precipitation–PET standardized index is an
approved meteorological drought baseline and, if so, specify input family,
PET method, reference period, accumulation windows, validation split, and
fallback.**

## Integration note for the corpus/data integrator

Link this card to each candidate precipitation and reanalysis/PET product; do
not treat “SPEI” itself as an input dataset in the public-data inventory.
