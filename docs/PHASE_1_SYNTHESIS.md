# Phase 1 initial evidence synthesis

Status: evidence gate and TC pilot intent accepted; D2--D7 proposal gated
Date: 2026-08-09
AI contributor: theonlymuffinbot

This synthesis consolidates the first corpus pass. It is an evidence and
decision-readiness artifact, not a methodology selection or authorization to
retrieve data.

## Coverage achieved

The corpus now has first cards for tropical cyclone, severe convection/hail,
flood, wildfire, drought, coastal inundation, shared reanalysis/dependence, and
ML governance. `docs/literature_review.md` indexes every card; the controlled
data register links each research lead or screen-out finding to its evidence.

## Cross-cutting findings

1. **Shared context is a candidate, not truth.** ERA5 has a strong public
   scientific and operational basis for common physical context, but resolution,
   observing-system changes, final/preliminary status, and retrieval terms need
   a versioned data decision. It cannot be independent validation for a model
   fitted with it.
2. **Dependence must remain contract-first.** Compound-event evidence supports
   recording conditioning and co-occurrence assumptions, not choosing a global
   dependence distribution before peril-specific evidence exists.
3. **Observation products need role separation.** Radar/report, satellite,
   reanalysis, gauge, and map products often share information or processing
   lineage. Every pilot must declare input, calibration, validation, and
   diagnostic roles before results are evaluated.
4. **Public display is not sufficient.** ESWD and the Global Flood Database are
   screened out pending compatible terms. Other products remain research leads
   until their exact product release, terms, endpoint, attribution, and
   retrieval manifest are checked in a pilot-specific data decision.
5. **Hazard endpoints differ.** Hail proxy/threshold, flood variable,
   burned-area/event segmentation, drought type/window, and coastal component
   scope must be selected explicitly. None is interchangeable with loss.

## Peril decision queue

| Peril | Decision required before a stage | Important evidence boundary |
|---|---|---|
| Tropical cyclone | Hazard output, track/intensity input status, baseline, independent wind validation | Track data and reanalysis do not define a wind-hazard method by themselves |
| Hail | Target quantity/threshold and regional observation roles | MESH and reports are not global or automatically independent |
| Flood | Riverine/pluvial scope, target variable, and hydrology/precipitation roles | Global Flood Database is not currently eligible under its stated terms |
| Wildfire | Burned-area target, segmentation, fire-weather feature role, independent reference | Burned area, active fire, and fire danger are distinct quantities |
| Drought | Hazard class, accumulation windows, and input/indicator status | An indicator is not a universal drought definition |
| Coastal | Component scope (surge, tide, sea level, inundation) and validation approach | Water-level observations do not themselves define inundation footprints |

## Required owner decisions

1. [Decision 0001](decisions/0001-phase-1-evidence-gate.md) was accepted on
   2026-08-10.
2. [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md)
   accepted a global retrospective TC local-wind design intent; select its D2
   support boundary in the [proposed package](decisions/0003-tc-wind-pilot-package-readiness.md).
3. Approve a minimum provenance/support contract before product-specific data
   decisions, then resolve product-level terms/access and source roles.
4. Draft validation/UQ and baseline plans together, then approve the compatible
   grid, schema, manifest, and method package before any fitting or download.
5. Use [the decision register](DECISION_REGISTER.md) and
   [pilot package](PILOT_DECISION_PACKAGE.md) as the authoritative sequence.

## Recommended next bounded work

The [pilot-peril comparison memo](PILOT_PERIL_COMPARISON.md) is complete. It
scores only evidence completeness, public-data eligibility, independent
validation availability, scope clarity, and implementation boundedness. It does
not score scientific merit or select a pilot.
