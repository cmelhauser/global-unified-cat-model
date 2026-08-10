# ERA5-Drought ensemble SPI/SPEI product

## Bibliographic and access record

European Centre for Medium-Range Weather Forecasts (ECMWF), *Monthly drought
indices from 1940 to present derived from ERA5 reanalysis* (accessed
2026-08-09), DOI [10.24381/9bea5e16](https://doi.org/10.24381/9bea5e16).
Official [dataset page](https://www.ecmwf.int/en/forecasts/datasets/monthly-drought-indices-1940-present-derived-era5-reanalysis)
and Climate Data Store portal are the authoritative product documentation.

The product is distributed through the Copernicus/ECMWF data ecosystem. Its
current public terms, attribution, registration/API conditions, dataset version,
retrieval state (consolidated versus intermediate), and the applicable Known
Issues record must be captured before any candidate use. This card does not
accept the product as a GUCM-H primary input.

## Scope and evidence

- **Peril/domain:** global monthly meteorological drought indices: ERA5-based
  SPI and SPEI at 1, 3, 6, 12, 24, 36, and 48-month accumulations on a 0.25°
  regular grid, using the product's stated 1991–2020 reference period.
- **Inputs/public status:** indices are derived from ERA5 precipitation and
  potential evapotranspiration. ECMWF publishes a single reanalysis result plus
  ten ensemble-reanalysis realizations, enabling product-level uncertainty
  analysis; it does not turn those fields into independent observations.
- **Revision/update behavior:** the official page says coverage is 1940 to
  near-real time, updates are monthly, consolidated output trails by 2–3
  months, intermediate output by roughly one month, and minor/major versions
  denote bug fixes/reference-period changes respectively.
- **Candidate role:** a versioned external benchmark and a testbed for
  uncertainty-aware standardization choices, or a derived-input candidate only
  after an independence and data-governance decision.

## What this adds beyond existing drought evidence

The existing SPEI card establishes the method but leaves its reference period,
accumulation windows, and uncertainty treatment open. This current official
product supplies one reproducible package of those choices and, importantly,
ten ensemble realizations plus an explicit version policy. It does **not**
validate those choices universally or displace alternative data/product
sensitivity tests.

## Candidate method options — all unselected

1. Use the product only as an external, versioned benchmark for a separately
   calculated transparent SPI/SPEI baseline.
2. Compare uncertainty-aware event classifications from its ensemble members
   with a single-realisation baseline, reporting disagreement rather than
   forcing a deterministic label.
3. Evaluate multiple accumulation windows as separate candidate states before
   selecting an event definition; do not combine windows by an unvalidated
   fixed rule.

No index, reference period, accumulation window, distribution fitting,
threshold, ensemble summary, product role, grid, or drought-event definition is
selected.

## Validation implications

- The product shares ERA5 inputs with ERA5/ERA5-Land candidates and GDO layers
  based on them. It is not independent validation for those models; create a
  source-dependence map before assigning any calibration/validation role.
- Use a frozen minor/major version and as-of date. Retrospective evaluation
  must use consolidated values, while an eventual latency test must use the
  intermediate values actually available at that date.
- Evaluate probabilistic drought occurrence/intensity with ensemble-aware
  calibration and proper scores, alongside onset, duration, severity, recovery,
  and spatial-footprint measures. Block by time/event and hydroclimatic region.
- Check that an apparent model improvement survives comparison against distinct
  public observation families (for example, quality-controlled soil-water,
  storage, or discharge evidence) rather than only matching another ERA5
  derivative.

## Assumptions, uncertainty, and limitations

- SPI/SPEI represent standardized meteorological water-balance anomalies; they
  are not direct soil moisture, streamflow, groundwater, crop stress, exposure,
  vulnerability, impact, or loss measurements.
- The reference period and reanalysis/PET construction impose structural
  assumptions, and a 0.25° reporting grid is neither an observation-resolution
  claim nor a selected GUCM-H grid.
- Ensemble spread measures one component of reanalysis uncertainty; it does
  not capture all PET, model, standardization, observation, or nonstationarity
  uncertainty. Product revisions and intermediate-to-consolidated replacement
  add operational uncertainty.

## GUCM-H decision supported

Supports a future **drought standardized-index benchmark, ensemble-UQ, and
revision-policy decision**. The owner must decide the role relative to direct
inputs, the version/as-of policy, the dependence map, uncertainty summary,
external validation design, tolerance, and fallback. No method or product is
adopted.
