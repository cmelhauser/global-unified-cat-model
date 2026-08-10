# Muñoz-Sabater et al. (2021) — ERA5-Land global land-surface reanalysis

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve ERA5-Land, a feature cache, a grid, a variable list, or a retrieval.

## Citation and stable access

Muñoz-Sabater, J., Dutra, E., Agustí-Panareda, A., et al. (2021).
*ERA5-Land: a state-of-the-art global reanalysis dataset for land
applications*. Earth System Science Data, 13, 4349–4383.
https://doi.org/10.5194/essd-13-4349-2021. The authoritative product entry is
the Copernicus Climate Data Store (CDS)
[`reanalysis-era5-land`](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land?tab=overview),
with current product-use details in the [ECMWF ERA5-Land
documentation](https://confluence.ecmwf.int/pages/viewpage.action?pageId=505384848).

**Access/reuse status (checked 2026-08-10):** the CDS entry identifies a
CC-BY licence, but downloading requires a registered CDS user to accept the
applicable terms. Record the exact collection DOI, accepted terms, request,
and retrieval vintage before any later use. Public discovery and CC-BY status
do not themselves authorize GUCM-H implementation.

## Peril and domain scope

ERA5-Land is a global, land-only land-surface simulation from January 1950 to
present, with hourly outputs at about 9 km native resolution (0.1° in the CDS).
It covers land-state variables such as soil temperature/moisture, snow, runoff,
and surface fluxes. It is potentially relevant as physical context for drought,
wildfire, flood, severe-convection/hail preconditioning, and landfall stages of
tropical cyclone or coastal research; it is not a direct hazard observation or
an event-footprint reference.

## Proposed role and unselected options

The only role supported here is **a candidate land-surface refinement or
diagnostic layer** within a future layered global substrate. It must remain
separate from an atmospheric reanalysis role and from independent validation.

Unselected options include using ERA5-Land as the shared global backbone,
using it as a replacement for region-specific observations, treating its finer
grid as a selected GUCM-H grid, or treating its fields as hazard truth. None is
selected by this card.

## Lineage, method, and validation implications

ERA5-Land replays the land component of ERA5 using ERA5 atmospheric forcing and
lapse-rate corrections. It does not directly assimilate observations, but
observations influence it indirectly through ERA5 forcing. It is therefore not
independent from ERA5, including when comparing soil-moisture, snow, runoff, or
land-surface quantities.

Any future source-role proposal applying GF2 governance must retain the ERA5
parent collection and final/preliminary vintage, ERA5-Land collection/version,
variable semantics, land/ocean mask, temporal accumulation convention,
transformation, and checksum. A model using ERA5 or ERA5-Land cannot claim
either product as independent validation; independent station, satellite, or
regional reference data require a separate lineage review.

## Limitations and uncertainty

Higher spatial resolution is not equivalent to resolved local extremes. The
offline land simulation inherits forcing and historical observing-system limits
from ERA5, has no direct observation assimilation, and provides no standalone
operational uncertainty ensemble because tested forcing ensembles were
under-dispersive. Use the corresponding ERA5 uncertainty information only as a
partial context, then quantify additional uncertainty through independent
observations, regional stratification, and cross-product sensitivity checks.

## GUCM-H decision supported

Supports accepted [GF2 governance](../../decisions/0008-gf2-global-source-role-governance.md)
for shared global-substrate source roles, provenance, and validation boundaries.
That governance does not select ERA5-Land or accept its terms, access route,
source role, or retrieval. This evidence supports only a later eligibility and
lineage decision about whether ERA5-Land is a conditional land diagnostic; it
does not authorize data access, a cache, a grid, a schema, or any peril method.
