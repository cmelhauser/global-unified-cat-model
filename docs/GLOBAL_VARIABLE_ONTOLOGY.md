# Global variable ontology

Status: accepted governance — [Decision 0007](decisions/0007-gf1-global-variable-governance.md); source-agnostic and non-authorizing
Date: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
Governance authority: GF1, accepted by Decision 0007

## Purpose

This is the common vocabulary for evaluating global variables before a source,
grid, feature cache, or peril model is selected. A variable belongs here only
with a physical rationale, declared support, and explicit role. Statistical
association alone is not a sufficient admission criterion. Decision 0007
accepts these governance controls only: it does not select a variable family,
feature list, source, grid, method, endpoint, or validation route.

The [all-peril dependency map](PERIL_DEPENDENCY_MAP.md) supplies the
peril-specific physical question, regionalization layers, endpoint exclusions,
and validation boundary that every future ontology entry must reference.

## Role vocabulary

| Role | Meaning | Prohibited interpretation |
|---|---|---|
| Shared context | Describes the large-scale physical state common to more than one peril | Hazard truth or independent validation |
| Process driver | A physically motivated variable expected to influence a named event process | Universal predictor or proof of causation |
| State/precondition | A slower-varying land, ocean, or atmosphere condition that may modify response | A separate hazard unless a peril decision says so |
| Diagnostic | Tests plausibility, stability, lineage, or sensitivity | Calibration or validation by default |
| Independent validation | Observation product with a documented non-overlap verdict | Any product different in name from a model input |

## Candidate variable families

| Family | Example quantities | Typical temporal support | Potential research use | Guardrails |
|---|---|---|---|---|
| Atmospheric circulation | Sea-level pressure, geopotential height, horizontal wind, vorticity, vertical velocity | Sub-daily to monthly | Storm steering, synoptic regimes, transport, large-scale co-occurrence | Retain vector/level/averaging semantics; do not use resolved reanalysis extremes as local truth |
| Thermodynamics | Temperature, humidity, dew point, CAPE/CIN, lapse-rate and moisture-flux diagnostics | Hourly to seasonal | Convective, TC, heat/drought/fire-weather context | Derived index formula, levels, and missingness must be versioned |
| Water and energy | Precipitation, evaporation, radiation, latent/sensible heat flux | Sub-hourly to monthly | Flood, drought, wildfire, compound wet/dry analysis | Accumulation window, forecast/analysis semantics, and gauge/reanalysis lineage matter |
| Land state | Soil moisture/temperature, snow, runoff, vegetation/land cover | Daily to monthly | Drought/fire preconditioning; runoff context | Land-only support and retrieval/forcing dependence must remain explicit |
| Ocean/coastal state | SST, ocean heat, waves, mean sea level, tides/surge context | Hourly to monthly | TC/coastal context and teleconnections | Ocean analysis is not a coastal-inundation endpoint or independent validation |
| Climate modes/regimes | ENSO, MJO, NAO, IOD, monsoon or circulation-regime descriptors | Weekly to seasonal | Pre-registered shared-context labels and stratification | A mode is a hypothesis-specific covariate, not a universal causal lever |
| Static descriptors | Topography, land/sea/ice mask, catchment, biome, coastline class | Versioned/static | Regionalization and support masks | They do not define a production grid or enter a generic correlation matrix |

## GF1 all-peril physical-hypothesis matrix

This matrix is the source-agnostic consolidation accepted as governance by
Decision 0007. It
does not choose a product, feature list, grid, or peril method. The more
detailed endpoint, regionalization, and validation boundaries remain in the
[all-peril dependency map](PERIL_DEPENDENCY_MAP.md).

