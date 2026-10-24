# Literature review (living index)

Phase 1 populates this index and `docs/research_corpus/`. It summarizes and
links evidence cards; it is not a substitute for them. No proposed method enters
`docs/methodology.md` until its citation record and decision status are clear.
[Decision 0007](decisions/0007-gf1-global-variable-governance.md) and
[Decision 0008](decisions/0008-gf2-global-source-role-governance.md) accept
governance only: evidence cards and products remain unselected unless a later,
source-specific decision says otherwise. [Decision 0009](decisions/0009-gf4dp01-package-preparation-authorization.md)
authorized preparation of the H01 package, and [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts its research design under a hard pre-execution hold. Only NOAA OISST
v2.1, ERA5 monthly pressure levels, and MERRA-2 `M2IMNPASM_5.12.4` have
H01-scoped candidate design roles; none is a globally selected or accepted
source. The owner must approve the [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
before terms, credentials, access, requests, checksums, retention, or retrieval,
apart from the owner-only Earthdata account/terms review permitted by
[Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md);
the design acceptance does not authorize analysis or scientific results.
Legacy decision identifiers retained by evidence cards are shorthand only; see
[PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) for the canonical all-peril
mapping and boundaries. A future per-peril implementation requires the accepted
GF5 Global Context contract, its own local intent, and compatible D2--D7
decisions; this index selects no data or method.

Update 2026-10-22 (the paragraph above is as of 2026-08-10): the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).

## Shared architecture, conditioning, and governance

| Evidence card | Citation | GUCM-H use | Status |
|---|---|---|---|
| [ERA5 global reanalysis](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md) | Hersbach et al. (2020), [doi:10.1002/qj.3803](https://doi.org/10.1002/qj.3803) | Candidate shared conditioning/cache input | Unselected globally; only the distinct ERA5 monthly pressure-level collection has an H01-scoped design role, execution-held by Decision 0010 |
| [MERRA-2 global reanalysis](research_corpus/shared/2017_gelaro_merra2.md) | Gelaro et al. (2017), [doi:10.1175/JCLI-D-16-0758.1](https://doi.org/10.1175/JCLI-D-16-0758.1) | Cross-reanalysis structural-sensitivity option | Unselected globally; only `M2IMNPASM_5.12.4` has an H01-scoped design role, execution-held by Decision 0010 |
| [ERA5-Land land-surface reanalysis](research_corpus/shared/2021_munoz_sabater_era5_land.md) | Muñoz-Sabater et al. (2021), [doi:10.5194/essd-13-4349-2021](https://doi.org/10.5194/essd-13-4349-2021) | ERA5-forced land diagnostic/refinement option | Unselected; GF2 governance accepted (Decision 0008), source-role/terms decision pending |
| [JRA-3Q global reanalysis](research_corpus/shared/2025_jma_jra3q.md) | Kosaka et al. (2024), [doi:10.2151/jmsj.2024-004](https://doi.org/10.2151/jmsj.2024-004); JMA (2025) | Long-record sensitivity option | Unselected; GF2 governance accepted (Decision 0008), terms/intended-use decision pending |
| [NOAA OISST v2.1](research_corpus/shared/2026_noaa_oisst-v21.md) | Huang et al. (2020), [doi:10.25921/RE9P-PT57](https://doi.org/10.25921/RE9P-PT57) | SST observational-anchor or diagnostic/sensitivity option | Unselected globally; H01-scoped monthly-context design candidate only, execution-held by Decision 0010 |
| [ESA CCI Soil Moisture v09.2](research_corpus/shared/2026_esa_cci-soil-moisture-v092.md) | ESA CCI (2026); Gruber et al. (2019), [doi:10.5194/essd-11-717-2019](https://doi.org/10.5194/essd-11-717-2019) | Long-record land-state diagnostic/sensitivity option | Unselected; GF2 governance accepted (Decision 0008), terms/lineage decision pending |
| [NASA SMAP SPL3SMP v9](research_corpus/shared/2026_nasa_smap-spl3smp-v09.md) | O'Neill et al. (2023), [doi:10.5067/4XXOGX0OOW1S](https://doi.org/10.5067/4XXOGX0OOW1S) | Recent satellite land-state diagnostic/sensitivity option | Unselected; GF2 governance accepted (Decision 0008), terms/lineage decision pending |
| [Compound-event typology](research_corpus/shared/2020_zscheischler_compound_event_typology.md) | Zscheischler et al. (2020), [doi:10.1038/s43017-020-0060-z](https://doi.org/10.1038/s43017-020-0060-z) | ClimateState/dependence-contract scope | Candidate; decision required |
| [Causal discovery in Earth-system time series](research_corpus/shared/2019_runge_causal-discovery-earth-system.md) | Runge et al. (2019), [doi:10.1038/s41467-019-10105-3](https://doi.org/10.1038/s41467-019-10105-3) | Correlation/causation and blocked-hypothesis safeguards | Unselected evidence; GF3 governance accepted by Decision 0005 |
| [Spatial extremes and tail dependence](research_corpus/shared/2022_huser_wadsworth_spatial-extremes.md) | Huser & Wadsworth (2022), [doi:10.1002/wics.1537](https://doi.org/10.1002/wics.1537) | Regional event-footprint/tail-dependence alternatives | Unselected evidence; GF3 governance accepted by Decision 0005 |
| [Compound-event preprocessing and statistical significance](research_corpus/shared/2026_furtado_compound-event-statistical-significance.md) | Furtado et al. (2026), [doi:10.1175/BAMS-D-24-0292.1](https://doi.org/10.1175/BAMS-D-24-0292.1) | Autocorrelation, trend, multiplicity, and nonstationarity safeguards | Unselected evidence; GF3 governance accepted by Decision 0005 |
| [Field significance and false-discovery-rate control](research_corpus/shared/2016_wilks_field-significance-fdr.md) | Wilks (2016), [doi:10.1175/BAMS-D-15-00267.1](https://doi.org/10.1175/BAMS-D-15-00267.1) | Pre-registered multiplicity/field-significance safeguards | Unselected evidence; GF3 governance accepted by Decision 0005 |
| [IPCC AR6 regional climate information](research_corpus/shared/2021_ipcc_ar6_wgi_atlas-regional-information.md) | Gutiérrez et al. (2021), [doi:10.1017/9781009157896.021](https://doi.org/10.1017/9781009157896.021) | Purpose-specific regional-information and crosswalk limits | Unselected evidence; GF3 governance accepted by Decision 0005 |
| [IMERG V08 transition and Final-run lineage](research_corpus/shared/2026_nasa_imerg-v08-transition.md) | NASA GPM (2026), [transition notice](https://gpm.nasa.gov/data/news/imerg-v08-transition-schedule) | IMERG version/cutoff, lineage, and non-independence audit | Unselected; GF2 governance accepted (Decision 0008), source-role decision pending |
| [CLIMADA architecture](research_corpus/shared/2019_aznar_siguan_climada_architecture.md) | Aznar-Siguan & Bresch (2019), [doi:10.5194/gmd-12-3085-2019](https://doi.org/10.5194/gmd-12-3085-2019) | Hazard-only modular architecture exemplar | Design reference only |
| [WeatherBench evaluation](research_corpus/governance/2020_rasp_weatherbench_evaluation.md) | Rasp et al. (2020), [doi:10.1029/2020MS002203](https://doi.org/10.1029/2020MS002203) | ML evaluation governance | Design reference only |
| [Climate-consistent multi-hazard construction](research_corpus/shared/2024_stalhandske_multihazard_climate_consistency.md) | Stalhandske et al. (2024), [doi:10.1038/s41598-024-55775-2](https://doi.org/10.1038/s41598-024-55775-2) | Shared-conditioning provenance and dependence diagnostics | Design reference only; hazard-only boundary |
| [WeatherBench 2 evaluation](research_corpus/governance/2024_rasp_weatherbench2_evaluation.md) | Rasp et al. (2024), [doi:10.1029/2023MS004019](https://doi.org/10.1029/2023MS004019) | Versioned ML-comparison governance | Design reference only |

## Peril evidence

Add one row per completed evidence card below. Each row must link the card,
state its purpose, and remain an **evidence candidate** until a decision record
is accepted. This label never grants a product data role; see the
[data-admission state machine](DATA_AVAILABILITY.md#data-admission-state-machine).

| Peril | Evidence card | Proposed use | Status |
|---|---|---|---|
| Tropical cyclone | [TC options](research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md) | Scope, input, baseline, and validation options | Candidate; decision required |
| Tropical cyclone | [ERA5 for TC](research_corpus/tc/2020_hersbach_era5-global-reanalysis.md) | Candidate conditioning input and limitations | Candidate; decision required |
| Tropical cyclone | [Physics-based downscaling](research_corpus/tc/2023_lin_physics-based-downscaling.md) | Physics/statistics comparator option | Candidate; baseline decision required |
| Tropical cyclone | [TC-GEN ML downscaling](research_corpus/tc/2024_jing_tc-gen.md) | State-of-the-art ML comparator architecture | Candidate; ML eligibility gate required |
| Tropical cyclone | [Environmental vertical-wind-shear review](research_corpus/tc/2024_rios-berrios_tc-environmental-vertical-wind-shear.md) | Lifecycle-aware TC physical-context and leakage boundaries | Unselected evidence; H01's execution-held context design does not select a TC source, method, or result |
| Tropical cyclone | [Global parametric wind reconstruction](research_corpus/tc/2018_tan_global-parametric-wind-hazard.md) | Global historical footprint baseline family and land/uncertainty limits | Candidate; baseline and validation decision required |
| Tropical cyclone | [NASA CYGNSS Level 2 ocean winds](research_corpus/tc/2024_nasa_cygnss-l2-ocean-winds.md) | Open-ocean independent footprint-validation candidate | Audited lead; terms/lineage decision required |
| Tropical cyclone | [NOAA NBS v2 blended sea winds](research_corpus/tc/2022_saha_nbs-v2-tc-winds.md) | Conditional global open-ocean field-validation candidate | Audited lead; terms/lineage decision required |
| Tropical cyclone | [MetOp-A ASCAT coastal winds](research_corpus/tc/2018_eumetsat_ascat-coastal-winds.md) | Direct-sensor open-ocean sensitivity reference | Audited lead; lineage/terms decision required |
| Severe convection/hail | [Hail earth-system review](research_corpus/hail/2020_allen_understanding-hail-earth-system.md) | Hazard-definition and observation-role options | Candidate; decision required |
| Severe convection/hail | [NOAA MRMS MESH](research_corpus/hail/2023_noaa_mrms-mesh.md) | U.S. regional calibration/evaluation candidate | Candidate; access review required |
| Severe convection/hail | [NOAA Storm Events](research_corpus/hail/2026_noaa_storm-events-hail.md) | U.S. report-based diagnostic candidate | Candidate; role split required |
| Severe convection/hail | [ESWD access screen](research_corpus/hail/2026_essl_eswd-access-screen.md) | European report source eligibility screen | Rejected pending compatible terms |
| Severe convection/hail | [Global very-large-hail reconstruction](research_corpus/hail/2026_battaglioli_global-very-large-hail.md) | Global target/transferability comparison evidence | Candidate; target distinction required |
| Severe convection/hail | [NASA passive-microwave climatology](research_corpus/hail/2026_nasa_passive-microwave-hail-climatology.md) | Mission-aware global climatological comparison | Candidate; product audit and role decision required |
| Flood | [Flood options](research_corpus/flood/2026_theonlymuffinbot_flood-options.md) | Hazard-variable, input, baseline, and validation options | Candidate; decision required |
| Flood | [Riverine/coastal flood-modeling review](research_corpus/flood/2023_jafarzadegan_riverine-coastal-flood-modeling.md) | Riverine/coastal process and endpoint/interface boundaries | Unselected evidence; H01's execution-held context design does not advance flood source, method, or result decisions |
| Flood | [CEMS GloFAS v5 reanalysis](research_corpus/flood/2026_ecmwf_glofas-v5-reanalysis.md) | Exact-version hydrological lineage and non-circular-validation evidence | Unselected; GF2 governance accepted (Decision 0008), source-role decision pending |
| Flood | [Global Flood Database](research_corpus/flood/2021_tellman_global-flood-database.md) | Event-footprint candidate and licence screen | Not eligible pending licence resolution |
| Flood | [Copernicus Global Flood Monitoring v4](research_corpus/flood/2024_copernicus_global-flood-monitoring.md) | Uncertainty-aware extent-validation candidate | Candidate; product audit and cause boundary required |
| Flood | [Terrain-constrained satellite depth inference](research_corpus/flood/2024_betterle_satellite-flood-depth.md) | Conditional depth/extent post-processing comparator | Candidate; datum and independent-depth validation required |
| Wildfire | [MODIS MCD64A1](research_corpus/wildfire/2018_giglio_modis-mcd64a1-burned-area.md) | Burned-area calibration/validation candidate | Candidate; product terms required |
| Wildfire | [ESA FireCCI](research_corpus/wildfire/2020_esa_firecci-burned-area.md) | Alternate burned-area/reference candidate | Candidate; product terms required |
| Wildfire | [ECMWF GEFF](research_corpus/wildfire/2021_ecmwf_geff-era5-fire-danger.md) | Weather-based fire-danger input candidate | Candidate; role decision required |
| Wildfire | [NASA FIRMS](research_corpus/wildfire/2026_nasa_firms-active-fire.md) | Activity/timing diagnostic candidate | Candidate; archive policy required |
| Wildfire | [GEFF seasonal fire danger](research_corpus/wildfire/2024_di-giuseppe_global-seasonal-fire-danger.md) | Ensemble and operational-baseline comparison | Candidate; hindcast/operations split required |
| Wildfire | [VIIRS VNP64A1 v002](research_corpus/wildfire/2024_giglio_viirs-vnp64a1-v002-burned-area.md) | Post-2012 burned-area sensitivity/benchmark | Candidate; product audit and lineage control required |
| Drought | [WMO/GWP indicator handbook](research_corpus/drought/2016_wmo_handbook_drought-indicators.md) | Drought-hazard definition options | Design evidence only |
| Drought | [SPEI](research_corpus/drought/2010_vicente-serrano_spei.md) | Multiscale index option | Candidate; indicator decision required |
| Drought | [CHIRPS](research_corpus/drought/2015_funk_chirps_precipitation.md) | Precipitation input/validation candidate | Candidate; v3 terms required |
| Drought | [Copernicus GDO](research_corpus/drought/2026_copernicus_gdo_indicator-service.md) | Indicator/diagnostic candidate | Candidate; product terms required |
| Drought | [Operational composite indicator](research_corpus/drought/2024_bergaoui_operational-composite-drought-indicator.md) | Transparent multi-indicator comparison evidence | Design evidence only |
| Drought | [ERA5-Land input governance](research_corpus/drought/2024_ecmwf_era5-land-drought-input-governance.md) | Revision, PET, and final-versus-NRT controls | Candidate; source-role decision required |
| Drought | [ERA5-Drought ensemble indices](research_corpus/drought/2026_ecmwf_era5-drought-ensemble-indices.md) | Versioned uncertainty-aware benchmark | Candidate; product audit and dependence control required |
| Coastal inundation | [IPCC AR6 sea level](research_corpus/coastal/2021_ipcc_ar6_wgi_ch09_sea-level.md) | Physical-scope and uncertainty context | Design evidence only |
| Coastal inundation | [GTSR](research_corpus/coastal/2016_muis_global-tide-surge-reanalysis.md) | Surge/extreme-water-level candidate | Candidate; artifact access required |
| Coastal inundation | [GESLA v3](research_corpus/coastal/2023_haigh_gesla-v3.md) | Tide-gauge validation candidate | Candidate; station/terms review required |
| Coastal inundation | [Copernicus EMS Rapid Mapping](research_corpus/coastal/2026_copernicus_ems_rapid-mapping.md) | Event-specific inundation diagnostic | Candidate; activation review required |
| Coastal inundation | [Global regional-frequency analysis](research_corpus/coastal/2024_collings_global-regional-frequency-analysis.md) | Pooled-extremes comparator and leakage controls | Candidate; component/split decision required |
| Coastal inundation | [GTSM-ERA5-E](research_corpus/coastal/2025_aleksandrova_gtsm-era5-e.md) | Contemporary historical still-water-level benchmark | Candidate; licence/provenance and validation gate required |

Do not assert methods in `methodology.md` without a corpus citation.
