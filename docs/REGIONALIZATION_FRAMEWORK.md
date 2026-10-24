# Regionalization framework

Status: GF1/GF2/GF3 governance accepted; H01 research design accepted with a
hard pre-execution hold; non-authorizing
Date: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot

## Purpose and boundary

This framework describes how GUCM-H can move from globally comparable physical
context to regional, peril-specific research without treating the world as one
homogeneous domain. It is a design input for GF3 in the accepted Global
Foundation sequence, not a selected regional model, data product, grid,
schema, or implementation authorization.

GF1/GF2/GF3 are accepted governance; GF5 remains unaccepted. Neither those
governance decisions, the synthetic-only GF4-A rehearsal, nor H01 design
acceptance under [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
authorizes provider terms, credentials, requests, data retrieval, cache
creation, numerical analysis/results, a grid, schema, pipeline, or science
code. H01 is under a hard pre-execution hold pending a separate completed,
explicitly owner-approved
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md). Candidate sources have
H01-scoped design roles only, not global product selection. Any future use
still requires the applicable accepted source and peril-specific decision
package.

The framework has two distinct jobs:

1. Make global driver and association research comparable at an explicitly
   declared support.
2. Carry only the supported context into regional/peril research, where hazard
   definitions, inputs, validation, and uncertainty remain peril-specific.

It must not be used to infer a universal hazard partition, universal correlation
coefficient, causal relationship, or cross-peril dependence distribution.

Use this framework together with the
[all-peril dependency map](PERIL_DEPENDENCY_MAP.md): the map specifies why a
given peril/interface needs a layer and what endpoint/validation boundaries
regionalization may not erase.

## Governing principles

- **Layered, not universal.** Tropical-cyclone basins, hydrographic catchments,
  hydroclimatic regimes, biomes, coast types, observation footprints, and
  administrative areas answer different questions. They remain distinct layers
  in a crosswalk, not one global partition.
- **Process before convenience.** Choose a layer because it represents an
  identified process, support, data-availability constraint, or validation
  stratum; do not choose it only because a source ships with those polygons.
- **Native support before aggregation.** A regional label does not increase the
  spatial or temporal information content of a reanalysis, satellite, gauge, or
  event product. Record all transformations and coverage loss.
- **Regional evidence before transfer.** A globally available driver or source
  may be unsupported, biased, or unvalidated in a particular region. A later
  peril package must test transfer rather than assume it.
- **Administrative boundaries are reporting aids.** Country and subnational
  layers may support communication, access review, or reporting, but are not
  presumed physical regions, validation blocks, or hazard boundaries.
- **No accidental dependence claim.** Shared membership in a climate regime or
  common driver is a conditioning hypothesis. It is not evidence that two
  hazards are independent, co-occurring, or governed by a selected joint
  distribution.

These boundaries are consistent with the shared compound-event evidence, which
distinguishes preconditioned, multivariate, temporal, and spatially compounding
events rather than collapsing them into one dependence type
([Zscheischler et al. (2020)](research_corpus/shared/2020_zscheischler_compound_event_typology.md)).

## Layer taxonomy and crosswalk

Every future global-to-regional study must name the layer or combination of
layers it uses. The following taxonomy is a research checklist, not a selected
set of polygons or a required map product.

| Layer | What it represents | Typical valid use | Invalid shortcut |
|---|---|---|---|
| Global physical support | Land, ocean, coast, elevation/terrain class, latitude band, or native-source coverage | State which parts of a source can support a claim | Treating a global grid or land mask as a regional hazard model |
| Process domain | TC basin, catchment/network, convective environment, fire-weather domain, drought process domain, or coastal segment | Event definition, physical stratification, and holdout grouping | Substituting a process label for an observed hazard endpoint |
| Climate or hydroclimatic regime | Seasonal circulation, moisture/temperature balance, storm-track, or other physically justified regime | Conditional association and transfer-stability analysis | Assuming a regime has one universal peril response |
| Biome, ecoregion, land cover, or fuel context | Ecological/fuel and land-surface controls | Wildfire and some drought/flood stratification | Using it as an independent validation source |
| Coastal setting | Coastal segment, tide regime, storm regime, wave climate, vertical-datum context, or morphology where evidenced | Coastal validation and regional pooling | Treating a coastal segment as proof of inundation transferability |
| Observation and data-support regime | Sensor era, station network, radar coverage, satellite sampling, gauge availability, or product mask | Validation eligibility, uncertainty, and abstention | Treating missing coverage as zero hazard or a negative example |
| Administrative/reporting geography | Country, state/province, or managed area | Reporting, governance, and data-access review | Treating political borders as physical homogeneity or independent spatial blocks |

