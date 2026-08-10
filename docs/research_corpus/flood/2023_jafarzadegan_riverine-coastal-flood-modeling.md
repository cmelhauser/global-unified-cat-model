# Riverine and coastal flood-modeling evidence

**Record type:** scientific-review evidence; research-only and unselected

**Peril:** flood, with riverine and coastal process-boundary relevance

**GUCM-H decision supported:** accepted [GF1](../../decisions/0007-gf1-global-variable-governance.md)
all-peril variable and physical-hypothesis governance. This card reinforces
process, support, and uncertainty boundaries; it does not select a flood
source, endpoint, baseline, or validation route.

## Citation and access

Jafarzadegan, K., H. Moradkhani, F. Pappenberger, H. Moftakhari, P. Bates,
P. Abbaszadeh, R. Marsooli, C. Ferreira, H. L. Cloke, F. Ogden, and Q. Duan
(2023), “Recent Advances and New Frontiers in Riverine and Coastal Flood
Modeling,” *Reviews of Geophysics*, 61(2), e2022RG000788,
[doi:10.1029/2022RG000788](https://doi.org/10.1029/2022RG000788).
The [publisher record](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2022RG000788)
labels the article Open Access; the [NOAA Institutional Repository record](https://repository.library.noaa.gov/view/noaa/53527)
provides an additional official bibliographic and PDF-access record.

**Open-access / reuse status:** the article is labelled Open Access by the
publisher. Verify the applicable article licence before redistribution. It is
review evidence, not a primary hydrometeorological, hydrological, terrain, or
inundation data source.

## Scope and evidence

- **Spatial/temporal domain:** global review of riverine and coastal flood
  characterization and modeling. It does not supply a GUCM-H grid, event
  definition, time window, model configuration, or public data collection.
- **Inputs discussed:** meteorological forcing, hydrological and hydrodynamic
  processes, soil saturation, snow processes, topography, river morphology,
  land use, human activities, and data-assimilation/modeling information.
  The paper does not establish public status or permitted reuse for any
  underlying dataset; each would require its own source-role audit under GF2
  governance and a later D4 package.
- **Physical evidence:** riverine flooding entails distinct hydrological and
  hydrodynamic steps between meteorological forcing, river flow, flood depth,
  and inundation area. The review identifies interactions among soil, snow,
  terrain, morphology, land use, and human-system context as material to flood
  generation and uncertainty.

## GF1-governed proposed use

This evidence supports documenting separate **riverine forcing-to-response**
and **coastal-process interface** hypothesis families. For a riverine question,
an eventual physical hypothesis must distinguish forcing/antecedent state,
catchment and network support, routed discharge, and floodplain response. It
may not silently treat any one of precipitation, discharge, water level,
extent, duration, or depth as another.

The review is also evidence against borrowing a coastal-water-level component
as a generic flood endpoint. Coastal and riverine interfaces may be a future
compound-event question, but common wet or storm conditions do not themselves
define a residual cross-peril relationship.

This card does **not** define a pluvial endpoint or method. The existing flood
scope continues to require a separate pluvial pathway, event support, and
validation boundary.

## Validation, leakage, and uncertainty implications

- Declare the pathway, target quantity, causal support, event/time anchor,
  antecedent and routing windows, catchment/coastal segment, and static-context
  role before fitting or association screening. A global fixed lag is not
  supported.
- Keep complete hydrological events, upstream/downstream connected records,
  and coherent spatial/catchment blocks intact across development and final
  evaluation. A spatially adjacent pixel or a downstream response is not an
  independent holdout.
- Do not use a response or a model-derived product to define/calibrate a
  result and then call it independent validation. Rainfall does not validate
  inundation; discharge does not validate depth or extent; water-level skill
  does not validate inland inundation.
- Report uncertainty from forcing, antecedent state, routing/hydrodynamics,
  terrain/network and land-surface assumptions, regional transfer, observation
  coverage, and the stated response endpoint. Human-system variables are
  potential process/observation confounders here, not an authorization to add
  exposure, vulnerability, loss, or policy scope.

## Assumptions, limitations, and non-adoption boundary

The review describes heterogeneous, coupled systems and notes remaining limits
in accuracy, reliability, and uncertainty characterization. It does not prove
that a particular global input, regionalization, data-assimilation approach,
physics baseline, statistical model, or ML method transfers across catchments
or coastlines.

No source, variable list, product role, grid, cache, event catalogue, model,
correlation claim, or data retrieval is adopted by this card. GF1 governance is
accepted, but it remains source-agnostic and non-authorizing; GF2 governance is
also accepted, but no product, source role, terms conclusion, or retrieval is
accepted. [Decision 0010](../../decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts a separate H01 ocean–atmosphere research design only, under a hard
pre-execution hold. Its three candidate design roles (OISST v2.1, ERA5 monthly
pressure levels, and MERRA-2 `M2IMNPASM_5.12.4`) are not globally selected or
accepted and do not advance flood work. The owner must approve the
[H01 execution manifest](../../GF4_DP_01_EXECUTION_MANIFEST.md) before any
terms, credential, access, request, checksum, retention, or retrieval action;
no H01 data analysis or result is authorized. GF5 and a compatible flood-local
decision package remain required before implementation.
