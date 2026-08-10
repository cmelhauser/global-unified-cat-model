# ESA CCI (2026) — Soil Moisture v09.2 multi-sensor climate data record

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve ESA CCI Soil Moisture, a feature cache, a grid, a variable list, a
retrieval, or an independent-validation claim.

## Citation and stable access

European Space Agency Climate Change Initiative (ESA CCI), *Soil Moisture
v09.2*, current [official data page](https://climate.esa.int/en/projects/soil-moisture/data/),
[product documentation](https://climate.esa.int/en/projects/soil-moisture/soil-moisture-key-documents/),
and [terms and conditions](https://climate.esa.int/en/projects/soil-moisture/data/terms-and-conditions/).
The provider requires the use of Gruber et al. (2019), *Evolution of the CCI
Soil Moisture Climate Data Records and their underlying merging methodology*,
https://doi.org/10.5194/essd-11-717-2019; the COMBINED product also requires
Preimesberger et al. (2021), https://doi.org/10.1109/TGRS.2020.3012896.

**Access/reuse status (checked 2026-08-10):** the current data page calls v09.2
the latest release and says current and past versions are freely downloadable
from CEDA without registration. Its current terms page, however, says that
registration is required, use is scientific-only, and onward distribution of
original data is prohibited. Treat the delivery-route and terms discrepancy as
an unresolved source-role/terms finding under GF2 governance: a future proposal
must preserve the exact source, version, terms artifact, account/authorization
state, intended use, derivative and retention rights, and required attribution.
This card accepts none of them.

## Peril and domain scope

ESA identifies v09.2 as a global daily surface-soil-moisture record at
0.25-degree support, with ACTIVE, PASSIVE, and COMBINED products. The latest
version extends its record through 31 December 2024 and adds an end-to-end
uncertainty budget, a revised SMOS-incidence-angle approach, and updated
rescaling. The land-surface measurement support is potentially relevant to
drought, wildfire, flood antecedent state, and other source-agnostic
land-context research; it is not a hazard endpoint, an event footprint, or a
selected GUCM-H grid.

## Proposed role and unselected options

The only role supported here is **a candidate long-record land-state diagnostic
or structural-sensitivity layer**, subject to a compatible access route and a
versioned lineage assessment. It may help test a named land-state hypothesis;
it cannot silently define drought, fuel state, runoff, or a universal physical
context.

Unselected options include using the COMBINED product as a global truth field,
choosing a product's 0.25-degree delivery as the output grid, treating any
merged record as independent validation, selecting a static threshold or
missing-value rule, or retrieving data. None is selected by this card.

## Lineage, method, and validation implications

ESA documents that the product merges active scatterometer and passive
radiometer soil-moisture retrievals; v09.2 uses multiple active and passive
satellite sensors, and the COMBINED product adds its own merging/rescaling
lineage. A future source-role record applying GF2 governance must pin ACTIVE,
PASSIVE, or COMBINED identity; v09.2 release and product-user-guide/ATBD
revisions; contributing missions and algorithms; masks and uncertainty fields;
temporal coverage; and any rescaling, break-adjustment, or transform.

Cross-sensor agreement is not independent validation. A result using ESA CCI
Soil Moisture, a shared sensor/algorithm, or a common rescaling/calibration
parent cannot call this record independent without a documented pairwise
lineage, observation, transformation, and split verdict. A satellite-derived
surface layer also cannot validate deeper soil, groundwater, drought impact,
fire perimeter, or flood extent by itself.

## Limitations and uncertainty

The record has land-only, surface-layer, sampling, vegetation/roughness,
freeze/snow, radio-frequency-interference, sensor-transition, and merging
limitations. Product version and uncertainty fields must not be treated as a
complete hazard uncertainty budget. A future study must report sensor/product
family, quality/mask behavior, region/biome and observing-era stratification,
native-support limits, and sensitivity to active/passive/combined choices.

## GUCM-H decision supported

Supports accepted [GF2 governance](../../decisions/0008-gf2-global-source-role-governance.md)
for shared global-substrate source roles, provenance, terms, and validation
boundaries. That governance does not select ESA CCI Soil Moisture or accept its
terms, access route, source role, or retrieval. This card supports only a later
eligibility and lineage decision; it does not authorize data access, a cache, a
grid, a schema, or any peril method.
