# All-peril global-context and dependency map

Status: GF1/GF2/GF3 governance accepted; H01 research design accepted with a
hard pre-execution hold (as of 2026-08-10; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md) for the staged state); research-only dependency map; no source, method,
grid, schema, data-bearing study execution, or peril implementation selected

Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Applies to: tropical cyclone (TC), severe convection/hail, flood, wildfire,
drought, and coastal inundation

## Purpose and decision boundary

[Decision 0004](decisions/0004-global-foundation-resequencing.md) makes the
Global Foundation sequence applicable to every in-scope peril. This map makes
that sequencing operational: it identifies what may be investigated as shared
global context, which regionalization layers later packages must distinguish,
and where peril interfaces must not be silently merged.

An arrow or relationship below is a **candidate physical hypothesis or
conditioning relationship**, not a selected predictor, causal claim, data role,
or model edge. Any future data-bearing global study output must be a
hypothesis-led, regionalized dependence atlas—not a worldwide correlation
matrix, joint event generator, or universal copula
([dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md)).

This document does not authorize primary-data retrieval, a cache, a numerical
study, a grid, a schema, a peril stage, or a generative multi-peril model. Those
remain behind the Global Foundation gates and later peril-specific decisions.

## Shared global context: permitted roles, not a universal model

The GF1-governed [global variable ontology](GLOBAL_VARIABLE_ONTOLOGY.md)
defines five distinct roles: shared context, process driver, state/precondition,
diagnostic, and independent validation. A future source may have only the role
documented in its accepted context and peril package; a common-context field is
never, by that fact alone, local hazard truth or independent validation.

| Global family | Candidate shared role across the map | Peril-relevant research questions | Required guardrail |
|---|---|---|---|
| Atmospheric circulation | Large-scale circulation, storm steering/transport, synoptic-regime and co-occurrence context | TC evolution; convective environments; wet-storm and flood context; fire weather; coastal storm forcing | Preserve vector, level, time support, and crosswalk semantics. Do not represent sub-grid hail or TC inner-core extremes as resolved truth. |
| Thermodynamics | Temperature, humidity, stability, lapse-rate, moisture-flux, and evaporative-demand context | TC and convection context; wet/dry conditions; fire-weather and drought context | A derived index needs a versioned formula, levels, missing-data rule, and hypothesis; it is not a universal predictor. |
| Water and energy | Precipitation, evaporation, radiation, and surface-flux context | Rainfall pathways, drought water balance, fire-weather preconditions, and compound wet/dry questions | Accumulation/averaging, final versus preliminary vintage, gauge/assimilation lineage, and native support remain explicit. |
| Land state | Soil moisture/temperature, snow, runoff, vegetation/land-cover context | Drought and wildfire preconditioning; catchment/runoff context for flood | Land-only support and forcing/retrieval dependencies prohibit treating the field as an independent peril observation. |
| Ocean and coastal state | SST/ocean-heat, wave, mean-sea-level, tide, and surge context | TC environmental context and coastal extreme-water-level context | Ocean analysis is not a coastal-inundation endpoint, and a common ocean product is not independent validation. |
| Climate modes and regimes | Pre-registered labels for stratification, lagged hypotheses, and transfer-stability checks | All perils, only where the mechanism and support are declared | Mode membership is not a universal causal lever or proof of concurrence. |
| Static/support descriptors | Terrain, catchment/network, biome/fuel, coast class, land/sea/ice mask, and observation-support metadata | Regionalization, masks, validation strata, and abstention | They do not select an output grid or form a generic correlation matrix. |

The candidate families and their safeguards come from the
[ontology](GLOBAL_VARIABLE_ONTOLOGY.md). They must be evaluated through the
layered source-role approach in the
[reanalysis selection protocol](REANALYSIS_SELECTION_PROTOCOL.md): common
physical context, structural sensitivity, surface specialist, and
peril-specific observation/validation are different roles. Reanalysis agreement
is robustness evidence, not truth; a downstream or shared-forcing product is
not independent merely because it has a different name.

