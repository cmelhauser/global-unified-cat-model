# Proposed global variable ontology

Status: proposed; source-agnostic and non-authorizing
Date: 2026-08-10
Decision supported: GF1

## Purpose

This is the common vocabulary for evaluating global variables before a source,
grid, feature cache, or peril model is selected. A variable belongs here only
with a physical rationale, declared support, and explicit role. Statistical
association alone is not a sufficient admission criterion.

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

## Variable admission gates

A variable may progress only as follows:

    research hypothesis
      -> ontology complete
      -> GF2 source-role/lineage audit
      -> GF3 protocol and blocked validation
      -> optional GF4 controlled study or its documented disposition
      -> GF5 context-contract inclusion
      -> named later peril decision

No ontology entry alone authorizes download, regridding, derived fields,
storage, model fitting, or a causal/correlation claim.
