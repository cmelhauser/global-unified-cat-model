# 0003 — Proposed TC wind-pilot D2--D7 package and readiness gates (paused)

Status: proposed; paused pending all-peril GF5 handoff
Readiness: not acceptance-ready; the H01 research design is accepted but under
a hard pre-execution hold, while GF5 and D4/D5/D7 evidence/terms gates remain
open. GF1/GF2/GF3 governance and synthetic GF4-A do not advance this package;
Decision 0010 does not authorize H01 execution.
Date: 2026-08-10
Note 2026-10-22 (the proposal and its no-go assessment are unchanged): the owner
accepted the H01 execution manifest on 2026-10-04; Stage A and B are complete,
Stage C (data) is in progress with OISST and MERRA-2 verified and ERA5
outstanding, Stage D is held; see the
[manifest](../GF4_DP_01_EXECUTION_MANIFEST.md).
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decisions 0001, 0002, and 0004--0010 accepted; H01 execution
manifest completion/explicit owner approval, any later study evidence and GF5
required before resumption
Evidence snapshot: 56c8aeaf013897d40e40ccdb1e647b58c12db882
Acceptance: pending

## Purpose and non-authorization

This is the proposed D2--D7 package for the accepted D1 intent in
[Decision 0002](0002-global-retrospective-tc-wind-pilot-intent.md). It is a
transparent **no-go** assessment, not an implementation authorization. It
identifies the smallest defensible retrospective TC wind pilot and the evidence
that must close before the owner can accept it.

The accepted all-peril Global Foundation sequence in
[Decision 0004](0004-global-foundation-resequencing.md) now precedes D2. This
record retains the TC evidence and options, but it is not the active next owner
choice until GF5 has supplied accepted shared-context semantics. The TC branch
must also satisfy its [peril dependency-map](../PERIL_DEPENDENCY_MAP.md)
boundary; it does not define shared context for other perils.

The package is informed by the [TC options](../research_corpus/tc/2026_theonlymuffinbot_tropical-cyclone-options.md),
[global parametric reconstruction evidence](../research_corpus/tc/2018_tan_global-parametric-wind-hazard.md),
[NBS v2 evidence](../research_corpus/tc/2022_saha_nbs-v2-tc-winds.md),
[CYGNSS evidence](../research_corpus/tc/2024_nasa_cygnss-l2-ocean-winds.md),
[ASCAT evidence](../research_corpus/tc/2018_eumetsat_ascat-coastal-winds.md),
[data audit](../data_inventory/tc_hail.md),
[validation pre-specification](../VALIDATION_PRE_SPECIFICATION.md), and
[architecture contract](../ARCHITECTURE.md).

## Current hard gates

| Gate | Why it blocks acceptance | Required resolution |
|---|---|---|
| D2 support boundary | “Maximum wind at each location” does not yet state height, averaging period, units, land/ocean support, event rule, or storage semantics | Owner chooses a support boundary; the proposal below recommends a validation-first ocean path or a separately evidenced all-surface path |
| D4 IBTrACS eligibility | IBTrACS is publicly distributed but its multi-agency global reuse/redistribution conclusion and exact provider/averaging rule remain unresolved | Complete live official-terms review and record the exact version, subset, provider fields, snapshot, and attribution rule |
| D4/D5 independent wind validation | No accepted globally complete independent wind-footprint source exists. Best tracks and ERA5 cannot serve as that validation | Establish an eligible source and a source-lineage verdict; restrict any validation claim to its actual support |
| D7 complete baseline | A global parametric footprint family is evidenced, but a reproducible radius/size, averaging, asymmetry, land, and missingness strategy is not selected | Compare and select one complete non-ML track-to-footprint formulation with uncertainty and fallback |
| D5 tolerance/fallback | A support-aligned final set and baseline are not fixed, so a numerical pass/fail threshold would be arbitrary | Pre-register final storms, metrics, tolerance, no-release action, and fallback without looking at that final set |

## D2 — retained endpoint proposal; decision paused

D1 accepts the endpoint **family**, not its physical definition. After GF5, the
owner must choose one of these paths before D3--D7 can become compatible:

| Path | Candidate endpoint | Evidence consequence | Recommendation |
|---|---|---|---|
| A | Global, ice-free **open-ocean** historical TC event footprints; compare a declared modelled surface-wind quantity only after aggregation to the satellite’s native sample/time support | A conditional independent-validation lead exists, but its coverage is not continuous and cannot prove land, high-latitude, or full-field skill | Recommended first validated slice |
| B | Global **land and ocean** historical TC event footprints | Requires a separate eligible, independent land-wind route, terrain/roughness treatment, and coverage-specific validation plan | Retain as a future expansion; currently blocked |

