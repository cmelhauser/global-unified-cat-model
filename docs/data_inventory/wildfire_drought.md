# Wildfire and drought public-data leads

Status: research leads — **not proposed data candidates and not accepted inputs**.

Audit date: 2026-08-09. This record is an access/provenance review, not a retrieval instruction. Every possible role is **UNASSIGNED** until the relevant decision is accepted.

## Canonical dependency and decision references

Legacy identifiers in individual lead entries (for example, `Drought D-01`)
are evidence-card shorthand only, not authorization or canonical decision
gates. Their mapping and peril boundaries are in
[PERIL_DEPENDENCY_MAP.md](../PERIL_DEPENDENCY_MAP.md). Any future wildfire or
drought package requires the accepted GF5 Global Context contract, its own
local intent, and compatible D2--D7 decisions; this inventory selects no
product, source role, method, or validation design.

## Wildfire

### MODIS MCD64A1 Collection 6.1 burned area

- **Product/version/publisher:** MCD64A1.061, NASA MODIS Land / LP DAAC. Official [Collection 6.1 user guide](https://www.earthdata.nasa.gov/s3fs-public/2025-04/MCD64_User_Guide_V61.pdf) and [landing page](https://modis-land.gsfc.nasa.gov/burn.html). Cite Giglio et al. (2018), Remote Sensing of Environment, 217, 72–85, [doi:10.1016/j.rse.2018.08.005](https://doi.org/10.1016/j.rse.2018.08.005), collection and retrieval date.
- **Access/terms:** NASA public distribution; record exact LP DAAC/Earthdata endpoint and agreement state. Programmatic archive access normally needs Earthdata Login. This audit did not verify a separate redistribution grant for a GUCM-H derivative: reuse/attribution remain an acceptance check.
- **Native record/update:** global land, monthly 500-m HDF-EOS/HDF4 sinusoidal tiles (actual pixel 463.31271653 m), November 2000 onward. Burn Date, Burn Date Uncertainty, QA, First Day and Last Day layers. Reprocessing can supersede files; retain full granule production timestamp.
- **Gaps:** water/unmapped pixels, insufficient valid observations, cloud/smoke and small-fire omission, agricultural-burning difficulty, and the documented June 2001 Terra outage. Burned area is not ignition, intensity, perimeter truth or loss.
- **Role:** **UNASSIGNED** historical target, alternate calibration product, or benchmark; it cannot fit and independently validate the same inference.
- **Provenance/validation:** record collection, endpoint/agreement, request, retrieval UTC, tiles/dates, production IDs, QA policy, source/local SHA-256, and transformation/event-segmentation revision; retain raw files/manifest outside git. [Corpus card](../research_corpus/wildfire/2018_giglio_modis-mcd64a1-burned-area.md). Use blocked time/region/biome and event-level splits.
- **Decision needed:** target-versus-benchmark role, QA/unmapped policy, collection freeze, event aggregation, and independent validation source.

### ESA FireCCI burned area and BARD reference perimeters

- **Product/version/publisher:** distinct leads: FireCCI51 v5.1 (global MODIS pixel burned area, extended through 2022) and BARD, ESA's Burned Area Reference Database. ESA CCI [project](https://climate.esa.int/en/projects/fire/), [FireCCI51 catalogue](https://climate.esa.int/en/catalogue/58f00d8814064b79a0c49662ad3af537/), [specification](https://climate.esa.int/documents/2793/Fire_cci_D1.2_PSD_v7.1.pdf). Cite selected catalogue DOI; FireCCI method: Lizundia-Loiola et al. (2020), [doi:10.1016/j.rse.2019.111493](https://doi.org/10.1016/j.rse.2019.111493). A BARD deposit is [doi:10.21950/VKFLCH](https://doi.org/10.21950/VKFLCH), but no single reproducible BARD release/subset is established.
- **Access/terms:** ESA calls CCI access free/open; CEDA/FTP hosts files. Verify exact CEDA route/authentication and product/deposit terms. BARD overview does not prove rights, availability or version for every perimeter; these remain unverified.
- **Native record/update:** FireCCI51: global land, approximately 250 m (0.00224573 degrees), six monthly continental GeoTIFF tiles with detection date/confidence/land cover. Its grid family is monthly 0.25 degrees with area, standard error, burnable/observed fractions and land-cover sums. BARD coverage/resolution/cadence/geometry/count are unverified for a named release. FireCCI51 is a finite periodically extended record, not a claimed live feed.
- **Gaps/role:** product/sensor changes, observation fraction, clouds/smoke and small-fire detection matter; BARD may share product-tuning lineage. **UNASSIGNED:** FireCCI target/benchmark; BARD possible perimeter-validation lead only after subset licence and non-overlap checks.
- **Provenance/validation:** record exact product/deposit/version/files, endpoint/terms snapshot, retrieval UTC, tiles/subset, projection/layers, uncertainty/observation policy, checksums. For BARD add source attribution, perimeter lineage/mapping dates/licence/dependence. [Corpus card](../research_corpus/wildfire/2020_esa_firecci-burned-area.md). Require event-level no-overlap and biome/size/year/completeness strata.
- **Decision needed:** select one release, declare FireCCI role, and accept/reject a named BARD subset after licence/dependence review.

### CEMS Global ECMWF Fire Forecast (GEFF) fire-danger data

- **Product/version/publisher:** GWIS/GEFF Fire Danger Forecast is a live service without a public immutable version. Historical lead: Fire danger indices historical data from CEMS, [doi:10.24381/cds.0e89c522](https://doi.org/10.24381/cds.0e89c522). Publisher: European Commission JRC, Copernicus EMS/GWIS; [technical background](https://gwis.jrc.ec.europa.eu/about-gwis/technical-background/fire-danger-forecast), [data/services](https://gwis.jrc.ec.europa.eu/applications/data-and-services). The site also describes an older ERA-Interim reanalysis; it must not replace the ERA5-derived corpus lead without decision.
- **Access/terms:** live maps/data through GWIS; historic CDS data require CDS account/API credentials and current dataset terms. GWIS web content is generally CC BY 4.0 unless otherwise stated, but that does not establish downloaded CDS-data rights. Record route, licence, account state and limits.
- **Native record/update:** global daily forecasts: ECMWF about 8 km, 1–9 days; Meteo-France about 10 km, up to 3 days; NASA GEOS-5 about 28 km, six days. FWI, FFMC, DMC, DC, ISI, BUI, anomaly/ranking and other indices. Historical resolution/cadence must come from the chosen CDS record. Live forecasts are mutable; reanalysis revisions and recursive-state initialisation matter.
- **Gaps/role:** indices are weather-based relative danger, not observed ignition, burned area, suppression, intensity or loss. **UNASSIGNED:** baseline feature, numerical-index benchmark, or forecast-operability comparison; never observed target.
- **Provenance/validation:** record service/dataset/request, model/run/issue time, horizon/history, indices, local time/state initialisation, subset, retrieval UTC, terms/checksums and code revision; freeze historical files/manifest outside git. [Corpus card](../research_corpus/wildfire/2021_ecmwf_geff-era5-fire-danger.md). Block time/region/biome and separate index reproduction from target skill.
- **Decision needed:** external GEFF versus reproduced index; exact source, time/initialisation, archive freeze and distinct observed target.

### NASA FIRMS active-fire detections

- **Product/version/publisher:** FIRMS is a distribution service, not one immutable product. Name sensor/platform/state/collection: examples are MODIS Collection 6.1 (1 km) and VIIRS 375 m (S-NPP, NOAA-20, NOAA-21). NASA Earthdata/LANCE, [Active Fire Data](https://firms.modaps.eosdis.nasa.gov/active_fire/); cite actual sensor/collection and FIRMS acknowledgement at retrieval.
- **Access/terms:** current short-window global products are public; daily CSV/archive need Earthdata Login according to the official page. Verify selected endpoint terms and source-product licence; credentials never enter git.
- **Native record/update:** global point/centroid thermal detections with acquisition time/attributes, text/CSV, SHP, KML and services; 24-hour, 48-hour, seven-day and archive routes. Sampling, day/night, overpass, platform and state vary. NRT is replaced by standard data usually after 2–3 months, possibly five.
- **Gaps/role:** detections are not perimeters/final burned area; omission/commission vary by size/intensity, cloud/smoke, coverage, biome and threshold. **UNASSIGNED:** activity/timing evidence, covariate or diagnostic. Cannot define and independently validate the same events.
- **Provenance/validation:** route, sensor/platform/collection/state, query, retrieval/acquisition times, confidence/FRP/quality, finalisation date, checksums and parser/cluster rule; retain raw archive/manifest outside git. [Corpus card](../research_corpus/wildfire/2026_nasa_firms-active-fire.md). Split by sensor, region, biome/time/event against an independent footprint/perimeter source.
- **Decision needed:** sensor/platform, standard-versus-NRT, role, archive freeze, clustering and non-leakage target.

## Drought

### CHIRPS version 3 precipitation

- **Product/version/publisher:** CHIRPS v3.0 / CHIRPS3, Climate Hazards Center, UCSB: [product page](https://www.chc.ucsb.edu/data/chirps3), [repository](https://data.chc.ucsb.edu/). Cite CHIRPS3 repository, [doi:10.15780/G2JQ0P](https://doi.org/10.15780/G2JQ0P), access date, and Funk et al. (2026), [doi:10.1038/s41597-026-07096-4](https://doi.org/10.1038/s41597-026-07096-4).
- **Access/terms:** public repository, no audited account requirement. CHC states public-domain-to-the-extent-possible and CC BY 4.0; archive licence/README/path and fulfil attribution/change obligations. Endpoint rates/availability were not tested.
- **Native record/update:** quasi-global land, 60 degrees N–60 degrees S/all longitudes, 1981 to near-present, 0.05 degrees, satellite infrared plus stations. The producer's current v3 documentation distinguishes daily-rnl delivery (ERA5-partitioned) from daily-sat delivery (IMERG Late V07-partitioned); those are separate lineage paths, not interchangeable daily files. Pentad/monthly distribution and the selected final/preliminary state must be confirmed for the exact v3 path; station assimilation/revisions can change values.
- **Gaps/role:** no polar land beyond 60 degrees or ocean; grid is not accuracy; errors vary in sparse stations, terrain and convection; v3 may break with v2. **UNASSIGNED:** bounded-domain precipitation input, ensemble member, or benchmark—not automatic independent validation of ERA5, IMERG, or station-derived results because of parent lineage and station input.
- **Provenance/validation:** release/path, temporal form/preliminary-final state, exact daily-rnl/daily-sat lineage, query/retrieval UTC, README/station-dependence/licence, checksums, missing/regrid policy/code; retain raw files/manifest outside git. [Corpus card](../research_corpus/drought/2015_funk_chirps_precipitation.md). Use withheld/demonstrably independent evidence and assess precipitation plus onset/duration/severity/footprint.
- **Decision needed:** Drought D-03—bounded domain, exact v3 distribution and state/freeze, parent-lineage verdict, high-latitude fallback, terms record and independent split.

### Copernicus CEMS Global Drought Observatory (GDO) indicators

- **Product/version/publisher:** GDO is an operational indicator service, not one dataset. Its [directory](https://drought.emergency.copernicus.eu/data/Drought_Observatories_datasets/) lists distinct GDO ERA5 SPEI, GDO CHIRPS SPI, ensemble soil-moisture anomaly, fAPAR and GRACE layers. No service-wide version/resolution/cadence exists; each selected layer needs a record. GDO Risk of Drought Impacts for Agriculture is excluded as an out-of-scope risk/impact composite.
- **Official record/citation/access:** European Commission JRC/Copernicus EMS: [Drought Observatories](https://drought.emergency.copernicus.eu/), [GDO downloads](https://drought.emergency.copernicus.eu/tumbo/gdo/download/). CEMS calls services free/open and exposes downloads without an audited account step; archive layer terms and do not infer uniform upstream rights. Cite exact layer, upstream family, metadata timestamp/version, retrieval date and technical documentation.
- **Native record/update/gaps:** global service, but grid/projection, cadence/history, format, latency/version/schedule are layer-specific and unverified at service level. Directory timestamps show different schedules; upstream revision, masks, class thresholds and accumulation windows can prevent reproduction and independent scoring.
- **Role:** **UNASSIGNED** external operational benchmark or taxonomy aid; a named non-risk layer may be a derived-input lead only after decision, never a default target.
- **Provenance/validation:** full path/file, layer ID/service request, upstream family/version, accumulation window, units/classes, spatial/temporal support, retrieval/source timestamps, terms/checksums and parser/resampling revision; retain raw response/dependency map outside git. [GDO card](../research_corpus/drought/2026_copernicus_gdo_indicator-service.md), [SPEI](../research_corpus/drought/2010_vicente-serrano_spei.md), [WMO](../research_corpus/drought/2016_wmo_handbook_drought-indicators.md). GDO is not independent where it shares CHIRPS, ERA5, satellite or other upstream data.
- **Decision needed:** Drought D-04—name a non-risk layer, benchmark-only versus derived-input evaluation, its dependency/terms/version/freeze policy, and non-leakage split.

## Acceptance conditions

Before any lead becomes a candidate, accept its decision and verify fixed product/layer/version, official route/current terms, permitted use/attribution, machine-readable request/checksum/retention plan, coverage/latency/revision policy, hazard-only and sparse-event compatibility, plus source-dependence-aware calibration/validation splits.
