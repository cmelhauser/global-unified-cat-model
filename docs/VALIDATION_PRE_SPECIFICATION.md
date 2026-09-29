# Validation pre-specification

Status: Phase 1 design constraint — no pilot implementation, data, or metric
selected; TC D1 intent only (Decision 0002), with D2--D7 paused

## Canonical dependency boundary

This pre-specification is research-only design evidence. Legacy decision
identifiers retained in linked evidence are shorthand only; use
[PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) for the canonical all-peril
mapping and boundary. Future per-peril validation implementation requires the
accepted GF5 Global Context contract, that peril's own local intent, and a
compatible D2--D7 package; this document selects no data, source role, method,
or metric.

## Common rules

1. Define the hazard output and observation support before choosing a score.
2. Assign every source one declared role: input, calibration, independent
   validation, or diagnostic. A source may not hold incompatible roles for the
   same result.
3. Split on independent event/time/geographic units before fitting. Do not let
   adjacent pixels, steps, reports, or records from the same event cross the
   split.
4. Record source lineage: derived products that share inputs, calibration, or
   processing with the model are not automatically independent validation.
5. Report performance by relevant observation regime and uncertainty stratum;
   aggregate scores alone are insufficient.
6. Hold the final independent evaluation set and its preprocessing policy fixed
   before model tuning. ML additionally follows the governance conditions in
   [Rasp et al.](research_corpus/governance/2020_rasp_weatherbench_evaluation.md).
7. State whether the result is retrospective, as-of operational, or a paired
   comparison. Final/revised source products must not silently stand in for the
   data available at an operational timestamp.
8. Pre-specify the claimed result, baseline, weighting, interval method,
   tolerance, and no-release/fallback action. A useful score without those
   choices is diagnostic evidence, not an acceptance result.

## Peril-level pre-specification

| Peril | Split unit to pre-specify | Independent-validation question | Mandatory strata / caveat |
|---|---|---|---|
| Tropical cyclone | Complete storms and time/basin blocks | Does a declared hazard-footprint baseline agree with independent wind evidence? | Agency/track lineage, basin, era, intensity, land/ocean context; [evidence](research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md) |
| Hail | Storm/event, season, and radar/observation region | Is the declared hail quantity consistent with a source not used for fit? | Size threshold, radar coverage/geometry, report density, observing regime; [evidence](research_corpus/hail/2020_allen_understanding-hail-earth-system.md) |
| Flood | Hydrologic events, catchments, and time blocks | Does the declared discharge/extent/depth output match a distinct observed endpoint? | Riverine/pluvial driver, catchment regulation, cloud/clear-view condition, product lineage; [evidence](research_corpus/flood/2026_theonlymuffinbot_flood-options.md) |
| Wildfire | Fire events, years, regions, and biomes | Does a footprint/activity baseline match a separate observed product? | Biome, fire size, observation fraction, sensor/product collection, segmentation rule; [evidence](research_corpus/wildfire/2018_giglio_modis-mcd64a1-burned-area.md) |
| Drought | Time blocks, regions, and accumulation windows | Does a declared drought indicator/episode agree with an independent endpoint? | Drought type, window, climate regime, input lineage, station/satellite support; [evidence](research_corpus/drought/2016_wmo_handbook_drought-indicators.md) |
| Coastal inundation | Events, stations/AOIs, and time blocks | Does the stated water-level/inundation output agree with a distinct station or map endpoint? | Datum, station/source lineage, tide/surge/wave component, map semantics and acquisition time; [evidence](research_corpus/coastal/2023_haigh_gesla-v3.md) |

## Required peril-package decision fields

A pilot-specific decision must name the target, split unit, source roles and
lineage evidence, preprocessing lock, primary/secondary metrics, strata,
tolerance, uncertainty reporting, and fallback if validation is inadequate.
It must additionally state event/area/time weighting; confidence-interval or
block-bootstrap method and resampling unit; calibration versus discrimination
criteria; coverage/abstention policy; multiplicity/model-selection lock;
retrospective versus as-of operational policy; and the no-release action. It
must identify why the final evaluation source is independent or document a
weaker diagnostic-only claim. Use the controlled template in
[PILOT_DECISION_PACKAGE.md](PILOT_DECISION_PACKAGE.md).
