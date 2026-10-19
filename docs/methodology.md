# Methodology status and decision framework (v0.2.0)

## Status

No peril-generation methodology is accepted in v0.2.0. This document records
the common constraints and cited decision paths that must be satisfied before a
method is adopted. It deliberately does not prescribe a grid, data product,
event definition, dependence distribution, or ML model.

## Locked engineering and scope constraints

- Hazard-only output; no exposure, vulnerability, MDR, financial loss, or
  treaty calculation.
- Public/open primary inputs only, with product-level access/terms provenance.
- Sparse event payloads: aligned `(rows, cols, vals)` only; no dense global
  event cubes.
- Grid and physical constants live only in `scripts/_config.py` after an
  accepted grid decision.
- Earthquake, tsunami, and volcanic eruption are out of scope.
- Physics/statistics baselines precede ML; ML requires baseline comparison,
  OOS evaluation, tolerance, OOD detection, and fallback.

## Shared methodological evidence

| Topic | Cited evidence | Implication for a future decision |
|---|---|---|
| Common physical context | [Hersbach et al. (2020)](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md) | Specify reanalysis collection, variables, final/preliminary policy, and independent-validation boundary before use |
| Land-state context | [Muñoz-Sabater et al. (2021)](research_corpus/shared/2021_munoz_sabater_era5_land.md) | Treat ERA5-Land as an ERA5-forced land refinement/diagnostic candidate, never an independent ERA5 validation source |
| Cross-reanalysis sensitivity | [Gelaro et al. (2017)](research_corpus/shared/2017_gelaro_merra2.md), [JMA (2025)](research_corpus/shared/2025_jma_jra3q.md) | Compare role-specific source families and terms; agreement is robustness evidence, not universal truth |
| Cross-peril conditioning | [Zscheischler et al. (2020)](research_corpus/shared/2020_zscheischler_compound_event_typology.md) | Define a neutral ClimateState contract before selecting a dependence model |
| Correlation versus causation | [Runge et al. (2019)](research_corpus/shared/2019_runge_causal-discovery-earth-system.md) | Pre-register physical hypotheses, lags, confounders, and blocked validation; correlation is descriptive unless stronger assumptions/evidence are met |
| Spatial/tail dependence | [Huser & Wadsworth (2022)](research_corpus/shared/2022_huser_wadsworth_spatial-extremes.md) | Treat event-footprint/tail behavior separately from ordinary correlation; defer model selection to supported regional questions |
| Significance and preprocessing | [Furtado et al. (2026)](research_corpus/shared/2026_furtado_compound-event-statistical-significance.md) | Control trend/seasonal preprocessing, autocorrelation, multiplicity, nonstationarity, and effective sample size before interpreting associations |
| Modular event architecture | [Aznar-Siguan & Bresch (2019)](research_corpus/shared/2019_aznar_siguan_climada_architecture.md) | Use event/provenance modularity while excluding the cited platform's exposure/loss components |
| ML evaluation governance | [Rasp et al. (2020)](research_corpus/governance/2020_rasp_weatherbench_evaluation.md) | Pre-specify baselines and evaluation; do not borrow weather-benchmark metrics as universal peril validation |
| Reproducible contemporary ML comparison | [Rasp et al. (2024)](research_corpus/governance/2024_rasp_weatherbench2_evaluation.md) | Freeze data/configuration/baseline/score definitions; retain peril-specific lineage controls |
| Climate-consistent catalog provenance | [Stalhandske et al. (2024)](research_corpus/shared/2024_stalhandske_multihazard_climate_consistency.md) | Track shared conditioning and diagnose co-occurrence without selecting a dependence distribution or importing exposure/loss work |

## Global Foundation before regional/peril models

Accepted GF0 establishes this all-peril sequence. GF1/GF2 governance is
accepted by Decisions 0007/0008, GF3 descriptive governance is accepted by
Decision 0005, GF4-A is an accepted synthetic/no-primary-data rehearsal whose
[control record has passed](GF4_A_SYNTHETIC_REHEARSAL.md), and
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts the
[GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md) as a research
design with a hard pre-execution hold. Its candidate sources are H01-scoped
design roles only, not global product selection. The owner accepted the exact
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) on 2026-10-04 and it is
being executed in stages (A and B complete, C in progress, D held); the
manifest's analysis run, any later controlled study, and independent review
precede the deferred GF5 evidence handoff:

    shared physical-context and variable semantics
      -> comparative reanalysis/source-role evidence
      -> descriptive conditional dependence research
      -> regionalization and regional response baselines
      -> regional/peril-specific hazard models
      -> later generative multi-peril dependence/UQ

The early global layer is a research-only foundation, not a universal
correlation matrix or a multi-peril generator. It must distinguish:

- shared climate drivers from direct cross-peril coupling;
- within-peril spatial/event dependence from cross-region concurrence;
- serial/event clustering from IID frequency assumptions; and
- changing marginal extremes from changing dependence.

