# Public data availability (controlled inventory)

Only free / publicly accessible primary inputs are in scope. This inventory is
the authoritative planning index; it is not approval to download or use a
product. The initial leads in this document are research findings, not
accepted sources or retrieval authorizations.

[Decision 0007](decisions/0007-gf1-global-variable-governance.md) accepts GF1
variable-governance controls and [Decision 0008](decisions/0008-gf2-global-source-role-governance.md)
accepts GF2 source-role, terms, and lineage governance. Neither decision
accepts a variable, product, source role, terms conclusion, credential, or
retrieval. [Decision 0009](decisions/0009-gf4dp01-package-preparation-authorization.md)
permits preparation only of the [proposed/unaccepted GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md);
it does not authorize its data-bearing study or alter any inventory entry.

## Data-admission state machine

Use these states consistently. A method/evidence card may use the word
`candidate` for a comparison option; that does **not** change a product's data
state.

| State | Meaning | Permitted activity |
|---|---|---|
| Research lead | A source/product has been identified and cited | Read public landing pages, terms, and metadata only |
| Audited lead / terms pending | Product-level coverage, access, lineage, and known gaps are recorded, but terms or role remain unresolved | Update the audit; no credentials acceptance, retrieval, cache, or artifact |
| Proposed data candidate | A future data-bearing GF4-DP research or GF5-linked D4 peril decision names an exact version and intended role, pending owner acceptance | Review the proposal and provenance only |
| Accepted source / retrieval authorized | An accepted data-bearing GF4-DP package permits only its exact research study; an accepted GF5 plus compatible D2--D7 package permits the named peril role | Perform only the approved, manifested retrieval and use |
| Screened out / deprecated | Terms, lineage, quality, or supersession makes a source ineligible for the named role | Do not retrieve or use; retain the rationale |

All entries below are `research lead` or `audited lead / terms pending` unless
explicitly marked screened out. None is a proposed or accepted data candidate.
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
| Decision | Linked future data-bearing GF4-DP research or GF5-linked D4 peril proposal and compatible accepted package; state transitions recorded |

## Explicitly excluded

Paywalled commercial catalogs, proprietary vulnerability curves, and non-public
exposure inventories.

## Evidence-backed research leads

The links below lead to the source cards that contain citations, scope,
validation implications, and known limitations. A lead does not authorize
retrieval or imply a final role. Only an accepted data-bearing GF4-DP study
package can permit its declared global research use; the current H01 package is
proposed/unaccepted. A regional/peril use requires the GF5 handoff,
a peril-specific D4 proposal, and a compatible accepted D2--D7 package before
a lead becomes an accepted source/retrieval authorization.
`Screened out` products are not eligible for implementation unless a compatible
licence/access finding replaces the screen.

Detailed records are stored in [`docs/data_inventory/`](data_inventory/). They
are the evidence source for eventually promoting a lead through the state
machine. The [all-peril dependency map](PERIL_DEPENDENCY_MAP.md) identifies
the shared-context, regionalization, and cross-peril boundaries that every
later source-role proposal must respect.

| Product ID / family | Possible role — unassigned | Access / terms status | Evidence card | Product audit |
|---|---|---|---|---|
| IBTrACS v04r01 | TC historical track/intensity lead | Reuse of multi-agency contributions needs owner determination | [TC options](research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| NASA CYGNSS Level 2 V3.2 | TC open-ocean wind-validation lead | Earthdata Login, exact terms, retrieval lineage, and support policy required | [CYGNSS ocean winds](research_corpus/tc/2024_nasa_cygnss-l2-ocean-winds.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| NOAA NBS v2 blended sea winds | TC conditional open-ocean field-validation lead | Exact terms, source/algorithm lineage, and 10-m-neutral support policy required | [NBS v2 TC winds](research_corpus/tc/2022_saha_nbs-v2-tc-winds.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| MetOp-A ASCAT coastal CDR v1.0 | TC direct-sensor sensitivity lead | Earthdata Login, EUMETSAT credit, quality, and NBS-lineage policy required | [ASCAT coastal winds](research_corpus/tc/2018_eumetsat_ascat-coastal-winds.md) | [TC/hail audit](data_inventory/tc_hail.md) |
| ERA5 hourly single levels | Shared/TC/flood/wildfire physical context | CC BY displayed; CDS account/terms and finalization policy required | [ERA5 shared](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md) | [ERA5 audit](data_inventory/era5_hourly_single_levels.md) |
| ERA5-Land | Global land-state refinement/diagnostic lead | CC BY displayed; CDS account/terms; structurally ERA5-forced and not independent | [ERA5-Land](research_corpus/shared/2021_munoz_sabater_era5_land.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| MERRA-2 | Cross-reanalysis structural-sensitivity lead | NASA collection-specific access/terms and lineage audit required | [MERRA-2](research_corpus/shared/2017_gelaro_merra2.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| JRA-3Q | Long-record cross-reanalysis sensitivity lead | Public distribution exists, but intended-use / non-commercial terms need resolution | [JRA-3Q](research_corpus/shared/2025_jma_jra3q.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
| NOAA OISST v2.1 | SST observational-anchor lead | Exact product/version, CDR terms, update, access, and lineage audit required | [OISST v2.1](research_corpus/shared/2026_noaa_oisst-v21.md) | [Reanalysis comparison](data_inventory/reanalysis_comparison.md) |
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
