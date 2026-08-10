# CHIRPS precipitation for drought monitoring

## Citation and access

Funk, C., Peterson, P., Landsfeld, M., et al., 2015. “The climate hazards
infrared precipitation with stations—a new environmental record for monitoring
extremes.” *Scientific Data*, 2, 150066.
<https://doi.org/10.1038/sdata.2015.66>.

Product owner and access: Climate Hazards Center, University of California,
Santa Barbara, *CHIRPS v3*,
<https://www.chc.ucsb.edu/data/chirps3>; public product repository,
<https://data.chc.ucsb.edu/products/CHIRPS/v3.0/>.

**Open-access/licence status:** the current CHIRPS v3 page describes the
product as public-domain-to-the-extent-possible and CC BY 4.0, and identifies
the CHIRPS3 repository DOI [10.15780/G2JQ0P](https://doi.org/10.15780/G2JQ0P).
A production decision must still snapshot the exact v3 path's licence/README,
fulfil attribution and change-notice obligations, and retain the selected
artifact checksum.

## Scope and evidence

- **Peril/domain:** precipitation deficit and standardized precipitation
  indicators for drought; land only.
- **Coverage:** CHIRPS v3 is described by the producer as 60°N–60°S, all
  longitudes, from 1981 to near-present at 0.05°; it combines satellite thermal
  infrared estimates and in-situ stations. It is therefore not full global
  land coverage, including high-latitude regions outside that band.
- **Temporal form:** the producer describes pentad/monthly as fundamental,
  with other supplied timesteps derived from those; preliminary and final
  products have different latency and station inputs. The current v3 product
  documentation separately identifies daily-rnl as ERA5-partitioned and
  daily-sat as IMERG Late V07-partitioned. These are different parent-lineage
  paths and must not be silently mixed or treated as independent of their
  parents.
- **Public inputs:** the CHIRPS files are public candidates; underlying station
  data provenance and release mix vary by place/time and must be treated as
  part of the product's observation-dependence metadata.

## Candidate public-data roles

- **Hazard input:** candidate precipitation field for precipitation-deficit or
  standardized-precipitation features in the supported domain.
- **Calibration:** candidate reference series only after declaring product
  version, preliminary/final state, climatology, period, missing-value policy,
  and revisions.
- **Independent validation:** not independent of station observations
  assimilated into CHIRPS, ERA5 when the selected path is daily-rnl, or IMERG
  Late V07 when the selected path is daily-sat. Use withheld gauge
  networks/periods where legally and practically available, or a different
  observation family/product with documented dependence limits.

## Method options supported (none selected)

1. Derive precipitation anomaly and standardized precipitation features at
   multiple accumulation windows.
2. Use CHIRPS as one member of a documented precipitation sensitivity ensemble
   against an independent public product/reanalysis.
3. Use CHIRPS only for validation or regional benchmarking where its station
   dependence precludes an independent primary-input role.
4. Exclude areas/times outside product coverage or with unacceptable metadata
   completeness rather than extrapolating them.

No role, product release, blending policy, spatial resampling, or drought
threshold is selected here.

## Independent-validation implications

- Separate preliminary from final data in both training/calibration and
  validation; they have different latency and station availability. Also
  separate daily-rnl from daily-sat and preserve their different ERA5 versus
  IMERG Late V07 lineage.
- Do not score CHIRPS-derived drought indicators against gauges already
  ingested by CHIRPS without an explicit withheld station/time design.
- Validation needs geographic stratification for sparse-station regions,
  complex terrain, convective climates, and the 50–60° latitude extension.
- Evaluate precipitation agreement separately from drought-event onset,
  duration, severity, and spatial footprint.

## Assumptions, limitations, and uncertainty

- Satellite–station blending and changes in station availability can introduce
  spatially and temporally varying error; ERA5/IMERG parent dependence adds a
  separate source-lineage limitation. The nominal 0.05° grid must not be
  mistaken for observation resolution or accuracy.
- The v3 product transition and revision behavior make product version and
  retrieval date mandatory provenance fields.
- CHIRPS is land-only and omits areas beyond its stated latitude range; it
  cannot alone provide a global drought input.
- Rainfall is one drought driver, not a complete drought-hazard state.

## GUCM-H decision supported

**Drought D-03 — determine whether CHIRPS v3 is an admissible precipitation
candidate for a defined drought baseline, including its coverage fallback,
version policy, public-terms verification, and independent-validation split.**

## Integration note for the corpus/data integrator

This is a candidate primary-input row for the data inventory, not an approved
input. Preserve the release, product state (preliminary/final), access URL,
terms verification date, coverage, and station-dependence caveat.