## Required future GF5 handoff for every peril

The proposed [Global Context Contract](GLOBAL_CONTEXT_CONTRACT.md) becomes
effective only after GF5 acceptance. When it does, every regional/peril package
must consume the same contract **selectively**, rather than inherit an
all-purpose predictor list.

| Required handoff statement | All-peril rule |
|---|---|
| Contract identity and source role | Name the exact accepted contract version, source/product/version, final-vintage policy, and whether each field is conditioning, sensitivity, specialist context, or diagnostic. Do not relabel it as independent validation. |
| Variable and support semantics | Name quantity, units, level/reference, averaging or accumulation, quality/missingness, uncertainty, native support, calendar/UTC, and transformation to the declared analysis support. |
| Conditioning boundary | State the physical hypothesis, anomaly/season/trend treatment, climate-regime or lag/window rule, and development/final split boundary. A shared field may remain diagnostic-only. |
| Regionalization | Name region-set and crosswalk versions, membership/weighting rule, observation-support layer, and unsupported-region or abstention behavior. A future peril result may not be pooled with an incompatible crosswalk. |
| Lineage and validation | Record parent products, transforms, manifest hashes, input/validation non-overlap verdict, blocked stability tests, diagnostics, and uncertainty scope. |
| Peril autonomy | Define the peril endpoint, event system, inputs, independent validation, uncertainty model, physics/statistics baseline, and later sparse output contract separately. GF5 does not select any of them. |

The all-peril handoff requirements are consistent with the
[regionalization framework](REGIONALIZATION_FRAMEWORK.md): its layers are
many-to-many and purpose-specific, not one universal global partition.

## Canonical decision dependencies and legacy evidence aliases

The canonical path is:

    D0 evidence gate
      -> GF0, accepted GF1/GF2 shared-variable/source-role governance, and accepted GF3 governance
      -> accepted synthetic GF4-A ([control record passed](GF4_A_SYNTHETIC_REHEARSAL.md)); H01 design accepted under Decision 0010 with a hard pre-execution hold
      -> separate H01 execution manifest completed and explicitly owner-approved
      -> any later H01 execution, results, and independent review, then GF5 handoff
      -> one peril-local intent
      -> that peril's D2--D7 package
      -> validated peril slice and later D9 scale-out

Decision 0002 is the accepted **TC-only** peril-local intent. Every other
peril will need its own bounded intent record after GF5; no evidence-card
shorthand carries decision authority or implies a selected source/method.

| Evidence shorthand | Canonical dependency interpretation |
|---|---|
| TC-01 | Evidence-card shorthand for the retained TC branch in [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md) and its paused [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md) D2--D7 proposal |
| FLOOD-01 | Evidence-card shorthand only. It becomes a future flood-local intent plus GF5-linked D2--D7 package; it does not authorize a flood input, target, or validation route |
| Drought D-01 through D-04 | Evidence-card subquestions only. They are inputs to a future drought-local intent and GF5-linked D2--D7 package, not parallel governance decisions |
| Coastal C-01 through C-04 | Evidence-card subquestions only. They are inputs to a future coastal-local intent and GF5-linked D2--D7 package, not parallel governance decisions |

The controlled data inventories retain those aliases as traceability labels.
Their interpretation is governed by this map and the
[decision register](DECISION_REGISTER.md), not by their individual evidence
cards.

## Peril maps

### Tropical cyclone