The crosswalk must permit many-to-many membership. For example, a coastal
catchment can belong simultaneously to a hydrological basin, a climate regime, a
coastal segment, an observation regime, and one or more administrative areas.
Membership does not imply equal-area influence, causal priority, or permission
to aggregate incompatible variables.

### Minimum crosswalk metadata

Before a regional layer is used in an accepted analysis, its documentation must
record at least:

| Field | Required statement |
|---|---|
| Region-set identifier and version | Stable identifier, publisher/source, release date, and immutable asset or geometry reference where available |
| Layer and purpose | One taxonomy layer above and the physical, observation, or reporting question it answers |
| Geometry/support | CRS, boundary convention, antimeridian/polar handling, coastal/river-network handling, and native support |
| Time validity | Whether boundaries, classifications, data coverage, or membership change over time and how the applicable version is selected |
| Membership semantics | Within, intersects, weighted overlap, upstream/downstream relation, nearest segment, or another declared relation; include any coverage threshold |
| Transform | Resampling, aggregation, masking, interpolation, area/length/observation weighting, and treatment of partial cells or records |
| Data and licence provenance | Source/terms URL, review date, attribution, version, access restriction, and manifest fields required before use |
| Intended and prohibited use | Conditioning, descriptive stratum, holdout unit, reporting only, or another declared role; state what it cannot validate or infer |
| Known limitations | Boundary uncertainty, small-sample regions, observation gaps, changing classifications, and transfer limitations |

This is a documentation contract only. It does not create a machine-readable
schema or set a production output grid.

### Crosswalk ledger and operator order

Every relationship needs role-separated layers for its process unit,
conditioning stratum, spatial holdout, observation-support regime, and
reporting geography. One region set may serve more than one role only when the
role-specific justification and resulting leakage risk are explicit.

Record the ordered ledger from native source support through temporal
aggregation and quality control, spatial intersection/weighting, and regional
summary. These operations need not commute. A future study must preserve the
ledger version, assess plausible boundary/crosswalk perturbations, and state
whether a changed layer alters the estimand, support, or only the report.

## Versioning and change control

Regionalization is a structural modelling choice and must be reproducible.

1. Assign a version to every region set and crosswalk. Preserve the publisher,
   release/edition, geometry or source checksum when available, retrieval/as-of
   date, and any local correction separately.
2. Never silently replace a boundary, taxonomy, data mask, or observation-era
   classification. A replacement needs a new version, a change note, and a
   comparability assessment.
3. Preserve native membership before any model-specific aggregation. A later
   model may add a derived regional feature, but it must cite both the source
   region set and the transformation version.
4. Keep historical changes explicit. Examples include altered station networks,
   satellite/sensor eras, changing administrative boundaries, evolving land
   cover, and mutable reanalysis releases.
5. Give the future Global Context Contract a compatibility rule: a peril result
   identifies the exact region-set and crosswalk versions it used, and may not
   be compared or pooled with an incompatible version without a documented
   mapping.

## Data support and global-variable use

A common reanalysis or observation source is a candidate physical-context input,
not a universal regional truth. The existing ERA5 evidence requires collection,
variable, aggregation, revision, and independent-validation boundaries to be
chosen before use
([Hersbach et al. (2020)](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md)).
The same rule applies to every candidate reanalysis family and derived index.

For each global variable considered in regional research, record:

- physical definition and a pre-specified hypothesis for why it may be relevant;
- source role: conditioning, input/forcing, uncertainty sensitivity, diagnostic,
  calibration, or independent validation;
- native spatial/temporal support, vertical level, units, final/preliminary
  state, revision policy, and missing-data/quality masks;
- regional transform, lag/window, anomaly or seasonal treatment, and whether
  the transform can be applied consistently across eras;
