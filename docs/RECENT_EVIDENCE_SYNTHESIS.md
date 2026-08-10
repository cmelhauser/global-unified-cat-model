# Recent evidence and state-of-the-art synthesis

Status: complete second evidence pass plus targeted TC-pilot addition;
GF1/GF2/GF3 governance accepted; H01 research design accepted with a hard
pre-execution hold; no method or global data product selected
As of: 2026-08-10
AI contributor: theonlymuffinbot

## Purpose and boundary

This is a dated update to the initial [Phase 1 synthesis](PHASE_1_SYNTHESIS.md).
It incorporates decision-relevant 2023--2026 research and current official
product documentation into the evidence base. `State of the art` here means
methods and products that must be considered in a future comparison; it does
**not** mean that GUCM-H has adopted, downloaded, or validated them.

All linked cards retain the project constraints: hazard-only scope, public-data
review, sparse events, explicit source lineage, and physics/statistics before
ML. Product access shown in a catalogue is not an implementation licence.
The documented search cutoff and retained gaps are in
[EVIDENCE_SEARCH_MANIFEST.md](EVIDENCE_SEARCH_MANIFEST.md).

## Evidence added and its controlled implication

| Area | New evidence | State-of-the-art implication for GUCM-H | Still required before any use |
|---|---|---|---|
| Shared governance | [Climate-consistent construction](research_corpus/shared/2024_stalhandske_multihazard_climate_consistency.md); [WeatherBench 2](research_corpus/governance/2024_rasp_weatherbench2_evaluation.md) | Keep common conditioning and ML-comparison configuration fully versioned; diagnose shared-driver co-occurrence rather than aggregate independently generated catalogs without provenance | A ClimateState/dependence decision; a peril-specific baseline, OOS tolerance, OOD rule, and fallback |
| Global foundation | [ERA5-Land](research_corpus/shared/2021_munoz_sabater_era5_land.md); [MERRA-2](research_corpus/shared/2017_gelaro_merra2.md); [JRA-3Q](research_corpus/shared/2025_jma_jra3q.md); [IMERG transition](research_corpus/shared/2026_nasa_imerg-v08-transition.md); [causal discovery](research_corpus/shared/2019_runge_causal-discovery-earth-system.md); [spatial extremes](research_corpus/shared/2022_huser_wadsworth_spatial-extremes.md); [field significance](research_corpus/shared/2016_wilks_field-significance-fdr.md); [IPCC regional information](research_corpus/shared/2021_ipcc_ar6_wgi_atlas-regional-information.md) | Use a layered source-role design, explicit source-vintage/lineage register, and hypothesis-led blocked descriptive atlas; do not select a universal reanalysis, correlation matrix, or copula | GF1/GF2/GF3 governance and the H01 design are accepted; any H01 execution still needs a completed, explicitly owner-approved execution manifest |
| Shared observational anchors | [OISST v2.1](research_corpus/shared/2026_noaa_oisst-v21.md); [ESA CCI Soil Moisture v09.2](research_corpus/shared/2026_esa_cci-soil-moisture-v092.md); [NASA SMAP SPL3SMP v9](research_corpus/shared/2026_nasa_smap-spl3smp-v09.md) | Treat SST and surface-soil-moisture products as role-specific diagnostic/sensitivity leads; retain their native support, terms, and source/transform lineage | GF2 governance requires terms, collection/version, pairwise-independence, and role decisions in the exact study package; no lead is accepted |
| Tropical cyclone | [Physics-based downscaling](research_corpus/tc/2023_lin_physics-based-downscaling.md); [TC-GEN](research_corpus/tc/2024_jing_tc-gen.md); [parametric global reconstruction](research_corpus/tc/2018_tan_global-parametric-wind-hazard.md); [NBS v2](research_corpus/tc/2022_saha_nbs-v2-tc-winds.md); [CYGNSS](research_corpus/tc/2024_nasa_cygnss-l2-ocean-winds.md); [ASCAT](research_corpus/tc/2018_eumetsat_ascat-coastal-winds.md) | A current physics-based global comparator and a parametric historical-footprint family exist; NBS/CYGNSS/ASCAT create conditional open-ocean validation paths, not all-surface proof, while ML remains later | Support/footprint decision, exact baseline/radius strategy, terms/lineage audit, complete storm/basin holdouts, and ML gate |
| Hail | [Global very-large-hail reconstruction](research_corpus/hail/2026_battaglioli_global-very-large-hail.md); [NASA passive-microwave climatology](research_corpus/hail/2026_nasa_passive-microwave-hail-climatology.md) | Global evidence improves comparison coverage, but very-large-hail probability, radar MESH, satellite retrievals, reports, and footprints remain different targets | Target/threshold and region-specific observation-role decision; transfer and mission-aware validation |
| Flood | [CEMS GFM v4](research_corpus/flood/2024_copernicus_global-flood-monitoring.md); [terrain-constrained depth inference](research_corpus/flood/2024_betterle_satellite-flood-depth.md) | Current SAR extent products and transparent terrain-constrained depth methods are valuable comparators, but neither establishes flood cause or turns extent into independent depth truth | Product terms/lineage audit, riverine/pluvial/compound boundary, vertical datum, and independent depth/extent split |
| Wildfire | [GEFF seasonal ensemble](research_corpus/wildfire/2024_di-giuseppe_global-seasonal-fire-danger.md); [VIIRS burned area](research_corpus/wildfire/2024_giglio_viirs-vnp64a1-v002-burned-area.md) | Ensemble fire danger and a newer burned-area sensor enable uncertainty and continuity comparisons; weather danger is not burned area and cross-sensor agreement is not automatically independent | Target/segmentation and source-lineage decision; hindcast-to-operations split and frozen collection policy |
| Drought | [Composite-indicator evidence](research_corpus/drought/2024_bergaoui_operational-composite-drought-indicator.md); [ERA5-Land governance](research_corpus/drought/2024_ecmwf_era5-land-drought-input-governance.md); [ERA5-Drought ensemble](research_corpus/drought/2026_ecmwf_era5-drought-ensemble-indices.md) | Preserve component states and compare transparent baselines; current ensemble products make revision/as-of dates and uncertainty reporting first-class | Drought type/window and component architecture; final-versus-NRT policy, dependence map, and independent validation route |
| Coastal | [Global regional-frequency analysis](research_corpus/coastal/2024_collings_global-regional-frequency-analysis.md); [GTSM-ERA5-E](research_corpus/coastal/2025_aleksandrova_gtsm-era5-e.md) | Pooled extreme-value and longer tide/surge records are comparison baselines, not defaults; still-water level is not wave/runup or inundation | Component target, licence/provenance review, station/event splits, datum treatment, and local-process sensitivity |