| Dependency dimension | Research-only map |
|---|---|
| Future GF5 context consumption | Candidate atmospheric-circulation, thermodynamic, ocean/coastal-state, and climate-regime context may be declared for a basin/season hypothesis. It can condition occurrence or evolution research, but cannot stand in for observed inner-core wind, wind radii, track, or a final footprint. |
| Regionalization and support units | TC basin; season; declared climate regime; ocean, land, and coastal support; complete storm; observing/agency era; and validation coverage are distinct candidate layers. A basin is not a universal wind-response region. |
| Candidate process relationships | Large-scale atmospheric and ocean context **may condition** basin- and season-aware TC occurrence/evolution. Track, intensity, size/radii, near-surface wind, and TC-associated rainfall remain different quantities with different error structures. A later footprint hypothesis must describe its own track-to-wind physics/statistics path. |
| Explicit perimeter | This lane is TC meteorological hazard. TC-associated rainfall is a flood interface; coastal water level, storm surge, and inundation are coastal-lane interfaces. None may be included in TC wind simply because a parent storm is shared. |
| Data/validation lineage cautions | Reanalysis may provide environmental context but cannot validate resolved peak winds or radii. A best-track archive reused for fitting cannot be independent final validation. Candidate ocean-wind products require support alignment and source-lineage review; satellite-family overlap can make a second product diagnostic only. |

Evidence: [TC scope and options](research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md),
[ERA5 TC conditioning limit](research_corpus/tc/2020_hersbach_era5-global-reanalysis.md),
[global parametric-footprint evidence](research_corpus/tc/2018_tan_global-parametric-wind-hazard.md),
and [NBS ocean-wind lineage/validation caution](research_corpus/tc/2022_saha_nbs-v2-tc-winds.md).

### Severe convection and hail

| Dependency dimension | Research-only map |
|---|---|
| Future GF5 context consumption | Candidate circulation and thermodynamic context may support a declared convective-environment or profile hypothesis, with climate-regime and season metadata. It remains context/diagnostic unless a later hail package admits a specific role. |
| Regionalization and support units | Convective environment; season/circulation regime; hail-size threshold; radar/report/satellite observation regime; and geographic/observing-system era must be distinguishable. These layers describe physics or data support, not a globally transferable hail target. |
| Candidate process relationships | Atmospheric ingredients/profiles **may support** separate research of thunderstorm occurrence and conditional hail severity. They do not make reported size, radar-estimated size, model diagnostics, and satellite retrievals interchangeable. |
| Explicit perimeter | Hail is not a generic convective-precipitation, TC, or flood endpoint. Shared convective conditions or a common storm window do not establish a cross-peril edge or allow a hail observation to fill a flood label. |
| Data/validation lineage cautions | Hail is sub-grid relative to global reanalysis and observing systems are heterogeneous. Satellite climatology is a candidate comparison/stratification family, not event-level ground truth. Regional observational products and any environment model need leave-region-out, blocked-time, target-aligned evaluation and an explicit unsupported-region result. |

Evidence: [hail Earth-system review](research_corpus/hail/2020_allen_understanding-hail-earth-system.md),
[global very-large-hail reconstruction and transfer warning](research_corpus/hail/2026_battaglioli_global-very-large-hail.md),
and [passive-microwave climatology limits](research_corpus/hail/2026_nasa_passive-microwave-hail-climatology.md).

### Flood

| Dependency dimension | Research-only map |
|---|---|
| Future GF5 context consumption | Candidate water/energy and circulation context may support precipitation and wet-storm hypotheses; land-state and static catchment/network descriptors may support runoff/discharge context. Every transformation must preserve the forcing, accumulation, catchment, and native-support boundary. |
| Regionalization and support units | Hydrological event; catchment/network; riverine versus pluvial pathway; rainfall/catchment strata; flood-cause classification; observation/cloud/clear-view regime; and climate/hydroclimatic regime are distinct candidate layers. |
| Candidate process relationships | Precipitation accumulation **may define a rainfall event** for a pluvial pathway, but rainfall is not an inundation response. Meteorological forcing plus declared river-network, terrain, drainage, soil, and land-surface controls **may support** a riverine discharge/floodplain-response hypothesis. |
| Explicit perimeter | Riverine, pluvial, coastal/tidal, and TC-rainfall pathways remain separate until a later event-attribution and interface rule is accepted. Discharge, rainfall, extent, duration, and depth are not interchangeable hazard outputs. |
| Data/validation lineage cautions | A hydrological reanalysis used to define or calibrate a discharge hazard cannot validate that same result. Gauge-adjusted satellite precipitation needs a lineage audit. Remote-sensing flood extent has driver, cloud, and selection limits; it cannot turn a rainfall or discharge score into a depth/inundation claim. |

