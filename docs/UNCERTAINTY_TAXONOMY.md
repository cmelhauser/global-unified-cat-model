# Uncertainty taxonomy

Status: Phase 1 reporting framework — no quantitative distributions selected

This taxonomy defines uncertainty categories that every later hazard stage must
state. It is motivated by the corpus evidence on reanalysis uncertainty,
compound-event context, heterogeneous observations, and product revisions; see
[shared ERA5 evidence](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md)
and [compound-event evidence](research_corpus/shared/2020_zscheischler_compound_event_typology.md).

| Category | What must be recorded | Examples in this project |
|---|---|---|
| Hazard definition | Target quantity, support, threshold, units, and exclusions | Hail proxy vs diameter; discharge vs extent; water level vs inundation |
| Observation / measurement | Sensor/report/process bias, coverage, QC, and reporting changes | Radar geometry, satellite cloud gaps, station datum, report density |
| Input / forcing | Product lineage, resolution, update state, missingness, and licence/access status | ERA5 vs ERA5T, gauge adjustment, fire-weather state, product collection |
| Structural | Model family, physical assumptions, event segmentation, and spatial/temporal representation | Track-to-footprint mapping, drought accumulation, tide/surge components |
| Parameter / statistical | Estimated quantities, sampling variability, priors/thresholds, and sensitivity | Frequency/intensity fitting and resampling choices |
| Non-stationarity / dependence | Temporal changes, spatial transfer, shared conditioning, and co-occurrence assumptions | Observing-system evolution, climate conditioning, compound-event context |
| Validation | Source dependence, holdout design, metric choice, and representativeness | Calibration/validation overlap, event split, regime-specific performance |
| Provenance / operations | Version, terms, retrieval, checksum, revision, and reproducibility risks | Rolling archive files, NRT replacement, mutable service products |
| Catalog / computational feasibility | Event duration/clustering, high occupancy, chunking, memory, and sparse fallback behavior | Persistent drought, large wildfire/flood footprints, global event aggregation |

## Peril minimums

| Peril | Minimum categories that cannot be omitted |
|---|---|
| Tropical cyclone | Hazard definition, track agency/era, reanalysis scale, track-to-footprint structure, storm-level validation, provenance |
| Hail | Target threshold, radar/report bias, regional coverage, event aggregation, observing-system non-stationarity, validation lineage |
| Flood | Hazard variable/driver, rainfall/hydrology forcing, model/extent structure, catchment transfer, event/clear-view validation, terms |
| Wildfire | Burned-area/activity definition, satellite observation, fire-weather forcing, segmentation, biome transfer, product lineage |
| Drought | Drought class/window, precipitation/evaporative-demand uncertainty, indicator standardization, temporal non-stationarity, endpoint independence |
| Coastal inundation | Component scope, datum/station/map uncertainty, water-level/inundation structure, AOI/event selection, source/licence provenance |

## Use in decisions and outputs

Every future peril-local (D2--D7) decision record must identify the applicable
categories and whether they are addressed, quantified, held fixed, or
deferred. The governance records 0001--0011 carry the decision template's
generic validation-and-uncertainty section instead. Every validation report links
its observed discrepancies to the relevant categories. No numerical uncertainty
distribution is assumed by this taxonomy; those require pilot-specific evidence
and acceptance. The D5 template in
[PILOT_DECISION_PACKAGE.md](PILOT_DECISION_PACKAGE.md) makes the reporting
fields concrete.
