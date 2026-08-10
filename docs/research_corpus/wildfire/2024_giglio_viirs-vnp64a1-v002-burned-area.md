# VIIRS VNP64A1 Version 2 global burned area

## Bibliographic and access record

Giglio, L. (2024), *VIIRS/NPP Burned Area Monthly L4 Global 500 m SIN Grid
V002 (VNP64A1.002)*, NASA EOSDIS Land Processes Distributed Active Archive
Center, [https://doi.org/10.5067/VIIRS/VNP64A1.002](https://doi.org/10.5067/VIIRS/VNP64A1.002).
NASA LP DAAC's [2024 release notice](https://forum.earthdata.nasa.gov/viewtopic.php?t=6121)
states that Version 2 covers March 2012 to the leading edge and is downloaded
through Earthdata Search. NASA FIRMS' later
[product announcement](https://wiki.earthdata.nasa.gov/spaces/FIRMS/blog/2025/09/08/461800781/New%2BVIIRS%2BGlobal%2BBurned%2BArea%2BProduct%2BAdded%2Bto%2BFIRMS)
describes its 500 m monthly form and its relation to MCD64A1.

The product is publicly distributed by NASA, but an Earthdata account may be
required for programmatic access. Before any acceptance, the inventory must
record the exact collection DOI, licence/terms and attribution at retrieval,
access workflow, granule checksum, quality-layer policy, temporal lag, and
replacement/reprocessing policy. Do not infer redistribution rights merely
from public download access.

## Scope and evidence

- **Peril/domain:** global satellite-observed burned area, monthly at 500 m on
  the sinusoidal grid, from Suomi NPP VIIRS from March 2012 onward. It is not a
  fire perimeter, ignition, active-fire, intensity, emissions, exposure, or
  loss product.
- **Inputs/public status:** NASA describes VNP64A1 as an adaptation of the
  MCD64A1 algorithm using daily surface-reflectance imagery and active-fire
  detections. It needs a calendar month plus active-fire information before and
  after that month; the FIRMS documentation reports an approximately five-month
  availability lag.
- **Candidate role:** a modern-sensor burned-area target or an alternate
  benchmark in a cross-product sensitivity design. It remains a candidate,
  subject to collection- and granule-level access review.

## What this adds beyond existing wildfire evidence

Existing cards cover MODIS MCD64A1, FireCCI, and VIIRS *active-fire*
detections. This record is distinct: it is a VIIRS **burned-area** collection,
which creates a potential post-2012 cross-sensor continuity/sensitivity test.
However, its algorithmic lineage with MCD64A1 means that agreement between
them must not be presented as fully independent validation.

## Candidate method options — all unselected

1. Use VNP64A1 only as a post-2012 alternate burned-area target in a declared
   product-sensitivity analysis alongside MCD64A1 and/or FireCCI.
2. Use VNP64A1 for a temporally held-out benchmark while fitting to a different
   product, after checking shared algorithm, active-fire, and reference-data
   dependencies.
3. Treat it as a continuity diagnostic at a declared aggregation support,
   rather than assuming the 500 m observation grid defines a GUCM-H grid.

No canonical burned-area product, event-segmentation rule, resampling rule,
sensor merge, target role, or wildfire method is selected.

## Validation implications

- Retain only a frozen collection/granule set and quality flags. Score temporal
  onset, total/relative burned area, spatial overlap, omission/commission, and
  event fragmentation, not pixel agreement alone.
- Separate same-algorithm product comparison from independent evaluation.
  An independent test needs verified non-overlap in source observations,
  reference perimeters, and model fitting/tuning, with event-level spatial and
  temporal blocking.
- Report sensitivity by biome, fire size, cloud/smoke/observation conditions,
  season, latitude, and the monthly aggregation/lag rule. Historical event
  attribution cannot use final burned-area dates as if they were real-time.

## Assumptions, uncertainty, and limitations

- Monthly compositing and the stated lag preclude using this collection as a
  same-day operational target. Satellite sampling, clouds/smoke, small burns,
  land cover, and algorithm transitions remain sources of structured error.
- Product continuity is not observation independence: VNP64A1 is documented
  as an adaptation of MCD64A1, and both use active-fire information.
- The available record begins in 2012, so a multi-decadal calibration or trend
  analysis needs a declared overlap/transition policy instead of silent
  back-extension.

## GUCM-H decision supported

Supports a future **burned-area target, cross-sensor continuity, and
independent-validation decision**. It must declare product roles, quality and
lag policy, an independence map, cross-sensor transition handling, event
aggregation, and public-access provenance. Nothing is adopted in this card.