Evidence: [riverine/pluvial scope and validation boundaries](research_corpus/flood/2026_theonlymuffinbot_flood-options.md),
[global flood-monitoring product limits](research_corpus/flood/2024_copernicus_global-flood-monitoring.md),
and [satellite flood-depth comparison boundary](research_corpus/flood/2024_betterle_satellite-flood-depth.md).

### Wildfire

| Dependency dimension | Research-only map |
|---|---|
| Future GF5 context consumption | Candidate thermodynamic, water/energy, atmospheric-circulation, land-state, and climate-regime context may support a fire-weather or fuel-moisture hypothesis. Biome/fuel and observation-support layers must be explicit rather than hidden in a global coefficient. |
| Regionalization and support units | Fire-weather/fuel domain; biome/ecoregion; hemisphere and seasonal regime; land-cover/fuel context; fire event; sensor/collection/observation regime; and region/year blocks are distinct candidate layers. |
| Candidate process relationships | Temperature, relative humidity, wind, and preceding precipitation **may support** weather-based fire-danger research; slower land and drought-related conditions may be a precondition. Fire danger, ignition, fire spread, burned area, and event footprint remain separate targets/processes. |
| Explicit perimeter | A drought state is not automatically a wildfire event, and a fire-danger index is not observed ignition or burned area. Do not create a drought–wildfire joint frequency or double-count a shared dry state unless a later package defines the compound question, event support, and evidence. |
| Data/validation lineage cautions | A fire-danger product derived from a common reanalysis is not independent validation of an ERA5-conditioned result. Burned-area products can share algorithm and active-fire lineage; different collection names do not prove independent validation. Block by fire event, time, biome/ecoregion, sensor regime, and product role. |

Evidence: [global seasonal fire-danger and regional-blocking evidence](research_corpus/wildfire/2024_di-giuseppe_global-seasonal-fire-danger.md),
[GEFF/ERA5 fire-danger boundary](research_corpus/wildfire/2021_ecmwf_geff-era5-fire-danger.md),
[MODIS burned-area role](research_corpus/wildfire/2018_giglio_modis-mcd64a1-burned-area.md),
and [VIIRS continuity/independence caution](research_corpus/wildfire/2024_giglio_viirs-vnp64a1-v002-burned-area.md).

### Drought

| Dependency dimension | Research-only map |
|---|---|
| Future GF5 context consumption | Candidate water/energy, thermodynamic, land-state, snow/runoff, and climate-regime context may be used only for a named drought-type and accumulation-window hypothesis. The future peril package must identify which fields are meteorological, soil-water, hydrological, or diagnostic. |
| Regionalization and support units | Hydroclimatic regime; drought type; accumulation window; land/snow/terrain context; precipitation/station-support regime; data-sparse or outside-coverage domain; and complete drought episode/time block are distinct candidate layers. |
| Candidate process relationships | Precipitation and potential evaporative demand **may form** a meteorological water-balance/standardized-index hypothesis. Soil moisture, streamflow, groundwater/storage, snow, and vegetation are distinct candidate drought states or diagnostics, not interchangeable measurements of one universal drought. |
| Explicit perimeter | Drought is slow-onset and multi-timescale. A single index or composite must not silently define agricultural, hydrological, fire, or flood hazard; a dry or wet climate context alone is not a cross-peril dependence edge. No impact, yield, policy, exposure, vulnerability, or loss component is in scope. |
| Data/validation lineage cautions | Reanalysis-derived drought indices are not independent of their parent reanalysis or downstream derivatives. Station-assimilating precipitation products cannot be validated against the same stations without an auditable withheld/source-family split. Validate the claimed drought type against type-appropriate evidence and evaluate onset, duration, severity, recovery, and footprint separately. |

