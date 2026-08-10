# Global parametric tropical-cyclone wind-hazard reconstruction

**Record type:** method evidence; not a method adoption
**Peril:** tropical cyclone
**GUCM-H decision supported:** `TC-01` candidate historical wind-footprint
baseline, scope limits, and uncertainty requirements.

## Citation and access

Tan, C., and W. Fang (2018), *Mapping the Wind Hazard of Global Tropical
Cyclones with Parametric Wind Field Models by Considering the Effects of Local
Factors*, **International Journal of Disaster Risk Science**, 9, 86--99,
doi:[10.1007/s13753-018-0161-1](https://doi.org/10.1007/s13753-018-0161-1).
The publisher labels the article open access at its
[stable article page](https://link.springer.com/article/10.1007/s13753-018-0161-1).
This card supplies method evidence only; it does not clear any data product,
software, land-cover input, or derivative wind map for GUCM-H use.

## Scope and method relevance

The study demonstrates a global historical reconstruction pathway: best-track
positions and storm parameters feed a parametric gradient-wind model, then a
boundary-layer treatment produces 10-m surface winds. It explicitly notes that
input quality, missing storm parameters, basin differences, terrain, and
surface roughness matter. Its global result is therefore evidence that a
parametric historical footprint is a reasonable *baseline family*, not evidence
that one universal formula, a 1-km grid, land treatment, or return-period map
is valid for GUCM-H.

For the selected D1 intent, the narrowly proposed comparison is a
historical-event parametric-vortex replay driven by a declared best-track
subset. It must be evaluated as an event-footprint reconstruction before any
stochastic catalogue, return-period, terrain correction, climate conditioning,
or ML extension is considered.

## What this adds to the TC corpus

The existing TC cards establish historical statistical, physics-based
downscaling, and ML options, but leave the track-to-local-wind conversion as a
gate. This paper supplies a peer-reviewed, global-scale example of the missing
parametric-footprint family. It also strengthens three restrictions:

1. local surface effects and basin-specific parameter assumptions cannot be
   silently imported from another model;
2. missing central pressure, maximum-wind, or radius information needs an
   explicit, holdout-safe estimation rule and uncertainty treatment; and
3. a historical footprint product is not automatically a probabilistic
   return-period hazard product.

## Validation, uncertainty, and limits

- A GUCM-H replay must keep complete storms and time/basin blocks isolated when
  fitting any size, pressure--wind, or missing-parameter relationship. The
  track/intensity inputs for a held-out event may generate that event's replay,
  but they do not independently validate its spatial wind field.
- Score the output only after aggregating it to the native support of an
  independent wind observation. A global grid claim cannot be inferred from
  point-like, regional, or coarser observation comparisons.
- Report error by basin, observing era, intensity/radius completeness, storm
  translation speed, land/ocean state, and wind-speed tail. Quantify structural
  alternatives for radial profile, asymmetry, radius estimation, averaging
  period, and land/roughness treatment.
- The paper's land/topography treatment is not portable without separately
  accepted global terrain, roughness, and land-wind validation evidence. The
  first pilot must either restrict its validated claim to open ocean or add a
  distinct, eligible land-wind validation route.

## Non-adoption gate

`TC-01` must still choose the 10-m wind convention, event/support rule,
best-track subset and terms, radial/size formulation, calibration and final
holdout partitions, independent wind-validation source, tolerances, uncertainty
reporting, and fallback. This parametric family remains **UNSELECTED**.
