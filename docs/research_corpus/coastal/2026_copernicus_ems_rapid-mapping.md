# Copernicus EMS Rapid Mapping for event-specific inundation validation

## Citation and access

European Commission, Copernicus Emergency Management Service, 2026.
*On-Demand Mapping / Rapid Mapping*. Service portal:
<https://mapping.emergency.copernicus.eu/>; public data access information:
<https://emergency.copernicus.eu/data/>; Rapid Mapping API documentation:
<https://mapping.emergency.copernicus.eu/about/how-to-harvest-cems-mapping-data/emergency-response-data/>.

The service describes worldwide mapping derived from satellite imagery and
other geospatial data and makes activation products available for download.
**Open-access/licence status:** Copernicus service information is described as
free/full/open in its published service terms, but each activation product must
be checked for its product metadata, source imagery constraints, map type,
licence/attribution, and revision state before use.

## Scope and evidence

- **Peril/domain:** event-specific emergency maps, including some coastal and
  storm-related inundation events; global activation coverage, not a complete or
  randomly sampled global coastal-flood archive.
- **Inputs:** satellite imagery and other geospatial data; product type and
  acquisition conditions vary by activation.
- **Outputs:** delineation and grading products can provide observed or
  interpreted affected/flooded-area evidence for selected events. They are not
  a homogeneous, globally complete water-level time series.

## Candidate public-data roles

- **Independent inundation-validation candidate:** event-specific flood extent
  where the selected activation is demonstrably coastal, has appropriate map
  semantics and timing, and does not share source data or analyst-derived
  calibration targets with GUCM-H.
- **Method evidence:** supports a two-level validation design: water level at
  gauges separately from inundation footprint against event maps.
- **Not a primary forcing:** this service should not be used to drive, tune, or
  train a hazard event that is then declared independently validated on the
  same activation.

## Method options supported (none selected)

1. Curate a fixed, provenance-rich set of coastal-inundation activations for
   final holdout validation.
2. Use activations as a qualitative case-study check only where map timing,
   cloud/vegetation/urban detection limits, and flood-source attribution make
   quantitative scoring unsuitable.
3. Reserve all Rapid Mapping products for post-development evaluation while
   using other data sources for calibration.
4. Exclude an activation that cannot distinguish coastal inundation from
   fluvial/pluvial flooding or whose observation window is incompatible with the
   simulated event.

No activation, flood extent threshold, rasterisation rule, metric, or
calibration/validation allocation is selected by this card.

## Independent-validation implications

- Define event eligibility before model tuning: coastal driver evidence,
  acquisition timing relative to peak/recession, spatial coverage, map product
  class, minimum metadata, and source-lineage checks.
- Ensure event-level separation: no event, imagery-derived label, or manual
  interpretation used for calibration may appear in the independent test set.
- Score extent with metrics robust to class imbalance and report positional,
  timing, tide/surge, and observation-detection uncertainty separately.
- Pair mapping products with water-level observations; an extent map alone does
  not determine the modelled water-level component error.

## Assumptions, limitations, and uncertainty

- Activations are demand-driven, not a complete representative sample; case
  selection bias precludes unqualified global skill claims.
- Satellite-derived map quality can be affected by cloud, vegetation, built
  surfaces, acquisition latency, sensor/method choice, and the distinction
  between observed water and mapped affected area.
- Flood source can be compound or ambiguous. Do not label a product coastal
  without event attribution evidence, and keep fluvial/pluvial/compound cases
  explicit.
- Products describe physical hazard evidence only; no exposure, damage, or loss
  attributes may enter GUCM-H.

## GUCM-H decision supported

**Coastal C-04 — approve a public, event-specific coastal-inundation validation
set and its eligibility, lineage, map-semantics, independence, and metric
rules; otherwise limit the first coastal slice to water-level validation.**

## Integration note for the corpus/data integrator

Inventory each chosen activation as a distinct validation artifact, including
event attribution, map type, acquisition times, source imagery, terms, and
whether it is held out. Do not add the service as a generic primary hazard
input.