- overlap with hazard labels, calibration records, and validation records; and
- the regions where the variable is unsupported, too coarse, or must remain
  diagnostic-only.

Reanalysis-conditioned work may not claim that the same reanalysis independently
validates the resulting peril model. This is especially material for sub-grid
hazards such as hail and TC inner-core wind, whose evidence cards retain strong
scale and observing-system limits
([Allen & Tippett (2020)](research_corpus/hail/2020_allen_understanding-hail-earth-system.md),
[TC ERA5 conditioning evidence](research_corpus/tc/2020_hersbach_era5-global-reanalysis.md)).

## Validation and holdout design

Regionalization must be evaluated as part of the method, not treated as a fixed
preprocessing detail. A later study or peril package must pre-specify nested,
meaningful holdouts:

| Question | Minimum holdout/stratification expectation |
|---|---|
| Temporal transfer | Hold out complete seasons, years, events, or observing-system eras; do not randomly split adjacent timestamps |
| Spatial transfer | Hold out coherent regions, catchments, basins, coast segments, or station groups; do not rely on neighbouring-cell splits |
| Event integrity | Keep complete storms, fires, flood events, drought episodes, and compound episodes intact across fitting and evaluation |
| Source independence | Hold out source families or records that share observations, calibration, transformations, or event use with model inputs |
| Regional heterogeneity | Report performance and coverage by every layer that materially changes the target, observation process, or transfer claim |
| Unsupported areas | Report abstention or unsupported status; never encode absent observations or outside-support areas as zero hazard |

Temporal blocking must include a declared purge/embargo at least as long as the
relevant lag, accumulation, declustering, and parent-event window. Fit
regionalization, transforms, and related preprocessing only in the development
chronology; assess crosswalk-version and boundary perturbations as structural
sensitivities.

Peril-specific evidence reinforces these requirements. Coastal regional-frequency
work calls for complete station, time, storm, and regional holdouts and an
explicit fallback for non-homogeneous regions
([Collings et al. (2024)](research_corpus/coastal/2024_collings_global-regional-frequency-analysis.md)).
Wildfire evidence requires time and ecoregion/biome blocking
([Di Giuseppe et al. (2024)](research_corpus/wildfire/2024_di-giuseppe_global-seasonal-fire-danger.md)).
Flood evidence requires event and spatial blocking while keeping riverine,
pluvial, coastal, and TC-rainfall pathways distinct
([Flood candidate options](research_corpus/flood/2026_theonlymuffinbot_flood-options.md)).

## Dependence, stability, and uncertainty

Global correlation research should produce a regionalized descriptive evidence
base, not a single global number. Before any data-bearing numerical analysis,
the accepted GF3 governance requires:

1. the unit of analysis: event, time block, basin/catchment/coast segment,
   region aggregate, or other explicitly supported unit;
2. anomaly, seasonality, trend, lag, and declustering treatment;
3. candidate association measures and why they match the question, including
   how tails, nonlinear associations, and unequal sampling are handled;
4. spatial and temporal dependence controls, block resampling/interval method,
   multiplicity policy, and null comparison;
5. stability checks across region-set versions, reanalysis/source families,
   historical eras, observation regimes, and plausible boundary choices; and
6. the distinction between shared-driver association, physical coupling,
   co-occurrence, and a later probabilistic dependence model.

Required uncertainty reporting includes region-boundary sensitivity, source and
revision sensitivity, observation/coverage bias, spatial and temporal transfer,
small-sample regions, non-stationarity, and correlation-estimation uncertainty.
A change in a regional boundary or assignment rule is a structural sensitivity,
not a cosmetic map update.

If a relationship is unstable or unsupported in a region, the fallback is to
report it as unsupported or diagnostic-only, use a separately justified local
analysis, or defer the regional claim. It is not permissible to pool the region
into a global estimate solely to obtain a more precise-looking result.

## Sparse and native-support safeguards

- The sparse **(rows, cols, vals)** rule continues to govern future hazard
  events. Regionalization must not turn sparse event storage into a dense global
  cube.
- This framework does not select a numeric grid. Future driver studies may work
  at documented native support, tiled support, or region summaries; production
  grid identity remains a later technical decision.
