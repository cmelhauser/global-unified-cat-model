# Global Foundation GF1--GF3 owner-review package

Status: proposed for owner review; non-authorizing
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0004](decisions/0004-global-foundation-resequencing.md)

## Purpose and decision boundary

This package converts the accepted GF0 sequence into three reviewable design
outcomes. It is intentionally source- and method-neutral: accepting GF1, GF2,
or GF3 would establish research governance only. It would **not** accept a
data product, terms, credentials, primary-data retrieval, numerical study,
grid, cache, schema, peril endpoint, method, validation route, or generative
multi-peril model.

The next owner action is to accept, revise, or defer each of GF1, GF2, and
GF3, then state a separate GF4 disposition. A later dated decision record must
record any accepted outcome. GF5 and every peril-local D2--D7 package remain
blocked until then.

The reviewed [GF4 controlled-study request](GF4_CONTROLLED_STUDY_PACKAGE.md)
separates a no-primary-data protocol rehearsal from the still-blocked,
data-bearing study. It is not an accepted GF4 authorization.

## Evidence and artifacts reviewed

| Gate | Integrated artifact | Key evidence added in this pass |
|---|---|---|
| GF1 | [Global variable ontology](GLOBAL_VARIABLE_ONTOLOGY.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md) | [TC environmental vertical-wind shear](research_corpus/tc/2024_rios-berrios_tc-environmental-vertical-wind-shear.md) and [riverine/coastal flood processes](research_corpus/flood/2023_jafarzadegan_riverine-coastal-flood-modeling.md) |
| GF2 | [Reanalysis selection protocol](REANALYSIS_SELECTION_PROTOCOL.md) and [reanalysis comparison](data_inventory/reanalysis_comparison.md) | [GloFAS v5 reanalysis](research_corpus/flood/2026_ecmwf_glofas-v5-reanalysis.md) and [IMERG V08 transition](research_corpus/shared/2026_nasa_imerg-v08-transition.md) |
| GF3 | [Dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md), [regionalization framework](REGIONALIZATION_FRAMEWORK.md), and [Global Context Contract](GLOBAL_CONTEXT_CONTRACT.md) | [Wilks field-significance safeguards](research_corpus/shared/2016_wilks_field-significance-fdr.md) and [IPCC AR6 regional information](research_corpus/shared/2021_ipcc_ar6_wgi_atlas-regional-information.md) |