Evidence: [WMO drought-type and validation guidance](research_corpus/drought/2016_wmo_handbook_drought-indicators.md),
[SPEI water-balance and independence boundary](research_corpus/drought/2010_vicente-serrano_spei.md),
[ERA5-Drought lineage/ensemble caution](research_corpus/drought/2026_ecmwf_era5-drought-ensemble-indices.md),
and [CHIRPS station-dependence and coverage caution](research_corpus/drought/2015_funk_chirps_precipitation.md).

### Coastal inundation

| Dependency dimension | Research-only map |
|---|---|
| Future GF5 context consumption | Candidate ocean/coastal and atmospheric-circulation context may support a declared extreme-water-level component hypothesis. Regional mean level, tide, surge, wave, storm-regime, and vertical-datum semantics must remain explicit; none is automatically an inland-inundation endpoint. |
| Regionalization and support units | Coastal segment; tide regime/range; tropical versus extratropical storm regime; wave climate; relative-sea-level/vertical-datum context; coastline morphology where evidenced; station/source support; and event/time block are distinct candidate layers. |
| Candidate process relationships | Baseline/mean sea level, tide, storm-driven surge/residual, and—only where separately scoped—wave/setup **may form** a component-resolved extreme-water-level question. A TC or other storm can be a common parent forcing/event context, but does not merge wind, surge, water level, and inundation into one output. |
| Explicit perimeter | Coastal extreme water level, wave/runup, and inland inundation are different endpoints. Coastal/tidal inundation remains separate from riverine and pluvial flood pathways; TC wind and TC rainfall remain in their respective lanes unless a later interface decision says otherwise. |
| Data/validation lineage cautions | Reanalysis-forced or modelled water levels are not automatically independent validation. Tide-gauge records require station/source, datum, calibration, and event/time non-overlap checks. Water-level agreement cannot validate inundation extent/depth; component and total scores must remain separate. |

Evidence: [IPCC component and regional-context boundary](research_corpus/coastal/2021_ipcc_ar6_wgi_ch09_sea-level.md),
[regional-frequency and holdout evidence](research_corpus/coastal/2024_collings_global-regional-frequency-analysis.md),
[GTSM–ERA5-E lineage and endpoint limit](research_corpus/coastal/2025_aleksandrova_gtsm-era5-e.md),
and [GESLA station-data caveats](research_corpus/coastal/2023_haigh_gesla-v3.md).

## Cross-peril interfaces: double-counting and conditional-independence rules

The [compound-event typology](research_corpus/shared/2020_zscheischler_compound_event_typology.md)
requires the project to distinguish preconditioned, multivariate, temporal, and
spatial compound events. It does not supply a joint distribution. Until a later
accepted dedicated decision, the default is **conditional independence after
documented shared global context**; an additional residual edge needs a named
mechanism, aligned support, independent lineage, blocked stability and
tail/conditional diagnostics, and uncertainty treatment.

| Interface | Boundary that prevents double counting | Default treatment before a later accepted interface study |
|---|---|---|
| TC wind ↔ TC rainfall/flood | A TC wind footprint does not include rainfall; TC-associated rainfall has a separately declared flood pathway and endpoint. Keep the complete parent storm intact in any future split. | Common event/window may be recorded as context only. No cross-peril edge or duplicate combined footprint. |
| TC wind ↔ coastal water level/inundation | TC meteorological wind, coastal surge/water level, and inundation have separate error structures and lanes. Coastal products must not be added to a TC wind event without a component/attribution rule. | Common storm forcing is a candidate mechanism, not a selected dependence distribution or validation shortcut. |
| Riverine ↔ pluvial ↔ coastal flood | Discharge/floodplain, local rainfall/runoff, and coastal/tidal pathways have separate drivers and observed endpoints. Mixed-driver events require a future attribution policy rather than generic "flood" aggregation. | Treat each pathway as separate; do not sum overlapping footprints or infer a common likelihood from a shared wet period. |
| Drought ↔ wildfire | Dry or fuel-related state may be a slow precondition, but drought indicators and wildfire occurrence/burned area are not duplicate measurements of one hazard. | Condition on an explicit shared state if warranted; do not turn a drought index into a wildfire event or model a residual edge by default. |
| Severe convection/hail ↔ pluvial flood | Shared convective environment or same-day storm occurrence does not align hail-size, precipitation, runoff, and flood-observation support. | Keep endpoints, observation products, and event definitions distinct; any co-occurrence is descriptive until mechanism- and support-aligned evidence passes blocked tests. |
| All other peril pairs and cross-region concurrence | Common season, climate mode, reanalysis family, regional label, or calendar overlap can create apparent association without physical coupling. Within-peril footprint dependence is also not cross-peril dependence. | Conditional independence after shared context; report stable regional co-occurrence only as a diagnostic unless a later decision authorizes more. |

