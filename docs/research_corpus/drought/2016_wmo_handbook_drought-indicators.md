# WMO/GWP handbook of drought indicators and indices

## Citation and access

World Meteorological Organization (WMO) and Global Water Partnership (GWP),
2016. *Handbook of Drought Indicators and Indices*. Integrated Drought
Management Tools and Guidelines Series 2, WMO-No. 1173. Geneva, Switzerland.
Open PDF: <https://www.gwp.org/globalassets/global/about-gwp/publications/integrated-drought-management-programme/gwp_handbook_of_drought_indicators_and_indices_2016.pdf>.

**Open-access status:** freely available from the WMO/GWP Integrated Drought
Management Programme. This is guidance and not a primary gridded dataset.

## Scope and evidence

- **Peril/domain:** meteorological, agricultural, hydrological, and
  socio-economic drought; globally applicable guidance.
- **Spatial/temporal domain:** no prescribed grid or event duration. The
  handbook emphasises that drought type and accumulation window must fit the
  application, rather than treating one index as universally sufficient.
- **Inputs described:** precipitation; temperature and potential
  evapotranspiration; soil moisture; streamflow; groundwater; snow; and impact
  observations. Their public status is product-specific and must be checked at
  source selection.

## Candidate public-data roles

- **Method evidence:** supports a multi-indicator framing and explicit
  separation of meteorological, agricultural, and hydrological drought.
- **Hazard inputs to evaluate:** public precipitation products, public
  reanalysis temperature/evaporative-demand fields, public soil-moisture and
  terrestrial-water-storage products, and public discharge/low-flow products.
- **Calibration/validation:** does not provide a calibration or validation
  dataset. It supports testing indicators against independent hydrologic,
  vegetation, and impact observations appropriate to the declared drought
  type.

## Method options supported (none selected)

1. Precipitation-only standardized indicators at several accumulation windows
   for meteorological drought.
2. Water-balance/evaporative-demand indicators for a temperature-sensitive
   climate signal.
3. Soil-moisture, streamflow, groundwater, snow, or vegetation anomalies for
   agricultural and hydrological drought states.
4. A transparent multi-indicator state model that retains component indicators
   rather than collapsing them into an untraceable score.

No option is selected by this card. Any thresholds, distribution fitting,
reference climatology, accumulation windows, spatial support, and drought-event
merging rule require an accepted GUCM-H decision.

## Independent-validation implications

- Validation must be matched to the claimed hazard: precipitation indicators
  should not be declared validated solely from vegetation response, and a
  hydrological indicator needs independent flow/storage evidence.
- If a gridded product assimilates station data, those stations or products
  must not be reused as nominally independent validation without a documented
  spatial, temporal, or source-family split.
- Assess onset, duration, severity, recovery, and spatial extent separately;
  agreement on a monthly anomaly alone is insufficient for sparse event
  catalogues.

## Assumptions, limitations, and uncertainty

- Drought is a slow-onset, multi-timescale phenomenon; a single index does not
  represent all drought impacts or mechanisms.
- Results depend materially on the baseline period, distribution and fitting
  method, treatment of non-stationarity, potential-evapotranspiration method,
  data completeness, and spatial aggregation.
- Indicator uncertainty, observation/reanalysis uncertainty, and the mapping
  from an indicator to a hazard intensity must remain distinct in provenance and
  uncertainty reporting.
- This source contains no validated global stochastic-catalogue specification.

## GUCM-H decision supported

**Drought D-01 — select the drought hazard-state taxonomy and candidate
indicator families.** The owner must decide which drought states are in scope,
which public input families may support each state, and what independent
validation evidence is required before a baseline is implemented.

## Integration note for the corpus/data integrator

Add this as method-governance evidence only. Do not list it as a primary data
product in `DATA_AVAILABILITY.md`.
