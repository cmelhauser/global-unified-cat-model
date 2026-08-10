# Global regional-frequency analysis for extreme sea levels

**Record type:** statistical-method and validation evidence; not a method
adoption
**Peril:** coastal extreme water level (tide, surge, and wave-setup boundary
condition; not inland inundation directly)
**GUCM-H decision supported:** Coastal C-01/C-03 candidate extreme-value
baseline, component boundary, and validation design.

## Citation and access

Collings, T. P., Quinn, N. D., Haigh, I. D., Green, J., Probyn, I., Wilkinson,
H., Muis, S., Sweet, W. V., and Bates, P. D. (2024), “Global application of a
regional frequency analysis to extreme sea levels,” *Natural Hazards and Earth
System Sciences*, 24, 2403–2423,
[https://doi.org/10.5194/nhess-24-2403-2024](https://doi.org/10.5194/nhess-24-2403-2024).
The peer-reviewed paper is CC BY 4.0. That covers the article, not necessarily
the constituent GESLA, GTSM, FES, ERA5-wave, MDT, DEM, COAST-RP, or resulting
data products; each must receive its own current terms/provenance review.

## What is new versus existing coastal evidence

The existing coastal cards establish component-aware scope, GESLA station
validation, historical GTSR, and event-map validation. This card adds a recent
global statistical baseline that pools physically homogeneous regional records,
combines tide/surge with wave setup, and reports a gauge comparison. It makes
the choice between single-site and regional extreme-value estimation explicit,
but it does not settle the component set, return-period estimator, coastline
sampling, or any inundation transform for GUCM-H.

## Method evidence and candidate role

The study regionalises observed and hindcast water-level records, normalises
and aggregates them, fits regional peaks-over-threshold/generalised-Pareto
models, and downscales regional exceedance levels using local tidal range. It
also uses a fallback individual hindcast analysis for regions unsuitable for
regional pooling. The published global result covers approximately 1 km-spaced
coastline points (excluding Antarctica) and includes wave setup.

Candidate **UNSELECTED** baseline families are:

1. A component-resolved regional-frequency extreme-water-level benchmark, with
   a predeclared homogeneity test and a documented single-site fallback.
2. A still-water-level-only baseline, with waves/runup deferred and separately
   labelled, if consistent wave data and validation are unavailable.
3. A comparison experiment between regional pooling and local
peaks-over-threshold analysis, not an automatic global selection.

The paper reports an approximately 8 cm positive bias at its 1-in-10-year
return level against individual tide gauges. That is evidence for a specific
published configuration, not a performance guarantee or a tolerance for
GUCM-H.

## Validation, leakage, and uncertainty implications

- The paper mixes modelled and observed records to address sparse gauges;
  GUCM-H must map data lineage before calling any GESLA station/event
  independent. A source used to construct regional parameters cannot also be
  the sole independent test evidence.
- Hold out complete stations, time blocks, storms, and regions. Evaluate
  regional homogeneity failures explicitly, including areas pushed to the
  single-site fallback.
- Score component and total extreme water level separately; stratify by tide
  regime, coast type, record length/QC, tropical-cyclone exposure, and wave
  climate. Do not transfer water-level skill into a claim of inundation extent
  or depth skill.
- Represent structural uncertainty from regional boundaries, pooling,
  threshold/declustering/fitting choices, tide and wave models, reanalysis
  forcing, vertical datum conversion, missing extreme TCs, and the local
  downscaling relation.

## Limitations and decision gate

Reanalysis forcing can underestimate intense tropical-cyclone extremes; gauges
are sparse and heterogeneous; and wave setup is not wave runup. The method
requires multiple input products whose data-assimilation/calibration lineage
can overlap with the proposed validation set. It remains an extreme-water-level
method, not a hydraulic inundation model or a loss model.

Coastal C-01/C-03 must decide the component target, source terms, vertical
datum, regionalisation and fallback criteria, temporal/station/event splits,
and acceptance tolerances. Until then, every method described here is
**UNSELECTED**.
