# Global Flood Database evidence card for flood validation

**Record type:** source evidence; not a method adoption
**Peril:** flood
**GUCM-H decision supported:** `FLOOD-01` candidate observed-extent validation route and licence gate.

## Citation and access

Tellman, B., J. A. Sullivan, C. Kuhn, A. J. Kettner, C. S. Doyle, G. R. Brakenridge, T. Erickson, and D. A. Slayback (2021), *Satellite imaging reveals increased proportion of population exposed to floods*, Nature, 596, 80–86, doi:[10.1038/s41586-021-03695-w](https://doi.org/10.1038/s41586-021-03695-w). The [Global Flood Database v1 catalog record](https://developers.google.com/earth-engine/datasets/catalog/GLOBAL_FLOOD_DB_MODIS_EVENTS_V1) documents 913 MODIS-mapped events in 2000–2018.

The catalog declares **CC BY-NC 4.0** and Earth Engine requires registration; Earth Engine's free tier is stated for research, education, and nonprofit use. Thus the data is openly discoverable but not an unrestricted production input for an MIT-licensed project without an owner-approved use and distribution assessment. Preserve the collection identifier, export/query, event IDs, and access date for any permitted research validation.

## Data role and method relevance

Each event supplies maximum observed surface-water extent, inundation duration, and cloud-observation fields based on MODIS imagery, with permanent-water information. It is a candidate *validation/context* source for event extent and timing, not calibration truth for discharge and not a source of flood depth.

Retained options are: (1) validate a separately constructed riverine/pluvial candidate against permitted event footprints; or (2) use it only for qualitative case studies and develop another validation source for quantitative acceptance. Neither option is selected and the database must not be embedded in a production catalogue.

## Validation and uncertainty

If allowed, evaluate event-level spatial precision/recall/overlap and timing only in observable areas, stratified by `clear_views`, cloud coverage, permanent water, cause, duration, and geography. Reserve event/time blocks that were not used to tune the candidate model. A missing or cloudy MODIS observation is not dry-ground truth.

The product contains an event-selected subset, not all floods; MODIS resolution/compositing, cloud cover, water classification, event selection, and variable causal attribution create systematic omissions. Those limitations mean it cannot independently validate peak discharge or distinguish riverine from pluvial flooding everywhere.

## Non-adoption gate

`FLOOD-01` must decide whether its non-commercial licence and Earth Engine access conditions are compatible with the intended validation workflow. If not, the project needs another open validation dataset before a quantitative flood baseline is selected.
