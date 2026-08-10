# 0002 — Global retrospective tropical-cyclone wind pilot intent

Status: accepted
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decision 0001 accepted
Evidence snapshot: `0ce34fea12f7b04a71a105db4f5a944989f33de0`
Acceptance: 2026-08-10 — Christopher Melhauser, four interactive selections in this task

## Context and corpus evidence

Decision 0001 authorizes one bounded D1 intent and preparation of a proposed
D2--D7 package. The [pilot comparison](../PILOT_PERIL_COMPARISON.md) identifies
tropical cyclone as a conditional path: it has a plausible historical
track/intensity route, but not an accepted independent global wind-footprint
validation route. The [TC evidence synthesis](../research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md)
therefore prohibits treating a track or ERA5 as a complete local-wind truth.

The later records use `D1`--`D7` as the project’s canonical authority.
`TC-01` in earlier evidence cards is an evidence-card shorthand for this same
TC decision lane, not a competing decision process.

## Options considered

1. Start from tropical cyclone, hail, wildfire, drought, coastal inundation,
   or additional evidence work.
2. Use local maximum wind speed, storm track/landfall, rainfall, or coastal
   water level as the initial hazard family.
3. Make the pilot global, regional, or country-specific.
4. Treat it as retrospective historical research, real-time operation, or both.

## Decision and rationale

The owner selected the following **D1 design intent**:

| Field | Accepted intent |
|---|---|
| Peril | Tropical cyclone |
| Endpoint family | Event-level maximum local wind-speed footprint |
| Geographic scope | Global tropical-cyclone basins |
| Time mode | Retrospective historical research |
| Authorization boundary | Decision-design only |

This is a hazard-only intent. It does not include rainfall, waves, storm surge,
coastal inundation, exposure, vulnerability, loss, or a return-period product.
It does not decide wind height, averaging period, units, land/ocean support,
storm-classification rule, data product, grid, schema, baseline formula, or
validation tolerance; those are D2--D7 decisions.

## Validation and uncertainty consequences

Global scope is a domain intention, not a claim of globally validated local
wind. The D2--D7 proposal must distinguish an open-ocean satellite-observed
validation support from any land, high-latitude, inner-core, or unsampled
claim. Complete storms must remain intact across calibration, tuning, and final
evaluation partitions. A successful track or intensity check alone does not
validate the spatial wind footprint.

## Data licence/access consequences

No source is accepted by this record. In particular, IBTrACS remains an
audited lead with unresolved global reuse/redistribution determination, and
any satellite-wind product remains subject to exact collection, access, terms,
lineage, and support review. This record does not authorize credentials
acceptance, data retrieval, cache creation, or persistent artifacts.

## Implementation boundary

Allowed: prepare and review the proposed TC D2--D7 package in
[Decision 0003](0003-tc-wind-pilot-package-readiness.md) and conduct
public-landing-page, terms, and metadata evidence checks.

Not allowed: select or download data, finalize a numeric grid or schema, add a
science stage, generate a TC footprint, use ERA5 as wind truth, add ML, or make
operational, stochastic-catalogue, return-period, land-wind, or global
validation claims. Those actions require a compatible accepted D2--D7 package.