The default is conditional independence after documented shared context. A
residual cross-peril edge requires a named physical mechanism, support
alignment, source-lineage review, blocked stability/tail evidence, and
uncertainty treatment. Global context is then regionalized through a versioned
crosswalk and partial pooling, rather than a forced worldwide response
coefficient.

See the accepted [Global Foundation plan](GLOBAL_FOUNDATION_PLAN.md),
[variable ontology](GLOBAL_VARIABLE_ONTOLOGY.md),
[reanalysis selection protocol](REANALYSIS_SELECTION_PROTOCOL.md),
[dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md), and
[regionalization framework](REGIONALIZATION_FRAMEWORK.md), together with the
[all-peril dependency map](PERIL_DEPENDENCY_MAP.md). None selects a source,
grid, cache, or peril model.

## Peril decision paths — no methods selected

| Peril | Required first methodological decision | Evidence cards |
|---|---|---|
| Tropical cyclone | Hazard output and physics/statistics baseline/validation boundary before ML | [Options](research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md), [parametric footprint family](research_corpus/tc/2018_tan_global-parametric-wind-hazard.md), [NBS validation lead](research_corpus/tc/2022_saha_nbs-v2-tc-winds.md), [physics comparator](research_corpus/tc/2023_lin_physics-based-downscaling.md), [ML frontier](research_corpus/tc/2024_jing_tc-gen.md) |
| Severe convection/hail | Target quantity/threshold and observation roles; do not conflate retrieval families | [Review](research_corpus/hail/2020_allen_understanding-hail-earth-system.md), [global VLH](research_corpus/hail/2026_battaglioli_global-very-large-hail.md), [NASA climatology](research_corpus/hail/2026_nasa_passive-microwave-hail-climatology.md) |
| Flood | Riverine/pluvial scope and target variable; extent, depth, and driver must remain distinct | [Options](research_corpus/flood/2026_theonlymuffinbot_flood-options.md), [GFM v4](research_corpus/flood/2024_copernicus_global-flood-monitoring.md), [depth comparator](research_corpus/flood/2024_betterle_satellite-flood-depth.md) |
| Wildfire | Burned-area target, event segmentation, independent reference, and hindcast/operations boundary | [MCD64A1](research_corpus/wildfire/2018_giglio_modis-mcd64a1-burned-area.md), [VIIRS burned area](research_corpus/wildfire/2024_giglio_viirs-vnp64a1-v002-burned-area.md), [GEFF seasonal](research_corpus/wildfire/2024_di-giuseppe_global-seasonal-fire-danger.md) |
| Drought | Hazard class, accumulation window, source revisions, and indicator/input roles | [WMO/GWP](research_corpus/drought/2016_wmo_handbook_drought-indicators.md), [composite evidence](research_corpus/drought/2024_bergaoui_operational-composite-drought-indicator.md), [ERA5-Drought ensemble](research_corpus/drought/2026_ecmwf_era5-drought-ensemble-indices.md) |
| Coastal inundation | Included physical components, observed endpoint, datum, and extreme-value comparison boundary | [IPCC AR6 context](research_corpus/coastal/2021_ipcc_ar6_wgi_ch09_sea-level.md), [regional-frequency comparator](research_corpus/coastal/2024_collings_global-regional-frequency-analysis.md), [GTSM-ERA5-E](research_corpus/coastal/2025_aleksandrova_gtsm-era5-e.md) |

## Decision sequence for an approved pilot

1. Apply the accepted Global Foundation charter after the Phase 1 evidence
   gate; TC's D1 is a retained peril-local branch, not a global prerequisite.
2. Apply the accepted source-agnostic, all-peril variable ontology, comparative
   source-role governance, and dependence/regionalization protocol before
   resuming the pilot endpoint; this does not select a source, terms outcome,
   or data request.
3. Run the design-accepted H01 package only as the owner-accepted (2026-10-04)
   execution manifest allows: Stage A (code, lock, configuration digest) and
   Stage B (three assets, ledger `1.0.0`) are complete, Stage C (dynamic data,
   owner-run downloads) is in progress, and Stage D (the analysis run) is held
   until the Stage C gate and the owner's go-ahead. Any later evidence may
   inform a review of the all-peril Global Context Contract. Design acceptance
   authorizes no grid, schema, pipeline, GF5, or peril work, and no H01
   analysis or result exists.
4. Record each later peril-local intent and one-sentence hazard output, spatial/temporal support,
   exclusions, historical period, and conditioning/stationarity boundary.
5. Approve the minimum provenance/support contract, exact source roles,
   validation/UQ/baseline design, then grid/schema/manifest decisions as one
   compatible peril-local package before Stage-01 code or download automation.

See [Decision 0001](decisions/0001-phase-1-evidence-gate.md), the
[Phase 1 synthesis](PHASE_1_SYNTHESIS.md), and the
[research protocol](RESEARCH_PROTOCOL.md) for the governing evidence gate.
