# NOAA MRMS Maximum Estimated Size of Hail (MESH)

## Bibliographic and access record

NOAA/National Weather Service Warning Decision Training Division (accessed
2026-08-09), *Maximum Estimated Size of Hail (MESH)*, MRMS Version 10 product
page. [https://vlab.noaa.gov/web/wdtd/-/maximum-estimated-size-of-hail-mes-2](https://vlab.noaa.gov/web/wdtd/-/maximum-estimated-size-of-hail-mes-2).
The page cites Witt et al. (1998), “An enhanced hail detection algorithm for the
WSR-88D,” *Weather and Forecasting*, 13, 286–303.

The documentation is publicly viewable. A future data-inventory owner must
record the exact MRMS archive endpoint, applicable terms, version, and retention
rules before accepting files as a primary GUCM-H input; public documentation is
not itself a licence audit.

## Scope and evidence

- **Peril/domain:** severe convection/hail; operational multi-radar U.S.
  coverage, not a global observation system.
- **Product:** MESH is an estimate of maximum expected hail size calculated
  from the Severe Hail Index and mesoscale temperature information. The product
  page states a 0.01-degree spatial and two-minute temporal resolution.
- **Public-data role:** candidate regional calibration or evaluation product
  after its archive/access review. It cannot by itself serve as the global
  occurrence record.

## Candidate roles and method options — not selected

- Compare a reanalysis-environment baseline with regional radar-derived
  threshold exceedance fields over the MRMS domain.
- Construct sparse observed event swaths from documented aggregations of MESH,
  while preserving source version, interval, threshold, and aggregation rule in
  provenance.
- Use only as a diagnostic benchmark for a global model, rather than forcing a
  U.S.-radar-specific algorithm globally.

## Validation implications

- Hold out whole seasons and geographically separated storm regimes; do not
  randomly split adjacent two-minute fields from the same storm.
- Compare both spatial footprint and threshold exceedance. Report performance
  by radar coverage/beam geometry and by storm regime.
- If MESH is used for calibration, do not label MESH-based scores as independent
  validation. A distinct observational source, withheld domain, or predeclared
  non-overlapping period is required.

## Assumptions, uncertainty, and limitations

- NOAA documents underestimation risks for strongly tilted storms, left-moving
  supercells, large bounded weak-echo regions, and low-density/dry hailstones;
  it also notes dependence on the mesoscale temperature analysis and residual
  bright-band contamination.
- Radar coverage and algorithm behavior are regional. A MESH value is an
  estimator, not a ground-truth stone measurement.
- Product-version, archive availability, and data-access terms remain
  operational risks to record in the controlled data inventory.

## GUCM-H decision supported

Supports a future **U.S. hail calibration/benchmark eligibility decision** and
the rule that a regional radar proxy cannot silently define global truth. It
does not select MESH, an event threshold, or a grid.
