# Phase 1 initial evidence synthesis

Status: evidence gate, TC-local intent, all-peril GF0/GF1/GF2/GF3, and
synthetic GF4-A accepted; its [control record](GF4_A_SYNTHETIC_REHEARSAL.md)
passed; H01 research design accepted with a hard pre-execution hold; deferred
GF5 pauses all regional/peril D2--D7 packages
Evidence date: 2026-08-09
Status refreshed: 2026-08-11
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
   accepted a global retrospective TC local-wind design intent; it remains
   retained, but its D2 support choice is paused.
3. [Decision 0004](decisions/0004-global-foundation-resequencing.md) is
   accepted: shared variables, source roles, dependence research, and
   regionalization precede all regional/peril pilot design.
4. [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md)
   accepts descriptive GF3 governance; [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md)
   accepts only a synthetic/no-primary-data rehearsal whose
   [control record has passed](GF4_A_SYNTHETIC_REHEARSAL.md); and [Decisions 0007](decisions/0007-gf1-global-variable-governance.md)
   and [0008](decisions/0008-gf2-global-source-role-governance.md) accept GF1/GF2
   governance only. None selects data or advances a peril package.
5. [Decision 0009](decisions/0009-gf4dp01-package-preparation-authorization.md)
   authorized preparation of the [H01 review package](GF4_DP_01_REVIEW_PACKAGE.md),
   and [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
   accepts its research design with a hard pre-execution hold. As of 2026-08-11, complete and
   explicitly owner-approve its separate
   [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) before any study may
   be considered for execution (the owner accepted it on 2026-10-04; see the manifest for the staged state). Apart from the owner-only Earthdata
   account/terms review permitted by Decision 0011, no provider terms,
   credentials, requests, retrieval, cache, analysis/results, global
   source/product selection, GF5, grid/schema/pipeline, or peril D2--D7
   decision is authorized by design acceptance.
6. Use [the decision register](DECISION_REGISTER.md),
   [Global Foundation plan](GLOBAL_FOUNDATION_PLAN.md), and
   [pilot package](PILOT_DECISION_PACKAGE.md) as the authoritative sequence.

## Completed follow-on work

As of 2026-08-11, the current bounded task was item 5 above: complete and owner-approve the H01
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md). Update 2026-10-18: the manifest was
accepted on 2026-10-04; see it for the current stage state.

The [pilot-peril comparison memo](PILOT_PERIL_COMPARISON.md) is complete. It
scores only evidence completeness, public-data eligibility, independent
validation availability, scope clarity, and implementation boundedness. It does
not score scientific merit or select a pilot.