Whichever path is selected must define all of the following in D2:

- wind height and averaging convention; units and any conversion reference;
- an event-local maximum over a declared final-best-track event window;
- storm inclusion, cross-basin identity, transition, and quality rules;
- historical study period, final-vintage policy, and observing-era treatment;
- sparse storage threshold and the distinct meanings of below-threshold, zero,
  missing, and unsupported; and
- exclusions: non-TC wind, rainfall, waves, storm surge, inundation, exposure,
  loss, operational/as-of claims, future climate, stochastic frequency, and
  return periods.

## D3 — proposed provenance and support contract

The following is a proposed semantic contract only; it selects no grid or
schema writer:

1. Preserve source-native support and transform to a declared WGS84 geographic
   convention, with longitude in `[-180, 180)` and UTC ISO-8601 timestamps.
2. Record `valid_time`, event start/end, source issue/revision time, retrieval
   time, and `as_of` time separately. This pilot is retrospective and must set
   `operational_claim: false`.
3. Record source and output wind units, reference height, averaging period,
   agency/provider, and conversion-rule version. Never silently combine
   1-minute, 10-minute, gust, neutral-equivalent, or unknown-duration winds.
4. Assign one immutable complete-storm ID and one split ID to every fix; no
   storm fragments may cross calibration, tuning, or final evaluation.
5. Require per-source manifests with product/version, DOI/official URL, terms
   URL/review date, attribution, role, lineage, query/subset, native support,
   revision state, SHA-256, retrieval UTC, transform/config hash, parents, and
   controlled retention location. No credentials belong in a manifest or Git.

## D4 — proposed source-role map (not accepted)

