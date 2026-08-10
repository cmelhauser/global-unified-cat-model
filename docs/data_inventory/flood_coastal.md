# Flood and coastal research-lead inventory

**Status:** research leads only; none is a proposed data candidate, accepted
input, or authorised download.  **Prepared:** 2026-08-09 by
**theonlymuffinbot**.  This record documents provider-published information
checked on that date.  A future decision must re-check the live terms and
service/version state before retrieval.

## Canonical dependency and decision references

Legacy identifiers in individual lead entries (for example, `FLOOD-01`) are
evidence-card shorthand only, not authorization or canonical decision gates.
Their mapping and peril boundaries are in
[PERIL_DEPENDENCY_MAP.md](../PERIL_DEPENDENCY_MAP.md). Any future flood or
coastal-inundation package requires the accepted GF5 Global Context contract,
its own local intent, and compatible D2--D7 decisions; this inventory selects
no product, source role, method, or validation design.

## Common controls and role rule

Every proposed role below is **UNASSIGNED**.  In particular, an item listed as
an input, calibration, validation, diagnostic, or benchmark possibility is not
an allocation.  The owner must approve the exact product/version, role,
calibration--validation split, and retention policy before any use.  No product
may validate an output it helped construct, calibrate, or tune.

For any approved retrieval, retain (at minimum) the official product ID and
version/run, provider landing-page URL, access date, request/query or
activation ID, spatial/temporal subset, file name(s), upstream revision or
publication date where available, SHA-256 checksum after receipt, licence/terms
snapshot or URL plus access date, and the immutable raw-file retention location.
Do not retain downloaded data in git.  Checksums cannot be claimed until a file
is actually received.

## GPM IMERG Final V07 / V08 transition

