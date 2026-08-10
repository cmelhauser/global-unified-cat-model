# Understanding Hail in the Earth System

## Bibliographic and access record

Allen, J. T., and M. J. Tippett (2020), *Understanding Hail in the Earth
System*, **Reviews of Geophysics**, 58, e2019RG000665.
[https://doi.org/10.1029/2019RG000665](https://doi.org/10.1029/2019RG000665).
The author-archived manuscript is openly available from NOAA:
[PDF](https://repository.library.noaa.gov/view/noaa/26097/noaa_26097_DS1.pdf).
This card links to the open manuscript; it does not redistribute it.

## Scope and evidence

- **Peril/domain:** hail, with global physical context and substantial
  discussion of observation and modeling limitations.
- **Data discussed:** hail reports, radar-derived hail estimates including
  MESH, in-situ observations, and environmental/reanalysis fields. These are
  not a single dataset. Each candidate dataset must have its own public-access
  and licence check before becoming a GUCM-H input.
- **Evidence status:** scientific review, useful for framing options and known
  limitations; it is not a prescribed GUCM-H algorithm or calibration set.

## Candidate roles and method options — not selected

- Use it as a method-design and limitation source when comparing an
  ingredient/environment-conditioned occurrence model, a radar-observation
  calibrated statistical model where coverage permits, and a physical
  hail-growth diagnostic driven by atmospheric profiles.
- It supports treating reported size, radar-estimated size, and modeled
  hail-size diagnostics as distinct quantities rather than interchangeable
  truth. Any historical event representation should retain the observation
  product, threshold, temporal aggregation, and uncertainty metadata.
- It does **not** support selecting a global data product, hail threshold,
  grid, climatological period, or stochastic frequency/intensity model.

## Validation implications

- Split calibration and evaluation by time and geography, and report results
  separately for observing-system regimes; report-density changes can otherwise
  masquerade as skill.
- Compare against observational products that are independent of the fitted
  source where feasible. Radar-derived estimates and surface reports can be
  complementary but are not automatically independent.
- Evaluate at explicit hail-size thresholds and event/object as well as
  grid/time aggregations; the appropriate score depends on the declared hazard
  quantity.

## Assumptions, uncertainty, and limitations

- Hail is subgrid relative to global reanalysis and its observation record is
  heterogeneous. Sparse reporting, radar coverage, storm structure, and
  observational changes create spatial and temporal non-stationarity.
- Radar size proxies and report sizes have distinct biases. Treat observation
  choice, threshold mapping, and representativeness as uncertainty dimensions,
  not as fixed facts.
- This source is a review; it cannot establish data-access rights or prove
  performance for a future GUCM-H implementation.

## GUCM-H decision supported

Supports a future **hail hazard-definition, observation-role, and independent
validation decision**. Required owner choices: target quantity (occurrence,
maximum diameter, or threshold exceedance), eligible observational products by
region, and the calibration/validation separation. No method is adopted by this
card.