| Peril | Candidate physical hypothesis and permitted role | Support and temporal orientation to pre-register | Confounders and required strata | Leakage boundary and prohibited role |
|---|---|---|---|---|
| Tropical cyclone | Circulation, thermodynamic, and ocean-state fields may describe basin- and lifecycle-specific environmental conditioning or diagnostics. | Basin, season, and storm-relative support; distinguish pre-genesis, evolution, and contemporaneous explanatory windows. | Basin, season/regime, lifecycle stage, location/land interaction, and observing/agency era; distinguish mediators such as track or intensity from exogenous context. | Never use reanalysis as resolved inner-core wind/radius truth or independent validation. No future storm position, intensity, track, or post-event field may enter an earlier reference-time claim. |
| Severe convection/hail | Thermodynamic, moisture, shear, and profile context may support a convective-environment hypothesis or diagnostic. | Profile/storm-environment support with a declared pre-convective or event-relative window. | Diurnal and seasonal cycle, terrain, convective regime/storm mode, size threshold, and radar/report/satellite regime. | Never equate favourable environment with observed hail, or treat radar, reports, satellite retrievals, and model diagnostics as interchangeable labels or independent validation. No post-storm proxy may enter same-event conditioning. |
| Flood | Atmospheric and water-energy fields may support rainfall-event hypotheses; land state and catchment/network descriptors may support runoff/discharge hypotheses. | Upstream/catchment and event/antecedent-accumulation support; routing and accumulation windows are pathway-specific. | Riverine, pluvial, coastal, and TC-rainfall pathway; routing, snow/soil state, terrain/drainage, regulation, urbanisation, and cloud/observation regime. | Rainfall is not inundation; discharge is not extent or depth. Do not use later event precipitation, downstream response, or a fitted hydrological product as independent validation of itself. |
| Wildfire | Fire-weather fields may describe conducive conditions; water and land state may be slower fuel-moisture preconditions. | Separate short weather windows from antecedent fuel/soil-water windows; retain event, biome, and seasonal support. | Biome/fuel/land cover, season, ignition/suppression context, sensor/collection era, and event segmentation. | Fire danger is not ignition, spread, perimeter, or burned area. Active-fire and burned-area observations cannot become same-event drivers or independent validation when lineage overlaps. |
| Drought | Water-balance, thermodynamic, land-state, snow/runoff, and climate-regime fields may support a named meteorological, agricultural, or hydrological drought-state hypothesis. | Declare drought type and accumulation window; no universal duration or index. | Hydroclimatic regime, snow/groundwater/irrigation or management context, baseline period, and observation/station support. | No single index silently defines all drought types. Derived reanalysis indices cannot independently validate parent fields; baseline, fitting, and trend treatment exclude final holdouts. |
| Coastal inundation | Relative/mean sea level, tide, surge/residual, wave/setup, and atmospheric/ocean context may support a component-resolved extreme-water-level hypothesis. | Coastal segment, vertical datum, tide/storm/wave timing, and long-term relative-sea-level context remain separate. | Tide/storm/wave regime, vertical land motion/datum, morphology/bathymetry, river interaction, and station/source support. | Water level is not inundation extent or depth; do not merge TC wind, coastal water level, and flood outputs. Reanalysis-forced or calibrated water-level products are not automatically independent validation. |

### Mandatory leakage registry

Every matrix entry must also record:

1. the reference-time or as-of availability cutoff, including whether the
   proposed claim is retrospective or operational;
2. complete storm, fire, drought-episode, catchment, and spatial-block
   integrity;
3. a response/target-proxy verdict: a candidate driver cannot be an undeclared
   consequence or same-event proxy of the target;
4. a source-lineage verdict covering common assimilation, gauges, satellites,
   forcing, calibration, and transforms;
5. development-only fitting for anomaly baselines, detrending, imputation,
   scaling, regionalization, and feature selection; and
6. the native-support and crosswalk boundary: resampling cannot manufacture
   event-scale information or turn missing observation coverage into zero
   hazard.

## Required field record

Every proposed variable/source pair must record:

1. Quantity, units, sign convention, vertical/surface reference, and
   accumulation/averaging semantics.
2. Native spatial and temporal support; calendars, time zone, and final versus
   preliminary/revised vintage.
3. Physical hypothesis, named target/event system, expected lag/sign where
   applicable, and confounders.
4. Intended role and prohibited roles, including independent-validation
   boundary and known source lineage.
5. Training-period anomaly baseline, seasonal adjustment, trend treatment,
   transformation, quality/missingness rule, and uncertainty representation.
6. Regionalization crosswalk, area/mask policy, and source-to-analysis support
   transformation.
7. Validation split, alternate-source sensitivity test, provenance fields, and
   retirement/supersession policy.
8. Reference-time cutoff, response/proxy verdict, complete-event/block rule,
   and development-versus-final-holdout boundary.

## Variable admission gates

A variable may progress only as follows:

    research hypothesis
      -> ontology complete under accepted GF1 governance
      -> source-role/lineage audit under accepted GF2 governance
      -> accepted GF3 protocol and pre-registered blocked-validation design
      -> synthetic GF4-A rehearsal only, or H01 research-design acceptance
         (Decision 0010; hard pre-execution hold)
      -> separate execution manifest completed and explicitly owner-approved
      -> any later permitted data-bearing GF4-DP study, results, and review
      -> GF5 context-contract inclusion
      -> named later peril decision

No ontology entry alone authorizes download, regridding, derived fields,
storage, model fitting, or a causal/correlation claim. Decision 0010 accepts
the [GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md) as a research
design only. It leaves candidate sources as H01-scoped design roles, not global
product or source-role selection, and imposes a hard pre-execution hold pending
a separate completed, explicitly owner-approved
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md). No provider terms,
credentials, requests, retrieval, cache, analysis/result, grid, schema,
pipeline, GF5, or peril package is authorized, apart from the owner-only
Earthdata account/terms action in Decision 0011. Decision 0006's
[GF4-A synthetic rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md) passed
process controls only and does not execute a scientific blocked-validation design.
