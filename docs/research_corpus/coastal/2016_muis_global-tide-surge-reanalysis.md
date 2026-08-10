# GTSR global tide and storm-surge reanalysis

## Citation and access

Muis, S., Verlaan, M., Winsemius, H. C., Aerts, J. C. J. H., and Ward, P. J.,
2016. “A global reanalysis of storm surges and extreme sea levels.” *Nature
Communications*, 7, 11969. <https://doi.org/10.1038/ncomms11969>. Open article:
<https://www.nature.com/articles/ncomms11969>.

The article identifies an archived 1-in-100-year extreme-sea-level product at
<https://doi.org/10.4121/uuid:aa4a6ad5-e92c-468e-841b-de07f7133786> and notes
that other return periods had a separate request process. **Public-data status:
not yet accepted.** The paper is open access, but the exact selected GTSR
artifact, terms, format, and availability must be verified before it can be a
GUCM-H primary input.

## Scope and evidence

- **Peril/domain:** global near-coast historical tide, surge, and extreme sea
  level; published reanalysis period 1979–2014.
- **Method evidence:** global hydrodynamic surge model forced by ERA-Interim
  wind and pressure, with a separately modelled tide component. The paper
  reports output at coastal locations rather than a dense global inundation
  cube.
- **Validation evidence:** modelled water levels were compared with hourly
  observations at hundreds of tide-gauge stations. The article reports that
  extremes can be underestimated, especially tropical-cyclone-related
  extremes, given meteorological-forcing resolution.
- **Inputs:** ERA-Interim forcing, tidal-model output, bathymetry, and
  tide-gauge observations for validation. The public availability and licence
  of each must be reviewed independently for a reproduction or successor
  dataset.

## Candidate public-data roles

- **Method/benchmark evidence:** candidate physics-based reference for a
  coastal extreme-water-level baseline and for a sparse coastal-location rather
  than dense-ocean representation.
- **Hazard-input candidate:** only after artifact-level public-access and
  reproducibility checks; it may be a benchmark rather than an operational
  forcing source.
- **Calibration/validation:** tide gauges used by the source are not independent
  of the source's published validation. GUCM-H needs a fresh, documented
  station/time/event split for any calibration or external validation.

## Method options supported (none selected)

1. Evaluate a publicly accessible global tide/surge reanalysis as a historical
   water-level baseline or benchmark.
2. Reproduce an approved transparent tide-plus-surge baseline from separately
   accessible public forcing and model products, subject to a feasibility
   decision.
3. Use reanalysis water levels only to screen/condition a later sparse coastal
   event catalogue; derive inundation in a separately validated stage.
4. Reject GTSR as a primary source if its product availability or reproducible
   access cannot meet the project rule.

No option, distribution fit, return period, coastal discretisation, forcing
dataset, or inundation transform is selected here.

## Independent-validation implications

- Hold out tide-gauge stations, periods, and tropical-cyclone events from any
  calibration; do not reuse the paper's validation set as proof of independent
  GUCM-H validation.
- Score total water level, tide, surge residual, annual/block maxima, and
  event timing separately; validate extremes across coast types and cyclone
  regimes.
- Validate inundation extent/depth independently from water-level skill when
  an inundation method is proposed.

## Assumptions, limitations, and uncertainty

- The cited configuration has limited meteorological forcing resolution and
  documented underestimation of some extremes, especially tropical cyclones.
- It does not settle the treatment of waves/runup, local river–coast coupling,
  defences, vertical land motion, or fine-scale bathymetry/topography.
- Planar inundation approximations and coarse elevation aggregation can bias
  extent. Flood protection/impacts must remain outside this hazard-only model.
- GTSR's period ends in 2014; it cannot silently represent later observations
  or future scenario conditions.

## GUCM-H decision supported

**Coastal C-02 — decide whether an openly accessible global tide/surge
reanalysis is suitable as a benchmark or primary historical water-level input,
and require an explicit public-access check, successor/version policy,
independent station split, and tropical-cyclone bias treatment.**

## Integration note for the corpus/data integrator

Do not enter “GTSR” as approved. Record the paper separately from each
retrievable artifact and flag access/reproducibility and tropical-cyclone
underestimation as decision blockers.
