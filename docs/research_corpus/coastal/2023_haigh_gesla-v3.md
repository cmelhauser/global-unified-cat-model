# GESLA version 3 higher-frequency sea-level observations

## Citation and access

Haigh, I. D., Marcos, M., Talke, S. A., et al., 2023. “GESLA Version 3: A
major update to the global higher-frequency sea-level dataset.” *Geoscience
Data Journal*, 10, 293–314. <https://doi.org/10.1002/gdj3.174>. Open author
manuscript at NOAA: <https://repository.library.noaa.gov/view/noaa/48910>.
Dataset landing pages: GESLA <https://www.gesla.org/>; British Oceanographic
Data Centre (BODC) Part 1,
<https://doi.org/10.5285/d21a496a-a48e-1f21-e053-6c86abc08512>; Part 2,
<https://doi.org/10.5285/d21a496a-a48f-1f21-e053-6c86abc08512>.

**Open-access/licence status:** the article is open access under CC BY. The
dataset must be downloaded using its current BODC/GESLA terms and cited by
dataset part/version. Product-level conditions and station-level provenance must
be retained before use.

## Scope and evidence

- **Peril/domain:** quasi-global higher-frequency observed sea level for tides,
  storm surge, extreme sea level, and related coastal water-level analysis.
- **Spatial/temporal domain:** heterogeneous tide-gauge records from multiple
  source agencies, with coverage, sampling, datum handling, completeness, and
  record length varying strongly by station.
- **Inputs:** observed station sea levels and metadata supplied by multiple
  source organisations. Data are public through the stated distribution routes,
  subject to the current dataset/station terms and provenance constraints.

## Candidate public-data roles

- **Independent validation candidate:** primary candidate for water-level
  validation after withholding all selected stations/times from calibration and
  checking overlap with any source dataset or tide/surge reanalysis.
- **Calibration candidate:** possible only under an explicit non-overlap split;
  calibration and independent-validation stations/events must be disjoint.
- **Method evidence:** supports station-based, component-aware validation and
  quantifies the practical problem of sparse/heterogeneous long records.
- **Not an inundation observation:** it measures water level at stations; it
  cannot alone validate inland flood extent or depth.

## Method options supported (none selected)

1. Station-grouped spatial holdout for independent total-water-level and
   extreme-value validation.
2. Time-block holdout with an event catalogue assigned before model fitting.
3. Source-family holdout when a candidate model/reanalysis used some agencies'
   gauges; this controls data leakage more directly than a random split.
4. Use GESLA only for evaluation and rely on separate public forcing/model
   products for hazard generation.

No station subset, datum transform, quality-control treatment, calibration
role, extreme-value estimator, or validation metric is selected by this card.

## Independent-validation implications

- Maintain a station-level provenance table containing source agency, record
  period, sampling, datum metadata, quality flags, and any known overlap with
  model calibration/assimilation.
- Pre-register station, time, and event holdouts; random individual timestamps
  are inadequate because temporal autocorrelation and storm footprints leak
  information.
- Report performance by region, tide regime, storm type, record length, and
  data completeness; unbalanced station density can otherwise dominate global
  summaries.
- Pair water-level validation with an independently sourced inundation-extent
  dataset for any proposed coastal flood mapping stage.

## Assumptions, limitations, and uncertainty

- Observational coverage is uneven and short records constrain rare-event
  estimation; missingness and quality flags must not be silently imputed.
- Local relative sea level, vertical land motion, datum conventions, harbour
  effects, and site representativeness complicate comparison with gridded or
  coastal-segment products.
- GESLA data can have shared lineage with other observation archives and model
  validation/calibration sources; provenance is therefore a hard requirement.

## GUCM-H decision supported

**Coastal C-03 — approve an independent coastal water-level validation protocol
with station/time/source-family holdouts, datum and QC rules, and performance
stratification before a coastal baseline is implemented.**

## Integration note for the corpus/data integrator

Create candidate inventory entries for the exact GESLA v3 dataset parts only
after checking current access terms. Its proposed role is validation first; do
not classify it as independent until lineage against selected inputs is mapped.
