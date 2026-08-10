# NOAA Blended Sea Winds v2 for tropical-cyclone wind validation

**Record type:** source and method evidence; not a data-role adoption
**Peril:** tropical cyclone
**GUCM-H decision supported:** `TC-01` candidate retrospective open-ocean
wind-footprint validation route, support contract, and lineage audit.

## Citation and access

The official NOAA NCEI product record identifies **NOAA/NCEI Blended Global Sea
Surface Winds, Version 2 (NBS v2.0)**, DOI
[10.25921/mxt4-b075](https://doi.org/10.25921/mxt4-b075), with the
[NCEI product page](https://www.ncei.noaa.gov/products/blended-sea-winds).
The provider lists direct download and THREDDS subsetting. Its method paper is
Saha, K., and H.-M. Zhang (2022), *Hurricane and Typhoon Storm Wind Resolving
NOAA NCEI Blended Sea Surface Wind (NBS) Product*, **Frontiers in Marine
Science**, 9, 935549, doi:[10.3389/fmars.2022.935549](https://doi.org/10.3389/fmars.2022.935549),
published open access under CC BY.

NCEI presents the product as a peer-reviewed research product. The reviewed
product page does not establish a complete product-specific licence,
redistribution rule, frozen historical-file policy, or a GUCM-H retention rule.
Those must be confirmed from the official live record before any promotion,
download, or derivative use.

## Data role and method relevance

NBS v2.0 is a global, 0.25-degree, six-hourly **10-m neutral** sea-surface
wind product. It blends multiple satellite observations (the provider lists up
to seven satellites since June 2002); the method paper says the long record
begins in 1987 and that storm-wind capability changes with the availability of
high-wind satellite inputs. It is a gridded analysis, not a direct full-field
observation or a land-wind product.

For the D1 TC pilot it is a **proposed conditional external validation lead**
for an open-ocean, support-aligned event footprint. A modelled field must be
aggregated to the product's 0.25-degree/six-hourly support before any score.
NBS cannot establish gust, land/open-terrain, continuous-time peak,
high-resolution inner-core, or all-surface wind skill.

## Lineage, validation, and uncertainty

- Independence is unresolved, not presumed. NBS v2.0 blends satellite inputs
  and the provider metadata documents a GFS-derived direction input. Before it
  can validate an IBTrACS-driven parametric baseline, inspect its exact source
  list, algorithm/code revision, and any use of IBTrACS, best-track values,
  parametric winds, or calibration sources shared with GUCM-H.
- Because NBS includes satellite families such as ASCAT, an ASCAT comparison is
  not automatically an independent second validation source; it is diagnostic
  unless the selected NBS subset/algorithm proves non-overlap.
- Keep final events wholly out of any profile/radius fitting and model
  selection. Compare complete-storm event maxima with event-equal and
  area-aware weights; report basin, era, intensity, radius completeness,
  collocation/coverage, and high-wind strata.
- Record product version, release/source-code revision, input-family status,
  final/NRT state, terms/attribution, source subset, time/space query,
  granules or immutable asset IDs, checksum, and retrieval UTC. Treat changing
  satellite constellation and high-wind capability as named structural/product
  uncertainty.

## Non-adoption gate

`TC-01` must approve an open-ocean endpoint compatible with a 10-m-neutral,
0.25-degree/six-hourly comparison; exact product/algorithm state; public-use
terms; an IBTrACS/non-overlap lineage verdict; final split; support-aligned
metrics/tolerance; UQ; and no-release behavior. NBS remains an **audited lead
/ terms pending**, not an accepted source or independent-validation claim.