- Any later global analysis must use chunked/tiled or streaming reductions and
  record its support, masks, transforms, and aggregation weights. It may not
  materialize a dense global time-by-variable-by-region cube merely to compute
  associations.
- A region boundary or mask is not an observation. Store or reference it with
  provenance and apply it only through a declared transform.
- High-occupancy, persistent hazards require explicit chunking or abstention
  rules before a regional event product is implemented.

## Decision boundary and acceptance gates

### GF3 — accepted regionalization and dependence governance

Decision 0005 accepts this research governance because it names:

- the global questions and candidate associations to investigate;
- the allowed layer types, their intended roles, and no-universal-partition
  rule;
- the crosswalk metadata requirements and versioning policy;
- planned data-support, lineage, native-support, and no-leakage checks;
- temporal/spatial/event holdout, stability, uncertainty, multiplicity, and
  fallback rules; and
- the boundary between descriptive driver research and later peril-specific
  model selection.

GF3 does **not** select a reanalysis product, authorize data retrieval or code,
choose a production grid, accept a regional hazard method, or fit a joint
cross-peril dependence distribution.

### GF5 — proposed global-foundation handoff gate

GF5 may accept a reusable Global Context Contract only after GF1/GF2 governance
is accepted through Decisions 0007/0008, the accepted GF3 governance is
satisfied, the H01 design accepted in Decision 0010 has cleared its hard
pre-execution hold through a completed, explicitly owner-approved execution
manifest, and any later controlled study plus independent review has
established:

- versioned region layers/crosswalks with source and terms provenance;
- explicit supported/unsupported regions for each permitted variable/source role;
- documented stability and sensitivity results, including non-transferable
  relationships and abstention/fallback conditions;
- the approved use of each layer in later peril packages: conditioning,
  descriptive stratum, holdout unit, or reporting only; and
- a clear statement that a later D2--D7 package still must define its own
  endpoint, inputs, independent validation, uncertainty, grid/schema, and
  physics/statistics baseline.

Decision 0006's synthetic GF4-A rehearsal and H01 design acceptance provide
none of the data-bearing evidence above while the execution hold remains in
place. GF5 is a handoff gate, not a hazard-model or multi-peril-dependence
acceptance.
The existing later integration decision remains the place for any generative
cross-peril dependence/UQ proposal after compatible, validated peril catalogs
exist.

## Required regional/peril handoff

Any later regional/peril package that invokes this framework must state:

1. the exact Global Context Contract and region/crosswalk versions used;
2. which layers are conditioning, stratification, holdout, reporting, or
   explicitly excluded;
3. the native-support and transformation rule for every shared variable;
4. the region-specific validation source, lineage verdict, and unsupported-area
   handling;
5. expected transfer limits and the criteria for regional fallback or abstention;
   and
6. which shared-driver or co-occurrence statements are out of scope.

No regional/peril implementation is authorized by satisfying this documentation
checklist alone.

## Evidence basis

- [Zscheischler et al. (2020) — compound-event typology](research_corpus/shared/2020_zscheischler_compound_event_typology.md): explicit dependence categories and an auditable conditioning contract.
- [Hersbach et al. (2020) — ERA5 global reanalysis](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md): reanalysis provenance, revision, scale, and validation boundaries.
- [Allen & Tippett (2020) — hail in the Earth system](research_corpus/hail/2020_allen_understanding-hail-earth-system.md): heterogeneous observing systems and regional non-stationarity.
- [Flood candidate options](research_corpus/flood/2026_theonlymuffinbot_flood-options.md): process boundaries, catchment transfer, and spatial/event validation separation.
- [Di Giuseppe et al. (2024) — global seasonal fire danger](research_corpus/wildfire/2024_di-giuseppe_global-seasonal-fire-danger.md): biome/ecoregion and temporal blocking.
- [Collings et al. (2024) — global regional-frequency analysis](research_corpus/coastal/2024_collings_global-regional-frequency-analysis.md): physically coherent regional pooling, station/storm/region holdouts, and fallback for inhomogeneity.
- [Stalhandske et al. (2024) — climate-consistent multi-hazard construction](research_corpus/shared/2024_stalhandske_multihazard_climate_consistency.md): common conditioning provenance without importing exposure or loss scope.