| Field | Record |
|---|---|
| Stable product ID / version | **GPM_3IMERGHH_07**, *GPM IMERG Final Precipitation L3 Half Hourly 0.1 degree × 0.1 degree V07* is a historical Final Run whose record ends in September 2025. NASA's V08 transition notice must be re-checked before any future proposal; it does not prove a V08 Final release is currently available. Early and Late Runs are distinct products and must not be substituted or silently mixed with Final. |
| Publisher / landing page | NASA Goddard Space Flight Center, Global Precipitation Measurement mission: [IMERG product page](https://gpm.nasa.gov/data/imerg); [V07 Final half-hour GIS product description](https://pps.gsfc.nasa.gov/Documents/V07/doi/3IMERGHH_GIS_30MIN_V07.html); [V08 transition notice](https://gpm.nasa.gov/data/news/imerg-v08-transition-schedule). |
| Citation | Huffman, G. J., et al., *GPM IMERG Final Precipitation L3 Half Hourly 0.1 degree × 0.1 degree V07*, GES DISC; [doi:10.5067/GPM/IMERG/3B-HH/07](https://doi.org/10.5067/GPM/IMERG/3B-HH/07).  Preserve the collection citation supplied with the selected distribution. |
| Access / authentication / terms | NASA publishes the product through GPM/PPS and GES DISC.  The GPM page says NASA Earthdata registration is free and required for larger GES DISC analysis/download access; PPS FTP registration is stated for the listed GeoTIFF routes.  The selected endpoint's current Earthdata/provider terms and any redistribution condition must be captured at decision/retrieval time; this inventory does **not** infer a separate permissive licence merely from public hosting. |
| Native coverage, cadence, record | The GES DISC V07 Final collection identifies global 0.1° × 0.1° precipitation estimates every 30 minutes from 1998-01-01 through 2025-09-30. V07 added precipitation-field coverage at high latitudes: complete precipitation fields use microwave-only information outside the 60°N--60°S IR-analysis band. The product is precipitation, not discharge, flood extent, depth, or a local sub-grid rainfall observation. |
| Update / latency behaviour | NASA distinguishes Early, Late, and Final Runs. It describes Early as about 4-hour latency, Late as about 14-hour latency, and Final as the research-recommended, longest-latency run. V07 Final ends in September 2025; NASA reported a V08 transition and temporary hybrid V07 Early/Late state. A manifest must pin run, algorithm/version, acquisition date, requested times, and any version-break sensitivity policy. |
| Gaps / uncertainty | Satellite retrieval, gauge adjustment, latency/run differences, snow/ice and high-latitude processing differences, complex terrain, and unresolved convective/sub-grid extremes are material.  Values and units (rate versus accumulation) must be verified per selected field and file. |
| Possible role — **UNASSIGNED** | Pluvial rainfall forcing/trigger, rainfall-extreme baseline target, or diagnostic comparator only.  It cannot be called an inundation product without a separately approved, independently validated response stage. |
| Linked corpus | [Flood options](../research_corpus/flood/2026_theonlymuffinbot_flood-options.md); [IMERG version-transition evidence](../research_corpus/shared/2026_nasa_imerg-v08-transition.md). |
| Decision needed | `FLOOD-01`: approve or reject an exact Final-run/version after re-checking current NASA release state; select endpoint/field/units/time aggregation, complete the terms and lineage check, set a version-break/revision policy, and prescribe an independent flood-response validation design. |

## CEMS GloFAS hydrological reanalysis — v4 retained / v5 audit lead

| Field | Record |
|---|---|
| Stable product ID / version | **CEMS GloFAS v4.0 historical hydrological reanalysis** remains a named historical record. **GloFAS v5 reanalysis** is now separately documented and must not be silently conflated with v4, v4.1 operational, or the evolving forecast service. A future request must record the exact data-store dataset/form, major release, and release/configuration state. |
| Publisher / landing page | Copernicus Emergency Management Service (CEMS), European Commission Joint Research Centre; ECMWF executes forecasts/hosts the platform. [v4.0 reanalysis release](https://global-flood.emergency.copernicus.eu/news/112-release-of-the-new-glofas-v40-hydrological-reanalysis-of-the-copernicus-emergency-management-service/), [v4.0 technical record](https://confluence.ecmwf.int/spaces/CEMS/pages/388505179/GloFAS%2Bv4.0), [v5 reanalysis](https://confluence.ecmwf.int/spaces/CEMS/pages/690294321/GloFAS%2Bv5%2Breanalysis), [v5 calibration data](https://confluence.ecmwf.int/spaces/CEMS/pages/673567677/GloFAS%2Bv5%2Bcalibration%2Bdata), and [CEMS access page](https://emergency.copernicus.eu/data/). |
| Citation | Cite the exact Copernicus data-store dataset/version, release/configuration, and access date selected at decision time. This record does not invent a dataset DOI where none was verified. |
| Access / authentication / terms | CEMS documentation is public, but the exact CDS/Early Warning Data Store account/terms acceptance, API service terms, product-level reuse/attribution, redistribution, and retention conditions must be captured for the selected dataset before retrieval. A public service page is not a substitute for product-level terms. |
| Native coverage, cadence, record | Provider documentation describes daily 0.05° output for v4 and describes v5 as semi-global daily 0.05° LISFLOOD v5.0.0 output, with simulations from 1975 for spin-up and a 1980--2025 reanalysis record. The selected release controls exact coverage and fields. Modelled river-network output does not cover every location/process and is not observed flood extent or depth. |
| Update / latency behaviour | Major releases, historical extensions, and operational service releases materially change results. Pin the GloFAS major release, data-store dataset/version, configuration, request time range, and retrieval timestamp. Do not append or mix v4/v5 values without a declared comparison and version-break policy. |
| Gaps / uncertainty | Output is LISFLOOD-modelled discharge and related hydrological state with ERA5 meteorological-forcing, calibration/regionalisation, and static-input assumptions. v5 documentation identifies in-situ discharge and reservoir observations in calibration/regionalisation; performance and observation support are spatially uneven. A GloFAS field is not independent validation of a result using those parents or calibration observations. Discharge thresholds are not water depth/extent, and regulated rivers or unrepresented drainage processes need explicit treatment. |
| Possible role — **UNASSIGNED** | Riverine benchmark/context, discharge-event baseline input, or calibration reference.  It is **not** independent validation for a method using GloFAS-derived fields. |
| Linked corpus | [Flood options](../research_corpus/flood/2026_theonlymuffinbot_flood-options.md); [GloFAS v5 evidence](../research_corpus/flood/2026_ecmwf_glofas-v5-reanalysis.md). |
| Decision needed | `FLOOD-01`: select a precise historical product/release and role, establish terms/attribution and version/lineage controls, define the discharge hazard statement, and identify non-overlapping observed validation. |

## Global Flood Database v1 — screened out

| Field | Record |
|---|---|
| Stable product ID / version | **GLOBAL_FLOOD_DB/MODIS_EVENTS/V1**, *Global Flood Database v1 (2000--2018)*. |
| Publisher / landing page | Cloud to Street (C2S) / Dartmouth Flood Observatory (DFO), distributed in [Google Earth Engine's official dataset catalog](https://developers.google.com/earth-engine/datasets/catalog/GLOBAL_FLOOD_DB_MODIS_EVENTS_V1). |
| Citation | Tellman, B., et al. (2021), “Satellite imaging reveals increased proportion of population exposed to floods,” *Nature*, 596, 80--86, [doi:10.1038/s41586-021-03695-w](https://doi.org/10.1038/s41586-021-03695-w). |
| Access / authentication / terms | The catalog identifies the Earth Engine collection and declares **CC BY-NC 4.0**.  Earth Engine requires a registered Cloud project; Google's current access guidance distinguishes noncommercial from paid commercial access.  These terms are incompatible with treating the dataset as an unrestricted input or redistributable artifact in this MIT-licensed project. |
| Native coverage, cadence, record | Global 913 quality-controlled, MODIS-mapped flood events from 2000-02-17 through 2018-12-10.  The catalog describes 250-m event mapping from 12,719 Terra/Aqua MODIS scenes, with maximum flood extent, duration, permanent-water, and cloud-observation information; its catalogue band table includes 30-m fields inherited from permanent-water handling.  Each image is an event, not a continually updated time series. |
| Update behaviour | **Fixed v1 historical collection** ending in 2018; no update cadence was verified.  Pin collection ID, query/export definition, event IDs, and Earth Engine access date if a future permitted research review occurs. |
| Gaps / uncertainty | Event selection, cloud and compositing limits, water-classification error, permanent-water treatment, incomplete temporal coverage, and no universal riverine/pluvial/compound attribution prevent it from being global flood truth.  The catalogue supplies `clear_views` and `clear_perc`, which must accompany any permitted evaluation. |
| Possible role — **UNASSIGNED** | **SCREENED OUT** for GUCM-H operational/production inputs and unrestricted validation artifacts because of CC BY-NC 4.0 and Earth Engine account/use constraints.  A narrowly scoped research-only evaluation is not approved. |
| Linked corpus | [Global Flood Database evidence card](../research_corpus/flood/2021_tellman_global-flood-database.md) and [Flood options](../research_corpus/flood/2026_theonlymuffinbot_flood-options.md). |
| Decision needed | Owner must either reject it entirely or document a compatible, project-specific research-only use that neither violates CC BY-NC 4.0 nor enters released artifacts.  Select a permissively usable independent extent-validation alternative before a flood acceptance claim. |

## GTSR — Global Tide and Surge Reanalysis

| Field | Record |
|---|---|
| Stable product ID / version | **GTSR** (Muis et al. 2016): GTSMv2.0 storm-surge reanalysis forced by ERA-Interim plus FES2012 tide simulations.  The provider lists global daily maxima and return periods at [4TU DOI 10.4121/uuid:b6dd86f4-b182-4ad8-9bbd-e757bb8bd3c0](https://doi.org/10.4121/uuid:b6dd86f4-b182-4ad8-9bbd-e757bb8bd3c0).  This is a distinct legacy product, not CoDEC/GTSMip/GLOSSIS. |
| Publisher / landing page | Deltares / GTSM public documentation: [GTSM applications and data availability](https://publicwiki.deltares.nl/spaces/GTSM/pages/201033103/Applications); deposit linked above. |
| Citation | Muis, S., et al. (2016), “A global reanalysis of storm surges and extreme sea levels,” *Nature Communications*, 7, 11969, [doi:10.1038/ncomms11969](https://doi.org/10.1038/ncomms11969).  Cite the exact deposit/version and access date if selected. |
| Access / authentication / terms | Deltares describes the daily maxima and return-period artifact as openly available through its DOI.  The article separately notes a 1-in-100-year product and says other return periods were available on request for scientific purposes.  The exact deposit terms, artifact completeness, account requirement, and redistribution rights were **not verified here** and must be checked in the deposit before any use. |
| Native coverage, cadence, record | Published coverage is global near-coast tide/surge/extreme-water-level analysis for 1979--2014.  Deltares describes daily maxima and return periods.  The precise coastal point/grid geometry, vertical datum, variables, and file cadence of the selected artifact must come from deposit metadata; do not assume a regular global raster. |
| Update behaviour | This is a fixed historical GTSR product.  Deltares documents successor/different products (CoDEC, GTSMip, GLOSSIS); they are not silent updates.  Pin artifact DOI/version, metadata date, and checksum before a reproducible use. |
| Gaps / uncertainty | The publication reports limited forcing resolution and underestimation of some extremes, especially tropical cyclones.  It does not resolve waves/runup, local defences, vertical land motion, or inland inundation.  GTSR water levels cannot by themselves validate a coastal-inundation map. |
| Possible role — **UNASSIGNED** | Historical coastal water-level benchmark/context only, contingent on artifact-level access/terms confirmation.  It must not serve as independent validation if used to build/calibrate a coastal baseline. |
| Linked corpus | [GTSR evidence card](../research_corpus/coastal/2016_muis_global-tide-surge-reanalysis.md). |
| Decision needed | `Coastal C-02`: accept/reject a named GTSR artifact, resolve access/reproducibility and datum controls, determine whether it is benchmark versus input, and mandate a distinct station/event validation split. |

## GESLA version 3

| Field | Record |
|---|---|
| Stable product ID / version | **GESLA-3**, *Global Extreme Sea Level Analysis version 3*, BODC dataset parts [10.5285/d21a496a-a48e-1f21-e053-6c86abc08512](https://doi.org/10.5285/d21a496a-a48e-1f21-e053-6c86abc08512) and [10.5285/d21a496a-a48f-1f21-e053-6c86abc08512](https://doi.org/10.5285/d21a496a-a48f-1f21-e053-6c86abc08512). |
| Publisher / landing page | GESLA collaboration / British Oceanographic Data Centre: [GESLA project and licence page](https://gesla787883612.wordpress.com/license/). |
| Citation | Haigh, I. D., Marcos, M., Talke, S. A., et al. (2023), “GESLA Version 3: A major update to the global higher-frequency sea-level dataset,” *Geoscience Data Journal*, 10, 293--314, [doi:10.1002/gdj3.174](https://doi.org/10.1002/gdj3.174).  Cite the relevant BODC part, version, and source-agency requirements. |
| Access / authentication / terms | GESLA says access currently requires no authentication, but source records carry several licences.  It says the full data can be freely used for research, while some provider records (including CMEMS) require source-owner permission for consultancy; conditions can be non-commercial, attribution, or combined.  Therefore this is not a single blanket-open licence: station/source-specific reuse must be screened before selection. |
| Native coverage, cadence, record | Quasi-global, higher-frequency tide-gauge observations from multiple agencies, with hourly or higher temporal resolution.  The published v3 description reports 5,199 records and 91,021 station-years, spanning records from 1805--2021; sampling, datum, quality flags, completeness, and end dates vary station by station. |
| Update behaviour | GESLA-3 is a released aggregation, not an operational homogeneous feed.  Research-quality/delayed-mode records can lag by years.  Pin BODC part, GESLA release, station IDs, source-agency metadata, file headers, quality flags, and access date; no assumed rolling-update rule. |
| Gaps / uncertainty | Strong geographic and record-length imbalance; local datum/vertical-land-motion/harbour effects; heterogeneous source QC; missingness; and possible lineage overlap with reanalysis calibration/validation data.  It observes station water level, not coastal-inundation extent/depth. |
| Possible role — **UNASSIGNED** | Candidate calibration or independent water-level validation only after a provenance map and disjoint station/time/event/source-family split.  It is never automatically independent. |
| Linked corpus | [GESLA v3 evidence card](../research_corpus/coastal/2023_haigh_gesla-v3.md). |
| Decision needed | `Coastal C-03`: choose allowed source families/stations; approve licence, datum, QC, retention, and holdout policy; and prevent overlap with selected inputs/model calibration. |

## Copernicus EMS Rapid Mapping

| Field | Record |
|---|---|
| Stable product ID / version | **Copernicus EMS On-Demand Mapping / Rapid Mapping** service.  It is not one versioned global dataset: the stable unit for provenance is an individual activation, Area of Interest, product/map type, release/revision, and source-imagery metadata. |
| Publisher / landing page | Copernicus Emergency Management Service / European Commission: [CEMS data access](https://emergency.copernicus.eu/data/) and [Rapid Mapping product overview](https://mapping.emergency.copernicus.eu/about/rapid-mapping-manual/product-overview/). |
| Citation | Cite the named activation/product and required Copernicus attribution from its metadata.  The service manual is: European Commission Joint Research Centre (2020), *Manual for CEMS Rapid Mapping Products*, [EU Publications Office record](https://op.europa.eu/en/publication-detail/-/publication/9e103afd-fd56-11ea-b44f-01aa75ed71a1/language-en). |
| Access / authentication / terms | CEMS says activation maps/products can be downloaded for preparedness, emergency, and recovery purposes and describes CEMS data as free to access/visualise/download.  Finalised products are published unless classified as sensitive.  Product data can include commercial/VHR source imagery that is generally not publicly available, so use only the released derived map/product after checking activation-level terms, attribution, imagery restrictions, and revision state.  Do not assume raw imagery rights from public map availability. |
| Native coverage, cadence, record | Worldwide but demand-driven, event- and AOI-specific.  The service provides standardised geospatial products within hours to days after an emergency; map class, scale/resolution, acquisition timing, sensor, and semantics vary by activation.  It is not a complete random global coastal-flood catalog nor a continuous water-level series. |
| Update behaviour | Products can have releases/revisions and activation pages can change.  Retain activation code, AOI/product ID, map type, production and image-acquisition dates, revision/release timestamp, download URL, metadata, and checksum. |
| Gaps / uncertainty | Activation-selection bias, variable footprint/semantics, cloud/vegetation/built-surface detection limits, acquisition-time mismatch, and ambiguous flood driver (coastal, riverine, pluvial, or compound) prevent blanket quantitative use.  A delineation/affected-area map is not necessarily a water-level or depth observation. |
| Possible role — **UNASSIGNED** | Event-specific coastal-inundation diagnostic or final-holdout extent validation only after predeclared eligibility, driver attribution, map-semantics, lineage, and independence checks.  It is not a primary forcing or generic training source. |
| Linked corpus | [Rapid Mapping evidence card](../research_corpus/coastal/2026_copernicus_ems_rapid-mapping.md). |
| Decision needed | `Coastal C-04`: approve a fixed public activation set, eligibility and independence rule, permissible map semantics/metrics, and product-level terms before any evaluation. |

## Handoff to the controlled index owner

The controlled [`DATA_AVAILABILITY.md`](../DATA_AVAILABILITY.md) should only
link to this record; it should not promote any entry to `candidate` until the
listed decision is accepted.  The Global Flood Database remains **screened
out**, not conditionally usable.  All other entries remain research leads with
their roles **UNASSIGNED**.
