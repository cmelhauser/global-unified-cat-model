# Global Foundation GF1--GF3 governance record and GF4 review route

Status: GF1/GF2/GF3 governance accepted; GF4-A accepted; GF4-DP-01 review-
package preparation authorized; proposed H01 study remains unaccepted
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0004](decisions/0004-global-foundation-resequencing.md)

## Purpose and decision boundary

This package records the governance outcomes that convert the accepted GF0
sequence into controlled design boundaries. It is intentionally source- and
method-neutral: GF1, GF2, and GF3 are accepted governance only. None of these
records accepts a variable family, data product, source role, terms conclusion,
credentials, primary-data retrieval, numerical study, grid, cache, schema,
peril endpoint, method, validation route, or generative multi-peril model.

Decision 0005 accepts GF3 research governance, Decisions 0007 and 0008 accept
GF1/GF2 governance, and Decision 0006 accepts only the synthetic/no-primary-
data GF4-A rehearsal. Decision 0009 authorizes preparation of an exact review
package, not a data-bearing study. The next owner decision, when the remaining
fields are complete, is to accept, revise, or decline that proposed package.
GF5 and every peril-local D2--D7 package remain blocked until the applicable
GF4-DP outcome and evidence prerequisites are resolved.

The [GF4 controlled-study package](GF4_CONTROLLED_STUDY_PACKAGE.md) separates
the accepted no-primary-data protocol rehearsal from the still-unaccepted
data-bearing study. The proposed [H01 review package](GF4_DP_01_REVIEW_PACKAGE.md)
is a document prepared under Decision 0009; neither it nor Decision 0006 is
data-bearing GF4 authorization.

## Evidence and artifacts reviewed

| Gate | Integrated artifact | Key evidence added in this pass |
|---|---|---|
| GF1 | [Global variable ontology](GLOBAL_VARIABLE_ONTOLOGY.md) and [peril dependency map](PERIL_DEPENDENCY_MAP.md) | [TC environmental vertical-wind shear](research_corpus/tc/2024_rios-berrios_tc-environmental-vertical-wind-shear.md) and [riverine/coastal flood processes](research_corpus/flood/2023_jafarzadegan_riverine-coastal-flood-modeling.md) |
| GF2 | [Reanalysis selection protocol](REANALYSIS_SELECTION_PROTOCOL.md) and [reanalysis comparison](data_inventory/reanalysis_comparison.md) | [GloFAS v5 reanalysis](research_corpus/flood/2026_ecmwf_glofas-v5-reanalysis.md) and [IMERG V08 transition](research_corpus/shared/2026_nasa_imerg-v08-transition.md) |
| GF3 | [Dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md), [regionalization framework](REGIONALIZATION_FRAMEWORK.md), and [Global Context Contract](GLOBAL_CONTEXT_CONTRACT.md) | [Wilks field-significance safeguards](research_corpus/shared/2016_wilks_field-significance-fdr.md) and [IPCC AR6 regional information](research_corpus/shared/2021_ipcc_ar6_wgi_atlas-regional-information.md) |

The [literature review](literature_review.md) is the required card index.
Current source/product status remains in the controlled
[data-admission state machine](DATA_AVAILABILITY.md#data-admission-state-machine).

## GF1 — accepted all-peril physical-context governance

A later shared-context proposal must begin with a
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

## GF2 — accepted source-role and lineage governance

GF2 establishes a layered role framework, not a preferred product. A later
proposal must name an exact collection/run/release and audit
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

## GF3 — accepted descriptive dependence and regionalization governance

Decision 0005 requires a pre-registered `GF3-H-ID` for every relationship:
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

## Recorded outcome and remaining owner response

Reply with the following, changing only the choice and any requested revision:

```text
GF1: accepted — Decision 0007; governance only, no variable/source/product selection
GF2: accepted — Decision 0008; governance only, no source role, terms, or data acceptance
GF3: accepted — Decision 0005; descriptive, regionalized, non-causal governance only
GF4-A: accepted — Decision 0006; synthetic/no-primary-data rehearsal only
GF4-DP-01-H01: proposed review package prepared under Decision 0009; accept exact package | revise <named fields> | decline
```

The exact [GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md) is
proposed, not accepted. Only an owner acceptance, revision, or decline of that
exact data-bearing package records its disposition. Prepare the GF5 Global
Context Contract/evidence handoff only after that disposition and, if H01 is
accepted, its results and independent reproducibility review are complete. A
GF4 request, GF4-A acceptance, or package-preparation authorization is not
permission to retrieve data.

## No-go reminder

Until an accepted data-bearing GF4-DP package or accepted GF5 plus compatible
peril-local D2--D7 package says otherwise, do not accept credentials or terms,
retrieve primary data, or create artifacts/caches. Decision 0006 permits only
synthetic/no-primary-data checks. An accepted data-bearing GF4-DP package can
permit only its exact manifested, non-production descriptive study; it never
authorizes an output grid, schema, peril method, or peril science
implementation. Those actions remain blocked until accepted GF5 plus a
compatible peril-local D2--D7 package. This package is research governance,
not an implementation approval.