For every candidate interface, source overlap is an additional double-counting
hazard: two products can share satellite observations, gauges, forcing,
assimilation, calibration, or transformations. Product-name difference alone
does not establish independence. The required blocked, lineage-aware tests and
the separation of ordinary association from causation are set out in the
[dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md) and
[causal-discovery evidence](research_corpus/shared/2019_runge_causal-discovery-earth-system.md).

## Global-to-regional analysis safeguards

Before the H01 study design accepted in Decision 0010 could be considered for
execution, its separate execution manifest must be complete and explicitly
owner-approved. Each candidate relationship in this map also needs a
pre-registered `GF3-H-ID` and estimand record:
event or variable, mechanism class, support, expected lag/sign, confounders,
region, season/regime, source-lineage and pairwise-independence verdict,
crosswalk-ledger version, null/comparator, hypothesis family, and intended
decision use. Global association work must use native-support-aware crosswalks,
seasonal and trend-aware diagnostics, complete-event/time/space blocks,
purged/embargoed evaluation, multiplicity controls, and source/era/regional
stability checks. Anomaly, detrending, scaling, imputation, feature-selection,
and regionalization rules must be estimated within the permitted development
chronology, not with future/final-holdout information
([preprocessing evidence](research_corpus/shared/2026_furtado_compound-event-statistical-significance.md)).
It must not materialize dense global event cubes. H01 design acceptance is
subject to the hard pre-execution hold in
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md); its candidate
sources are study-scoped design roles only. Until the separate
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) is complete and
explicitly owner-approved, none of these controls authorizes provider terms,
credentials, requests, retrieval, cache, analysis/results, a grid, schema,
pipeline, GF5, or D2--D7 work.

The project must keep three questions separate:

1. Shared-driver conditioning: whether a versioned global context describes a
   large-scale state relevant to more than one peril.
2. Peril-specific response: whether a stated endpoint responds consistently in
   a named regional/support stratum.
3. Cross-peril dependence: whether a residual mechanism remains after shared
   context, with tail behavior and uncertainty evaluated at aligned support.

The current evidence supports regional, physics-led evaluation—not a single
worldwide response coefficient or a global spatial-extremes fit
([spatial-extremes evidence](research_corpus/shared/2022_huser_wadsworth_spatial-extremes.md)).
Climate-consistent shared conditioning, if later used, must retain provenance
and remain hazard-only ([multi-hazard provenance evidence](research_corpus/shared/2024_stalhandske_multihazard_climate_consistency.md)).

## Handoff checklist for a future regional/peril package

Before a later D2--D7 or D9 package can rely on this map, it must document:

1. the exact accepted Global Context Contract and region/crosswalk versions;
2. the named shared-context variables and their allowed/prohibited roles;
3. the peril endpoint, event system, process-domain units, and excluded
   neighboring-peril components;
4. the candidate physical relationship and whether it is shared-driver,
   precondition, within-peril structure, or proposed cross-peril mechanism;
5. source, calibration, and independent-validation lineage verdicts;
6. support alignment, blocking, stability, tail/co-occurrence diagnostics,
   uncertainty, effective support, multiplicity family, result classification,
   and unsupported-region fallback; and
7. a statement that no generative multi-peril dependence distribution has been
   selected unless a later dedicated decision explicitly accepts one.

Satisfying this checklist does not approve implementation. It ensures that the
global foundation is consumed consistently while each peril retains its own
science and validation boundary.
