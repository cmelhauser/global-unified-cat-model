# Gelaro et al. (2017) — MERRA-2 global reanalysis

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve MERRA-2, a feature cache, a grid, a variable list, or a retrieval.

## Citation and stable access

Gelaro, R., McCarty, W., Suárez, M. J., et al. (2017). *The Modern-Era
Retrospective Analysis for Research and Applications, Version 2 (MERRA-2)*.
Journal of Climate, 30, 5419–5454.
https://doi.org/10.1175/JCLI-D-16-0758.1. The authoritative operational
summary is NASA GMAO's [MERRA-2 system
characteristics](https://gmao.gsfc.nasa.gov/gmao-products/merra-2/system-characteristics_merra-2/),
with per-collection citations and access through NASA GES DISC.

**Access/reuse status (checked 2026-08-10):** NASA Earthdata provides open
access to NASA-led Earth-science data and states that data are CC0 unless a
collection identifies a restriction; see the [NASA data-use
policy](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-use-policy).
Verify the use constraints, Earthdata access conditions, DOI, collection
version, and retrieval date for each exact MERRA-2 collection before later
use. This status is not an implementation approval.

## Peril and domain scope

MERRA-2 is a global atmospheric reanalysis beginning in 1980. Its published
products are provided at 0.5° latitude by 0.625° longitude, with hourly
two-dimensional fields, three-hourly three-dimensional fields, 72 native
levels, and monthly releases. Its coupled context includes aerosols and an
observation-corrected land-precipitation treatment. It can inform common
environmental-context research across in-scope perils, but it is not a direct
hazard observation or a global event-validation reference.

## Proposed role and unselected options

The only role supported here is **a candidate structural-sensitivity peer** to
another future common physical-context source. It may help expose
model/assimilation dependence in global circulation, moisture, aerosol, and
surface-context diagnostics.

Unselected options include selecting MERRA-2 as GUCM-H's primary backbone,
averaging it with another reanalysis into synthetic truth, using it as an
independent validation reference, or selecting any MERRA-2 variable, grid, or
download path. None is selected by this card.

## Lineage, method, and validation implications

MERRA-2 uses a GEOS model and 3D-Var assimilation; sea-surface temperature and
sea ice are prescribed from observations, land is driven by
observation-corrected precipitation outside high latitudes, and aerosols are
assimilated/interactively represented. These parent inputs must be captured in
a future source-lineage record. Its field values cannot be assumed independent
of products derived from the same observations or reanalysis components.

In particular, NASA documents that IMERG Final uses MERRA-2 vertically
integrated water vapour in its production. Do not call IMERG Final independent
validation of a MERRA-2-driven precipitation or moisture result without a
documented dependency-safe design. A future source-role proposal applying GF2
governance must retain source, collection/version, final-vintage policy,
variable semantics, masks, time/forecast conventions, request, and checksums.

## Limitations and uncertainty

MERRA-2 has no ensemble members in its production system. NASA notes that
model precipitation is not directly constrained by observations and can retain
parameterization error and observing-system-related discontinuities or spurious
trends. Its spatial resolution also does not resolve many local extremes. Treat
cross-reanalysis disagreement, independent observations, time-blocked tests,
and region/season stratification as complementary uncertainty evidence rather
than interpreting one MERRA-2 field as a complete uncertainty estimate.

## GUCM-H decision supported

Supports accepted [GF2 governance](../../decisions/0008-gf2-global-source-role-governance.md)
for shared global-substrate source roles, provenance, and validation boundaries.
That governance does not select MERRA-2 or accept its terms, access route,
source role, or retrieval. This card supports only a later eligibility and
lineage decision for MERRA-2's conditional sensitivity role; it does not
authorize data access, a cache, a grid, a schema, or any peril method.