## Decision gates reinforced

1. **Target before technique.** Every latest product is tied to a specific
   observed quantity. No product may redefine a peril endpoint by convenience.
2. **Lineage before independence.** New satellite, reanalysis, and derived
   index products can share algorithms, source observations, or forcing. A
   source-dependence map is required before calling a result independent.
3. **Operational state before score.** Revisions, latency, collection changes,
   and hindcast-to-operations discontinuities require frozen version and
   as-of-date policies; retrospective final data cannot silently stand in for
   what would have been available operationally.
4. **Physics/statistics before ML.** The ML frontier is retained as a
   controlled comparator only. It needs a declared non-ML baseline, untouched
   final evaluation, tolerance, OOD detector, and fallback.
5. **Uncertainty at native support.** Mission sampling, SAR observability,
   reanalysis ensembles, datums, sensor lineage, and regional transfer are
   structural uncertainties. They must be reported rather than erased through
   resampling or pooling.

## Current decision status

[Decision 0001](decisions/0001-phase-1-evidence-gate.md) and
[Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md)
are accepted. The retained TC D2--D7 proposal is
[Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md), now paused
by accepted [Global Foundation re-sequencing](decisions/0004-global-foundation-resequencing.md).
No new evidence changes the current status: **no peril is implementation-ready
until the all-peril Global Foundation handoff and a compatible D2--D7 package
are accepted.** GF1/GF2/GF3 governance is accepted through Decisions 0007,
0008, and 0005; Decision 0006 permits only synthetic/no-primary-data GF4-A
controls; and [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts the [H01](GF4_DP_01_REVIEW_PACKAGE.md) research design with a hard
pre-execution hold. Its candidate sources have H01-scoped design roles only,
not global product selection. Until its separate
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) is complete and
explicitly owner-approved, no terms, credentials, requests, retrieval, cache,
analysis/results, GF5, grid/schema/pipeline, or D2--D7 work is authorized. Use
the [peril dependency map](PERIL_DEPENDENCY_MAP.md) to retain endpoint and
validation boundaries.