| Product/version | Proposed role | Native support and access state | Lineage / independence verdict | Decision boundary |
|---|---|---|---|---|
| [IBTrACS v04r01](https://www.ncei.noaa.gov/products/international-best-track-archive) | Historical storm identity, track, and intensity input; possible calibration source for a separately chosen size relation | Global multi-agency archive; public distribution; product-specific global reuse/redistribution conclusion still unresolved | Dependent input, never independent footprint validation | No promotion or retrieval until exact terms, provider/field, wind-averaging, snapshot, and split rule are accepted |
| [NOAA NBS v2 blended sea winds](https://www.ncei.noaa.gov/products/blended-sea-winds) | Candidate primary external open-ocean field validation only | Global 0.25-degree/six-hourly 10-m-neutral multi-satellite analysis; public service but exact product terms and frozen state require audit | **Provisional** independent candidate pending source/algorithm audit for IBTrACS or shared-calibration overlap | Cannot validate land, gust, continuous-time peak, or finer/full-field claims; exact algorithm, support transform, final events, and tolerance remain unapproved |
| [NASA CYGNSS Level 2 V3.2](https://podaac.jpl.nasa.gov/dataset/CYGNSS_L2_V3.2) | Candidate later-satellite sensitivity / possible secondary validation only | 25-km satellite-native average wind samples, 2018-08-01 onward, about 40°S--40°N; Earthdata Login protected | **Provisional** independent candidate pending algorithm/ancillary lineage audit and strict no-calibration policy | Cannot validate land, high-latitude, gust, continuous-field, or unsampled inner-core claims; exact terms, flags, collocation, and final events remain unapproved |
| [MetOp-A ASCAT coastal CDR v1.0](https://podaac.jpl.nasa.gov/dataset/ASCATA_L2_coastal_CDR) | Direct-sensor diagnostic/sensitivity reference | Global-ocean 12.5-km satellite swaths, 2007-01-01 to 2014-04-01; Earthdata Login plus EUMETSAT credit | Diagnostic by default because NBS lists ASCAT among its input families; non-overlap must be proven for another verdict | Cannot establish a full global footprint, land, gust, or full-event claim; exact quality, rain/ice/land, and collocation policy remain unapproved |
| [ERA5 hourly single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview) | Excluded from the first deterministic baseline; later context-only candidate | Global reanalysis; CDS account/terms required | Not an observation of inner-core or footprint wind; not independent validation | No retrieval or conditioning decision in this package |

Any validation source whose observations, calibration, transformations, or
event use overlap with the baseline must be labelled dependent or diagnostic,
not independent. H*Wind is not proposed as a global route: [NOAA records](https://www.aoml.noaa.gov/hrd/data_sub/wind.html)
that HRD stopped producing it and the revised archive is a private-sector
product.

## D5 — proposed validation and uncertainty design

No global validation claim is proposed for acceptance. If D2 path A and D4 NBS
eligibility are later accepted, the candidate final evaluation is:

- complete storms and time/basin blocks held out from all size/profile fitting,
  model selection, and calibration; a candidate final window is 2019--2023,
  with a development-only period through 2018, but the immutable lists must be
  created only after the source/terms/coverage audit;
- a predeclared spatial, temporal, quality-flag, and wind-support collocation
  rule; model output must be aggregated to NBS's 0.25-degree/six-hourly support
  before scoring and never infer higher-resolution reference values;
- primary event-equal, area-aware MAE/RMSE and signed bias, with secondary
  threshold-exceedance-area, wind-tail, and footprint-coverage diagnostics;
  weighting must prevent satellite sampling density or storm-rich basins from
  dominating;
- strata for basin, latitude, observing era, intensity tail, radius/missingness,
  translation speed, observation quality, coverage, and any land/ocean claim;
- storm/block bootstrap intervals plus structural, parameter, track/intensity,
  radius, observation, collocation, and product-version uncertainty; CYGNSS
  and ASCAT comparisons remain sensitivity/diagnostic evidence until their
  separate lineage verdicts are documented;
- frozen preprocessing/model selection, a numerical tolerance set without
  examining final results, and a documented no-release action.

The fallback for an inadequate result is **not** a weakened global claim: retain
the track/intensity record as input evidence and report that the local-footprint
baseline failed validation. If NBS fails the independence audit, its results are
diagnostic only. No ML, ERA5-as-truth, operational score, or return-period
result is an acceptable fallback.

## D6 — proposed technical-contract boundary

Do not select a numeric grid yet. D6 must later name the grid identifier, CRS,
bounds, cell registration, antimeridian rule, row/column orientation, index and
value dtypes, and version in `scripts/_config.py` only after owner acceptance.

The proposed sparse event semantics are aligned `rows`, `cols`, and `vals`,
with equal lengths, finite non-negative wind values, canonical lexicographic
cell order, and a `max` duplicate-cell operator. Absent cells may mean only
“below the accepted storage threshold”; missing/unknown/unsupported coverage
must remain event metadata rather than be encoded as zero. D6 must set
high-occupancy chunking/abstention behavior and add offline tests that prove no
dense global allocation, including dateline-crossing storms and sparse fallback.

Versioned event, source-manifest, run-manifest, and validation-result schemas
belong under `schemas/v1/` only after acceptance. The TC package does not
define a global ClimateState or dependence model; if GF5 later accepts a Global
Context Contract, D6 must name the exact compatible contract version and
permitted role. RNG is not used for the proposed deterministic historical
replay; the substrate seed is not a scientific RNG policy.

## D7 — proposed baseline family and stage boundary

The only proposed first family is a **deterministic, non-ML, historical
parametric track-to-footprint replay**. It must turn accepted track/intensity
inputs into a declared surface-wind field with one cited radial profile,
translation/asymmetry treatment, radius/size strategy, missing-data policy,
support transformation, and uncertainty alternatives. The global parametric
evidence card documents this family; it does not select its complete formula.

Before D7 can be accepted, the proposal must choose the exact formulation and
parameters, prove its data/terms eligibility, declare an event-level fallback
or abstention for missing/invalid inputs, and pre-register the D5 comparison.
Physics-based downscaling is a later comparator; ML/TC-GEN remains behind D8.

After collective acceptance only, the smallest vertical slice is: immutable
source ingest, complete-storm normalization, deterministic sparse footprint
generation, support-aligned final evaluation, and a no-release-aware validation
report. It excludes ERA5 cache work, stochastic catalogues, return periods,
rainfall/surge, ClimateState/dependence, AWS, and operational output.

## Owner choices needed before acceptance

1. Apply accepted all-peril GF1/GF2/GF3 governance and retain the
   design-accepted [GF4-DP-01 H01 package](../GF4_DP_01_REVIEW_PACKAGE.md)
   under its hard pre-execution hold. Its separate
   [execution manifest](../GF4_DP_01_EXECUTION_MANIFEST.md) must be complete
   and explicitly owner-approved before any H01 study may be considered for
   execution; only later study evidence and GF5 can advance this branch.
   H01 design acceptance does not authorize provider terms, credentials,
   requests, retrieval, cache, analysis/results, a global source/product,
   grid/schema/pipeline, or this D2--D7 package.
2. After GF5, choose D2 path A (validation-first open ocean) or B
   (all-surface, pending land-validation evidence).
3. Then authorize only a targeted public terms/lineage and baseline/radius
   evidence audit, or direct a different scope. This permits no credentials or
   downloads.
4. After that audit, review the complete D2--D7 package, including exact source
   roles, validation support, numerical tolerance, grid, schema, and baseline.

Until those choices are made and the owner accepts a superseding compatible
package, the project remains **not implementation-ready**.
