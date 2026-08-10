# NOAA/NCEI (2026) — OISST Version 2.1 observational SST analysis

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve OISST, a feature cache, a grid, a variable list, a retrieval, or an
independent-validation claim.

## Citation and stable access

Huang, B., Liu, C., Banzon, V. F., Freeman, E., Graham, G., Hankins, W.,
Smith, T. M., & Zhang, H.-M. (2020). *NOAA 0.25-degree Daily Optimum
Interpolation Sea Surface Temperature (OISST), Version 2.1*. NOAA National
Centers for Environmental Information. https://doi.org/10.25921/RE9P-PT57.
The authoritative current product page is NOAA/NCEI's [OISST product
record](https://www.ncei.noaa.gov/products/optimum-interpolation-sst); the
method reference is Huang et al. (2021), *Improvements of the Daily Optimum
Interpolation Sea Surface Temperature (DOISST) Version 2.1*,
https://doi.org/10.1175/JCLI-D-20-0166.1.

**Access/reuse status (checked 2026-08-10):** NCEI exposes download, THREDDS,
and ERDDAP access and its metadata requires the dataset citation and refers
users to the CDR Use Agreement. Preserve the exact product/metadata page,
applicable use agreement, citation, endpoint, and review date before any later
proposal. Public access is not, by itself, a conclusion about every derivative,
redistribution, or retained asset, and this card does not accept any terms.

## Peril and domain scope

Daily OISST v2.1 is a spatially complete, global-ocean 0.25-degree sea-surface
temperature analysis from 1 September 1981 to present, updated daily. It also
publishes anomalies, an error field, and sea-ice information. Version 2.1
replaced version 2 in 2020; the provider describes important input and
processing changes within the v2.1 production history. Its native analysis
support is not a GUCM-H output-grid choice or a local ocean-extreme observation.

## Proposed role and unselected options

The only role supported here is **a candidate SST observational anchor or
diagnostic/sensitivity layer** for a named future shared-context question, such
as TC or coastal environmental context. It is not an observed TC intensity,
coastal-water-level, inundation, or peril footprint target.

Unselected options include making OISST the global context backbone, choosing
its 0.25-degree grid, treating the anomaly field as a universal climate-state
definition, using it as independent validation by provider name alone, or
retrieving any assets. None is selected by this card.

## Lineage, method, and validation implications

NCEI describes OISST as an optimum-interpolation analysis of satellite SST,
ship and buoy observations, Argo-float observations, and gridded sea-ice
concentration. Satellite and ship observations are bias-adjusted against buoys;
the analysis fills gaps, and marginal-ice-zone proxy SSTs are derived from sea
ice. A future source-lineage record applying GF2 governance must therefore
identify the exact OISST production state, AVHRR/other satellite inputs, in-situ
and sea-ice parents, quality/error fields, anomaly baseline, and any chosen
subset or transform.

OISST cannot be called independent validation of a result that uses OISST, its
parents, a shared SST analysis, or transformations/calibration built from them.
Any proposed independent role requires a pairwise source-lineage and split
verdict; a different SST product name or a regridded delivery does not establish
independence.

## Limitations and uncertainty

The product is an interpolated and bias-adjusted analysis, not a dense network
of direct observations. Observing-system/platform changes, source bias
adjustment, gap filling, sea-ice proxy treatment, and production updates create
structural and temporal uncertainty. A future study must retain the error and
quality semantics where appropriate; report native-support, sea-ice, region,
season, and era sensitivity; and avoid inferring sub-grid or local-extreme skill
from the nominal 0.25-degree delivery.

## GUCM-H decision supported

Supports accepted [GF2 governance](../../decisions/0008-gf2-global-source-role-governance.md)
for shared global-substrate source roles, provenance, and validation boundaries.
That governance does not select OISST or accept its terms, access route, source
role, or retrieval. This card supports only a later eligibility and lineage
decision about OISST's conditional diagnostic/anchor role; it does not
authorize data access, a cache, a grid, a schema, or any peril method.
