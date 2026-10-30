# Public data availability (controlled inventory)

Only free / publicly accessible primary inputs are in scope. This inventory is
the authoritative planning index; it is not approval to download or use a
product. The initial leads in this document are research findings, not
accepted sources or retrieval authorizations.

[Decision 0007](decisions/0007-gf1-global-variable-governance.md) accepts GF1
variable-governance controls and [Decision 0008](decisions/0008-gf2-global-source-role-governance.md)
accepts GF2 source-role, terms, and lineage governance. Neither decision
accepts a variable, product, source role, terms conclusion, credential, or
retrieval. Decision 0009 authorized preparation of the H01 package;
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts its
**research design only**, subject to a hard pre-execution
hold. The only H01-scoped candidate design roles are NOAA OISST v2.1, ERA5
monthly pressure-level means, and MERRA-2 `M2IMNPASM_5.12.4`. Outside H01 they
remain unselected research/audited leads, not globally accepted sources. The
owner accepted the exact [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
on 2026-10-04; it records terms, credentials, access, requests, checksums, and
retention, and authorizes only the exact manifested, non-production H01
retrieval, analysis, and descriptive results, in stages (A and B complete, C in
progress, D held)—not GF5, data reuse, a peril cache/grid/schema, or
peril-local work. The
[H01 owner review](GF4_DP_01_H01_OWNER_REVIEW.md),
[access audit](GF4_DP_01_H01_ACCESS_AUDIT.md),
[lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md),
[pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md),
[basin ledger option set](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md), and
[pre-registration option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md) are
documentation-only evidence for that manifest and do not change any admission
state by themselves.

## Data-admission state machine

Use these states consistently. A method/evidence card may use the word
`candidate` for a comparison option; that does **not** change a product's data
state.

| State | Meaning | Permitted activity |
|---|---|---|
| Research lead | A source/product has been identified and cited | Read public landing pages, terms, and metadata only |
| Audited lead / terms pending | Product-level coverage, access, lineage, and known gaps are recorded, but terms or role remain unresolved | Update the audit; no credentials acceptance, retrieval, cache, or artifact |
| Proposed data candidate | A future data-bearing GF4-DP research or GF5-linked D4 peril decision names an exact version and intended role, pending owner acceptance | Review the proposal and provenance only |
| Accepted research design / pre-execution hold | The owner accepts an exact study design but has not approved source terms, access, requests, checksums, retention, or execution | Prepare and review the required execution manifest only; no retrieval, analysis, result, cache, grid, schema, or peril work |
| Accepted source / retrieval authorized | An accepted data-bearing GF4-DP package **and its owner-approved execution manifest** permit only their exact research study; an accepted GF5 plus compatible D2--D7 package permits the named peril role | Perform only the approved, manifested retrieval and use |
| Screened out / deprecated | Terms, lineage, quality, or supersession makes a source ineligible for the named role | Do not retrieve or use; retain the rationale |

All entries below remain `research lead` or `audited lead / terms pending`
unless explicitly marked screened out, with one scoped exception: for H01 only,
the three H01 products (OISST v2.1, ERA5 monthly pressure levels, MERRA-2
`M2IMNPASM_5.12.4`) now meet the `accepted source / retrieval authorized` row,
through the manifest the owner accepted on 2026-10-04 (retrieval Stages B and C;
analysis, Stage D, is held). [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
names the same three entries as
H01-scoped **candidate design roles**; that designation alone did not change
their data-admission state, and no product is globally selected or accepted.
Decision 0006's synthetic/no-primary-data GF4-A rehearsal does not promote or
authorize any entry.

## Required fields before proposal or authorization

| Field | Requirement |
|---|---|
| Product ID/version | Stable provider name, release/version, and collection ID where available |
| Publisher and citation | Official publisher plus citable landing page/DOI |
| Access and licence | Public endpoint/API, authentication requirements, and reuse terms |
| Coverage | Native spatial/temporal coverage, cadence, latency, and record period |
| Role | Primary hazard input, calibration, independent validation, or context only |
| Controls | Checksums/version pinning, known gaps, and data-retention expectation |
| Execution gate | For H01, the owner-approved [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) must record terms, credentials, access, exact request, checksums, and retention before retrieval |
| Decision | Linked future data-bearing GF4-DP research or GF5-linked D4 peril proposal and compatible accepted package; state transitions recorded |

## Explicitly excluded

Paywalled commercial catalogs, proprietary vulnerability curves, and non-public
exposure inventories.

## Evidence-backed research leads

The links below lead to the source cards that contain citations, scope,
validation implications, and known limitations. A lead does not authorize
retrieval or imply a final role. [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts the H01 design but not
its sources or execution: H01 proceeds only as the
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md), which the owner accepted
on 2026-10-04, allows. A regional/peril use
requires the GF5 handoff, a peril-specific D4 proposal, and a compatible
accepted D2--D7 package before a lead becomes an accepted source/retrieval
authorization.
`Screened out` products are not eligible for implementation unless a compatible
licence/access finding replaces the screen.

Detailed records are stored in [`docs/data_inventory/`](data_inventory/). They
are the evidence source for eventually promoting a lead through the state
machine. The [all-peril dependency map](PERIL_DEPENDENCY_MAP.md) identifies
the shared-context, regionalization, and cross-peril boundaries that every
later source-role proposal must respect.

## H01-scoped candidate design roles — staged execution under the accepted manifest

[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts the
`GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1`
research design only. It does not globally select or accept a source/product,
authorize terms or credentials, permit data access or retrieval, or permit
analysis/results; the accepted manifest governs those, for H01 only. The following are the only H01-scoped candidate design roles:

| Exact product | H01-scoped candidate design role | Non-adoption and execution boundary |
|---|---|---|
| NOAA OISST v2.1, DOI [10.25921/RE9P-PT57](https://doi.org/10.25921/RE9P-PT57) | Monthly SST-anomaly context/diagnostic | Not SST truth, a TC target, independent validation, or a globally selected source; [access](GF4_DP_01_H01_ACCESS_AUDIT.md) and [lineage](GF4_DP_01_H01_LINEAGE_AUDIT.md) evidence remains non-authorizing; the owner-accepted [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) governs terms, access, request, checksum, and retention for H01 retrieval only. |
| ERA5 monthly pressure levels `reanalysis-era5-pressure-levels-monthly-means`, DOI [10.24381/cds.6860a573](https://doi.org/10.24381/cds.6860a573) | Monthly 200–850-hPa wind-difference reference context path | Not local wind truth, independent validation, a production backbone, or a globally selected source; H01 does not use the separate hourly single-levels product. Its [access](GF4_DP_01_H01_ACCESS_AUDIT.md) and [lineage](GF4_DP_01_H01_LINEAGE_AUDIT.md) evidence does not settle account/terms or final-vintage rules; the accepted execution manifest governs them for H01 only. |
| MERRA-2 `M2IMNPASM_5.12.4`, DOI [10.5067/2E096JV59PK7](https://doi.org/10.5067/2E096JV59PK7) | Monthly 200–850-hPa wind-difference structural-sensitivity path | Not independent truth/validation or a globally selected source. Its [access](GF4_DP_01_H01_ACCESS_AUDIT.md) and [lineage](GF4_DP_01_H01_LINEAGE_AUDIT.md) evidence preserves sensitivity-only and reprocessing/terms controls; the accepted execution manifest governs H01 retrieval only. |

The Stage B assets, all Stage C OISST days and MERRA-2 months (2026-10-21), the
ERA5 winds file (2026-10-26) and ledger `1.1.0` (frozen 2026-10-26) are retained
and verified; the Stage C gate was recorded 2026-10-29. No H01 analysis or result exists (Stage D is held).

| Product ID / family | Possible role — unassigned | Access / terms status | Evidence card | Product audit |
|---|---|---|---|---|
| IBTrACS v04r01 | TC historical track/intensity lead | Reuse of multi-agency contributions needs owner determination | [TC options](research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| NASA CYGNSS Level 2 V3.2 | TC open-ocean wind-validation lead | Earthdata Login, exact terms, retrieval lineage, and support policy required | [CYGNSS ocean winds](research_corpus/tc/2024_nasa_cygnss-l2-ocean-winds.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| NOAA NBS v2 blended sea winds | TC conditional open-ocean field-validation lead | Exact terms, source/algorithm lineage, and 10-m-neutral support policy required | [NBS v2 TC winds](research_corpus/tc/2022_saha_nbs-v2-tc-winds.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| MetOp-A ASCAT coastal CDR v1.0 | TC direct-sensor sensitivity lead | Earthdata Login, EUMETSAT credit, quality, and NBS-lineage policy required | [ASCAT coastal winds](research_corpus/tc/2018_eumetsat_ascat-coastal-winds.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| ERA5 hourly single levels | Shared/TC/flood/wildfire physical-context lead; not the H01 monthly pressure-level product | CC BY displayed; CDS account/terms and finalization policy required | [ERA5 shared](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md) | [ERA5 audit](data_inventory/era5_hourly_single_levels.md) |
| ERA5-Land | Global land-state refinement/diagnostic lead | CC BY displayed; CDS account/terms; structurally ERA5-forced and not independent | [ERA5-Land](research_corpus/shared/2021_munoz_sabater_era5_land.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| MERRA-2 | Cross-reanalysis structural-sensitivity lead; `M2IMNPASM_5.12.4` is H01-scoped only | NASA collection-specific access/terms and lineage audit required | [MERRA-2](research_corpus/shared/2017_gelaro_merra2.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| JRA-3Q | Long-record cross-reanalysis sensitivity lead | Public distribution exists, but intended-use / non-commercial terms need resolution | [JRA-3Q](research_corpus/shared/2025_jma_jra3q.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| NOAA OISST v2.1 | SST observational-anchor lead; H01-scoped monthly-context candidate only | Exact product/version, CDR terms, update, access, and lineage audit required | [OISST v2.1](research_corpus/shared/2026_noaa_oisst-v21.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| ESA CCI Soil Moisture v09.2 | Long-record soil-moisture diagnostic lead | Scientific-use-only terms and data-page/terms-page access discrepancy; production compatibility unresolved | [ESA CCI Soil Moisture](research_corpus/shared/2026_esa_cci-soil-moisture-v092.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| NASA SMAP SPL3SMP v9 | Recent soil-moisture diagnostic lead | Earthdata account, collection-specific terms, flags, and limited record period need audit | [SMAP SPL3SMP](research_corpus/shared/2026_nasa_smap-spl3smp-v09.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| GPM IMERG Final V07 / V08 transition | Flood precipitation lead | Exact current Final-run/version, NASA endpoint/terms, version-break, and lineage policy required | [IMERG transition](research_corpus/shared/2026_nasa_imerg-v08-transition.md) | [Flood/coastal audit](data_inventory/flood_coastal.md) |
| CEMS GloFAS v4 / v5 | Flood discharge/hydrology lead | Exact product-specific CDS/EWDS terms, version, lineage, and role separation required | [GloFAS v5](research_corpus/flood/2026_ecmwf_glofas-v5-reanalysis.md) | [Flood/coastal audit](data_inventory/flood_coastal.md) |
| CEMS Global Flood Monitoring v4 | Flood extent-validation lead | Open-service claim; exact API/assets/terms and Sentinel-1 lineage required | [GFM v4](research_corpus/flood/2024_copernicus_global-flood-monitoring.md) | [Recency product audit](data_inventory/recency_products.md) |
| Global Flood Database v1 | Flood-event footprint lead | **Screened out: CC BY-NC 4.0 / Earth Engine constraints** | [Global Flood Database](research_corpus/flood/2021_tellman_global-flood-database.md) | [Flood/coastal audit](data_inventory/flood_coastal.md) |
| NOAA MRMS MESH | Regional hail lead | Public routes exist; exact historic version/archive must be pinned | [MRMS MESH](research_corpus/hail/2023_noaa_mrms-mesh.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| NOAA Storm Events | U.S. hail report diagnostic lead | Public files; rolling-file/rights and non-leakage policy required | [Storm Events](research_corpus/hail/2026_noaa_storm-events-hail.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| NASA passive-microwave hail climatology V1 | Hail climatological-comparison lead | Public catalogue; exact GHRC/Earthdata file-level terms required | [NASA hail climatology](research_corpus/hail/2026_nasa_passive-microwave-hail-climatology.md) | [Recency product audit](data_inventory/recency_products.md) |
| ESWD | European severe-weather report lead | **Screened out: commercial use prohibited / paid route** | [ESWD screen](research_corpus/hail/2026_essl_eswd-access-screen.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| MODIS MCD64A1.061 | Global burned-area lead | Earthdata endpoint/agreement and derivative-use review required | [MCD64A1](research_corpus/wildfire/2018_giglio_modis-mcd64a1-burned-area.md) | [Wildfire/drought audit](data_inventory/wildfire_drought.md) |
| ESA FireCCI51 / BARD | Burned-area/reference leads | Exact product/deposit terms and lineage need approval | [FireCCI](research_corpus/wildfire/2020_esa_firecci-burned-area.md) | [Wildfire/drought audit](data_inventory/wildfire_drought.md) |
| CEMS GEFF fire-danger | Weather-based wildfire feature lead | Historical CDS route/terms and state policy required | [GEFF](research_corpus/wildfire/2021_ecmwf_geff-era5-fire-danger.md) | [Wildfire/drought audit](data_inventory/wildfire_drought.md) |
| NASA FIRMS | Active-fire timing/diagnostic lead | Sensor/collection/standard-vs-NRT archive policy required | [FIRMS](research_corpus/wildfire/2026_nasa_firms-active-fire.md) | [Wildfire/drought audit](data_inventory/wildfire_drought.md) |
| VIIRS VNP64A1 v002 | Post-2012 burned-area sensitivity lead | Earthdata collection/granule terms, lag, and shared-algorithm lineage required | [VNP64A1](research_corpus/wildfire/2024_giglio_viirs-vnp64a1-v002-burned-area.md) | [Recency product audit](data_inventory/recency_products.md) |
| CHIRPS v3 | Drought precipitation lead | Public distribution; exact v3 terms/finalization required | [CHIRPS](research_corpus/drought/2015_funk_chirps_precipitation.md) | [Wildfire/drought audit](data_inventory/wildfire_drought.md) |
| CEMS Global Drought Observatory | Drought indicator/diagnostic lead | Layer-specific terms/dependencies required | [GDO](research_corpus/drought/2026_copernicus_gdo_indicator-service.md) | [Wildfire/drought audit](data_inventory/wildfire_drought.md) |
| ERA5-Drought ensemble indices | Drought benchmark/uncertainty lead | CDS terms, version/as-of state, and ERA5 dependence required | [ERA5-Drought](research_corpus/drought/2026_ecmwf_era5-drought-ensemble-indices.md) | [Recency product audit](data_inventory/recency_products.md) |
| GTSR | Coastal surge/extreme-water-level lead | Exact deposit artifact/terms must be confirmed | [GTSR](research_corpus/coastal/2016_muis_global-tide-surge-reanalysis.md) | [Flood/coastal audit](data_inventory/flood_coastal.md) |
| GTSM-ERA5-E v2 | Coastal historical still-water-level benchmark lead | Public download; displayed Zenodo licence absent and CDS/provenance review required | [GTSM-ERA5-E](research_corpus/coastal/2025_aleksandrova_gtsm-era5-e.md) | [Recency product audit](data_inventory/recency_products.md) |
| GESLA v3 | Coastal tide-gauge lead | Station/source-specific licences and provenance required | [GESLA v3](research_corpus/coastal/2023_haigh_gesla-v3.md) | [Flood/coastal audit](data_inventory/flood_coastal.md) |
| Copernicus EMS Rapid Mapping | Coastal event-map diagnostic lead | Activation-specific terms/imagery/revision review required | [Rapid Mapping](research_corpus/coastal/2026_copernicus_ems_rapid-mapping.md) | [Flood/coastal audit](data_inventory/flood_coastal.md) |
