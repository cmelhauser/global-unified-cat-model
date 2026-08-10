# ERA5 hourly data on single levels from 1940 to present

Status: research lead — GF2 governance accepted by [Decision 0008](../decisions/0008-gf2-global-source-role-governance.md); this is not the H01 monthly pressure-level product, and it is not a proposed data candidate, selected source, or retrieval authorization

## Product identity and citation

- **Product ID:** `reanalysis-era5-single-levels`.
- **Publisher:** Copernicus Climate Change Service / ECMWF.
- **Official catalogue:** https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels
- **Dataset DOI:** https://doi.org/10.24381/cds.adbb2d47.
- **Scientific citation:** Hersbach, H., Bell, B., Berrisford, P., et al.
  (2020), *The ERA5 global reanalysis*, QJRMS, 146, 1999–2049,
  https://doi.org/10.1002/qj.3803.

## Access, licence, and coverage

The current catalogue labels the dataset CC BY and provides web/API access via
the Climate Data Store. Programmatic retrieval requires a CDS account/API key
and compliance with the catalogue terms; no credentials or accepted-terms state
are stored in this repository.

The catalogue describes global, hourly single-level fields from 1940 onward.
Its regridded atmospheric/land subset is 0.25°; ocean-wave fields and ensemble
products use different resolutions. The product is updated daily; ERA5T may be
replaced by a final release roughly 2–3 months later. File format is GRIB.

## Possible roles — unassigned

- Shared physical-context feature lead for approved perils.
- ClimateState conditioning/context lead.
- Reanalysis uncertainty context through its ensemble products.

[Decision 0010](../decisions/0010-gf4dp01-h01-design-acceptance.md) accepts
the H01 research design under a hard pre-execution hold,
but H01 names the distinct `reanalysis-era5-pressure-levels-monthly-means`
collection, not this hourly single-levels collection. This record therefore
remains an unselected research lead with no H01-scoped candidate role. No
product becomes globally selected or accepted through H01.

ERA5 must not serve as independent validation for any result calibrated or
conditioned on ERA5-derived information.

## Provenance controls and known gaps

Record the catalogue ID, retrieval timestamp, request payload, selected product
type/variables/levels, dates, output format, source checksum if supplied, and
local checksum. Retain the exact dataset DOI and licence statement captured at
retrieval. A future data decision must choose final-only vs ERA5T behavior and
define replacement/reproducibility policy.

The product's scale, changing observing system, assimilation/model dependence,
and early/data-sparse-period uncertainty make it unsuitable as unqualified
local-extreme truth. It must be evaluated against a peril-specific independent
observation design.

## Linked evidence and required decision

- [Shared evidence card](../research_corpus/shared/2020_hersbach_era5_global_reanalysis.md)
- [TC evidence card](../research_corpus/tc/2020_hersbach_era5-global-reanalysis.md)

Accepted GF2 governance requires a later source-role proposal to document the
candidate collection/variable and conditioning-versus-validation boundaries
without selecting it. If a future study proposes this exact collection, it must
name variables, vertical/temporal aggregation, interpolation policy, provenance
controls, and permitted role. H01 does not provide that path: its accepted
design is execution-held and uses a different ERA5 product. Its
[execution manifest](../GF4_DP_01_EXECUTION_MANIFEST.md) cannot authorize this
record without a new explicit owner decision. No terms, credential, access,
request, checksum, retention, retrieval, analysis, or result is authorized for
this record today.
