# NASA/NSIDC (2026) — SMAP SPL3SMP Version 9 surface soil moisture

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve SMAP SPL3SMP, a feature cache, a grid, a variable list, a retrieval, or
an independent-validation claim.

## Citation and stable access

O'Neill, P. E., Chan, S., Njoku, E. G., Jackson, T., Bindlish, R., & Chaubell,
J. (2023). *SMAP L3 Radiometer Global Daily 36 km EASE-Grid Soil Moisture*
(SPL3SMP, Version 9). NASA National Snow and Ice Data Center Distributed Active
Archive Center. https://doi.org/10.5067/4XXOGX0OOW1S. The authoritative product
record is [NSIDC SPL3SMP Version 9](https://nsidc.org/data/spl3smp/versions/9).

**Access/reuse status (checked 2026-08-10):** NSIDC identifies Version 9 as the
current version and requires a free NASA Earthdata Login account for access.
NASA's [data-use policy](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-use-policy)
states that NASA-led mission data are generally CC0 unless a collection labels a
restriction, while Earthdata applications can require their own authorization
or EULA. A later proposal must preserve the exact collection/DOI, current
collection-specific use constraints, Earthdata authorization and terms state,
citation, access route, and retrieval date. This card accepts no credentials,
terms, or retrieval.

## Peril and domain scope

SPL3SMP is a Level-3 composite of daily global-land surface-soil-moisture
estimates from the SMAP L-band passive microwave radiometer. Version 9 is
delivered on the 36-km EASE-Grid 2.0, covers 31 March 2015 to present, and spans
about 85.044 degrees north to south. Its recent, satellite-native land-state
support may be relevant to drought, wildfire, and flood antecedent-condition
research; it is not a direct peril observation, event footprint, or a selected
GUCM-H grid.

## Proposed role and unselected options

The only role supported here is **a candidate recent satellite land-state
diagnostic or sensitivity reference** for a named source-agnostic hypothesis.
It can complement—not automatically validate—longer reanalysis or multi-sensor
records.

Unselected options include treating SPL3SMP as a global soil-moisture truth
field, selecting its 36-km EASE-Grid support as a GUCM-H grid, using it as
independent validation without lineage review, turning daily surface moisture
into a drought/flood/wildfire endpoint, or retrieving data. None is selected by
this card.

## Lineage, method, and validation implications

Version 9 applies improved processing to input Level-2 radiometer brightness
temperatures; the product record also identifies ancillary data and retrieval/
surface-quality flags. A future source-role record applying GF2 governance must
retain the exact Level-3 and parent Level-2/ancillary versions, processor and
algorithm documentation, quality and surface masks, temporal convention,
EASE-Grid transform, requested subset, and checksum.

Its distinct provider and sensor do not establish independence. A future
pairwise verdict must check shared ancillary data, resampling, model
calibration, assimilation, and any common observations or transformations. The
product cannot independently validate a result trained on it or related
SMAP-derived quantities, and it cannot directly validate deeper soil state,
groundwater, fire perimeter, burned area, flood extent, or loss.

## Limitations and uncertainty

The record is a coarse, surface-layer radiometric retrieval with finite mission
history, quality/surface masks, and sampling limitations. Vegetation,
roughness, freeze/thaw, radio-frequency interference, open-water, and native
support affect suitability. A future study must report quality masks and
retrieval state, coverage/era, biome and hydroclimatic stratification,
observation-support mismatch, and sensitivity to the short record rather than
converting nominal 36-km resolution into a local-hazard claim.

## GUCM-H decision supported

Supports accepted [GF2 governance](../../decisions/0008-gf2-global-source-role-governance.md)
for shared global-substrate source roles, provenance, terms, and validation
boundaries. That governance does not select SPL3SMP Version 9 or accept its
terms, access route, source role, or retrieval. This card supports only a later
eligibility and lineage decision; it does not authorize data access, a cache, a
grid, a schema, or any peril method.
