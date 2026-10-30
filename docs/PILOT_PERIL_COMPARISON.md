# Pilot-peril evidence-readiness comparison

Status: decision support complete — TC selected for one D1 branch only;
GF0/GF1/GF2/GF3 governance accepted for all perils; no implementation approved
Evidence date: 2026-08-09; D1 outcome recorded: 2026-08-10
Next owner gate (as of 2026-08-10): complete and explicitly approve the separate H01 execution
manifest; then any later controlled-study evidence and GF5; every regional/
peril D2 is paused
Update 2026-10-18: the manifest was accepted 2026-10-04; the current gate is the
Stage C gate, then the owner's Stage D go-ahead (see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md))
AI contributor: theonlymuffinbot

## Purpose and scoring rule

This memo compares the **readiness of the evidence package**, not scientific
importance, expected model skill, commercial value, or eventual priority. A
`ready` result means the initial corpus contains a plausible path to the next
decision; it does not approve a dataset, a method, or an implementation.

| Criterion | Ready means | Blocking condition |
|---|---|---|
| Hazard scope | A hazard-only output can be written in one sentence | Output conflates hazard with exposure, loss, or unrelated perils |
| Evidence | At least one open method/context source and a documented uncertainty boundary | Unsupported method assertion |
| Data eligibility | A public-data lead is identified and no known incompatible terms are relied on | Required source is screened out or terms are unknown for the minimum path |
| Validation | A distinct validation candidate and leakage concern are identified | Same lineage silently used for fit and claimed independent validation |
| Vertical-slice bound | A small historical baseline can be specified without grid/schema decisions | The first stage necessarily commits unapproved shared contracts |
| Bounded pilot intent | Endpoint family, domain, time mode, and physical exclusions can be stated before data selection | A peril name silently implies a global, operational, or broader hazard claim |

## Initial comparison

| Peril | Evidence and scope readiness | Data/validation readiness | Current gate | Basis |
|---|---|---|---|---|
| Tropical cyclone | Initial scope/options and shared reanalysis context documented | Track data lead documented; a gridded wind-footprint claim still needs an independent wind-validation route | **Conditional** | [TC options](research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md) |
| Severe convection/hail | Strong hazard-definition and observation-limit evidence | Regional products exist; global VLH, MESH, reports, and satellite climatology remain distinct targets | **Conditional** | [Hail review](research_corpus/hail/2020_allen_understanding-hail-earth-system.md) |
| Flood | Scope options documented | Several leads exist, but target variable and lineage controls unresolved; Global Flood Database screened out | **Not ready** | [Flood options](research_corpus/flood/2026_theonlymuffinbot_flood-options.md) |
| Wildfire | Target/feature distinction documented | Multiple global leads; a rights-cleared independent perimeter/reference route and source-lineage map are unresolved | **Conditional** | [MCD64A1](research_corpus/wildfire/2018_giglio_modis-mcd64a1-burned-area.md) |
| Drought | Indicator and hazard-class options documented | Public leads exist, but drought type/window, source-dependence map, and independent endpoint are unresolved | **Conditional** | [WMO/GWP handbook](research_corpus/drought/2016_wmo_handbook_drought-indicators.md) |
| Coastal inundation | Physical component boundaries documented | Quantitative leads principally support still water level; a separate licensed, datum-consistent inundation route is unresolved | **Conditional** | [IPCC sea-level context](research_corpus/coastal/2021_ipcc_ar6_wgi_ch09_sea-level.md) |

## Interpretation

No peril is implementation-ready under the project gates. Tropical cyclone,
hail, wildfire, drought, and coastal inundation have an initial conditional
path; flood has a more immediate target-variable and data-eligibility gap.
On 2026-08-10 the owner selected tropical cyclone for D1 design only; this
does not alter its conditional status or accept data, a method, validation, or
implementation.

## Owner decision record

The owner selected path 1 for tropical cyclone on 2026-08-10. The retained
TC proposal is [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md),
but it is paused by accepted
[Global Foundation re-sequencing](decisions/0004-global-foundation-resequencing.md).
The historical options remain as a record of what the comparison supported:

1. Name a pilot peril from the conditional set and authorize a pilot-specific
   hazard-output, data, and validation decision draft.
2. Direct a second evidence pass for one or more gaps before pilot selection.
3. Revise the project scope or the selection criteria.

Before returning to any proposed pilot data/method/validation decision, the
accepted GF1/GF2/GF3 governance, H01's design acceptance under
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md), any later
completed and explicitly owner-approved
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md), controlled-study
evidence, and GF5 must establish shared global variables, source-role controls,
dependence controls, and regionalization for all perils. The H01 design has a
hard pre-execution hold: candidate sources are H01-scoped design roles only,
not global product selection, and no terms, credentials, requests, retrieval,
cache, analysis/results, grid, schema, pipeline, GF5, or D2--D7 work is
authorized.
After that handoff, each D2--D7 package must still be accepted before any data
retrieval automation, shared-grid choice, schema, or Stage-01 implementation
begins.