The [literature review](literature_review.md) is the required card index.
Current source/product status remains in the controlled
[data-admission state machine](DATA_AVAILABILITY.md#data-admission-state-machine).

## GF1 — proposed all-peril physical-context governance

Accepting GF1 would require every later shared-context proposal to begin with a
source-agnostic physical hypothesis, native support, reference time, declared
lag/window, confounders/strata, target-proxy verdict, and prohibited role. The
following boundaries are mandatory:

| Peril | Permitted shared-context question | Prohibited shortcut |
|---|---|---|
| Tropical cyclone | Basin-, season-, and lifecycle-aware environmental circulation, thermodynamic, and ocean-state conditioning | Reanalysis as inner-core wind/radius truth or independent footprint validation |
| Severe convection/hail | Pre-convective thermodynamic, moisture, shear, and profile context | Environment as observed hail or interchangeable radar/report/satellite labels |
| Flood | Pathway-specific rainfall, antecedent-state, catchment/network, and coastal-interface context | Treating rainfall, discharge, extent, or depth as interchangeable |
| Wildfire | Short fire-weather and longer fuel/land-water preconditioning | Treating fire danger as ignition, spread, perimeter, or burned area |
| Drought | Named water-balance, land-state, snow/runoff, and climate-regime hypotheses by drought type | A universal drought index or reanalysis-derived self-validation |
| Coastal inundation | Component-resolved sea level, tide, surge, wave/setup, and atmospheric/ocean context | Treating water level as inundation or merging TC/flood/coastal outputs |

The mandatory leakage registry preserves as-of availability, complete parent
events/blocks, target-proxy direction, source lineage, development-only
preprocessing, and native-support/crosswalk limits. See the full
[GF1 matrix](GLOBAL_VARIABLE_ONTOLOGY.md#gf1-all-peril-physical-hypothesis-matrix).

## GF2 — proposed source-role and lineage governance

Accepting GF2 would establish a layered role framework, not a preferred
product. A later proposal must name an exact collection/run/release and audit
terms, vintage, native support, lineage DAG, pairwise-independence verdict,
and provenance plan. Valid roles remain context, structural sensitivity,
specialist diagnostic, calibration, and validation only when a documented
non-overlap design supports that claim.

The package records these non-negotiable current warnings:

- ERA5-T and final ERA5 must be separated by finalisation, `product_type`, and
  `expver` policy; ERA5-Land is ERA5-forced and not an independent validator.
- IMERG V07 Final ends in September 2025. Its V08 transition must be re-audited
  before any future proposal; V07 Final includes MERRA-2, GPCC, and
  ERA5-linked lineage.
- GloFAS v5 is ERA5-forced and calibrated/regionalized; its modelled output is
  not independent validation of a result using those parents or calibration
  observations.
- CHIRPS v3 daily-rnl and daily-sat deliveries have distinct parent lineage
  (ERA5 and IMERG Late V07, respectively) and station dependence. They cannot
  become independent validation merely by being a different file path.
- Product-specific intended-use, licence, and version state—including JRA-3Q
  distribution and ESA CCI soil-moisture terms—remain unresolved research
  audit items, not implicit clearance.

The complete source-role control is the
[GF2 protocol](REANALYSIS_SELECTION_PROTOCOL.md#mandatory-gf2-evidence-row-and-pairwise-independence-register).

## GF3 — proposed descriptive dependence and regionalization governance

Accepting GF3 would require a pre-registered `GF3-H-ID` for every relationship:
mechanism/interface, endpoint/event system, native support and crosswalk,
conditioning/lineage, comparator/null, multiplicity family, nested blocked
evaluation, purge/embargo, effective support, uncertainty, and result class.
Allowed result classes are `unsupported`, `exploratory`, and `replicated
descriptive`; none is causal or generative.

The protocol requires:

1. separate raw, seasonal/anomaly-adjusted, trend-sensitive, and
   regime-conditioned estimands;
2. complete event, time, observing-era, climate-regime, and coherent-region
   blocks, with a predeclared purge/embargo;
3. support-aligned association and tail diagnostics with threshold sensitivity,
   block-resampling uncertainty, and an adequate effective sample size;
4. field-significance or false-discovery-rate control by predeclared
   mechanism/interface × measure × lag/window × crosswalk/stratum family; and
5. versioned, many-to-many crosswalk ledgers that keep process, conditioning,
   holdout, observation-support, and reporting layers distinct.

GF3 must not produce a raw global correlation matrix, causal graph, universal
regional partition, copula, or joint event generator. See the
[dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md) and
[regionalization framework](REGIONALIZATION_FRAMEWORK.md).

## Requested owner response

Reply with the following, changing only the choice and any requested revision:

```text
GF1: accept | revise | defer — all-peril physical-hypothesis and leakage governance
GF2: accept | revise | defer — layered source-role, terms, vintage, lineage, and pairwise-independence governance
GF3: accept | revise | defer — descriptive, regionalized, non-causal dependence protocol
GF4: request/review the controlled-study package | defer | decline
```

If all three are accepted, the next bounded task is to write the corresponding
dated decision record(s). The [GF4 request](GF4_CONTROLLED_STUDY_PACKAGE.md)
then identifies the proposed study scope; only an owner acceptance or decline
of an exact package records the GF4 disposition. Prepare the GF5 Global Context
Contract/evidence handoff only after those accepted/resolved GF1--GF3 records
and the GF4 disposition exist. A GF4 request is not permission to retrieve
data until the owner accepts its exact package.

## No-go reminder

Until an accepted GF4 package or accepted GF5 plus compatible peril-local
D2--D7 package says otherwise, do not accept credentials or terms, retrieve
primary data, or create artifacts/caches. An accepted GF4 package can permit
only its exact manifested, non-production descriptive study; it never
authorizes an output grid, schema, peril method, or peril science
implementation. Those actions remain blocked until accepted GF5 plus a
compatible peril-local D2--D7 package. This package is research governance,
not an implementation approval.
