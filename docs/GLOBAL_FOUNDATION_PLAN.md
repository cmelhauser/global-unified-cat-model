# Global Foundation plan

Status: GF0 accepted; GF1--GF3 owner-review package ready; no acceptance yet
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Decision boundary: accepted [Decision 0004](decisions/0004-global-foundation-resequencing.md)

## Purpose

The project will establish a shared, global physical-context and dependence
research foundation before choosing a regional/peril-specific implementation
path for every current in-scope peril. This corrects the former pilot-first
sequencing without revoking the accepted TC design intent in Decision 0002.

The first output is a reproducible research framework and, only if separately
authorized, a descriptive climate-state/dependence atlas. It is not a global
hazard generator, a universal correlation matrix, a causal model, a production
feature cache, or an authorization to retrieve primary data.

## Sequencing

    GF0 charter and sequencing
      -> GF1 source-agnostic global variable ontology
      -> GF2 comparative reanalysis/source-role selection
      -> GF3 dependence-research and regionalization protocol
      -> GF4 disposition: controlled research-data package only if separately accepted
      -> GF5 Global Context Contract and evidence handoff
      -> one peril-local D1-equivalent intent and D2--D7 package
      -> validated regional/peril models
      -> D10 generative multi-peril dependence and UQ

D10 remains the future decision for a probabilistic/generative multi-peril
dependence model. GF3 is deliberately descriptive and hypothesis-led; it does
not select a copula, covariance model, or joint event generator.

## Work packages and exit criteria

| ID | Work package | Required result | Does not authorize |
|---|---|---|---|
| GF0 | Charter | Purpose, historical boundary, all-peril scope, exclusions, and this decision order | Data retrieval, a model, a grid, or an implementation stage |
| GF1 | Variable ontology | Source-agnostic all-peril physical-hypothesis matrix, physical rationale, support, roles, confounders, and leakage/prohibited-role rules | A selected data product, feature cache, or universal predictor list |
| GF2 | Reanalysis/source comparison | Role-specific comparison and provenance policy with exact vintage, lineage-DAG, terms, and pairwise-independence fields for reference, sensitivity, specialist, and observation layers | A reanalysis as universal truth or independent validation |
| GF3 | Dependence and regionalization protocol | Pre-registered `GF3-H-ID` estimands, anomaly/trend/season treatment, blocking/purge, tail and multiplicity safeguards, regional crosswalk ledger, and UQ | A raw global correlation matrix, causal claim, or generative dependence distribution |
| GF4 | Controlled research-analysis package | Accepted source terms/lineage, manifests, chunked/tiled analysis plan, and retention policy | Production cache, science stages, or a numeric output grid |
| GF5 | Global Context Contract | Versioned handoff of accepted shared semantics and evidence limits to later peril-local packages | Peril method selection or an all-peril correlation claim |

## Scientific design principles

1. Use a layered substrate. A common atmospheric reanalysis may provide
   physical context; a second reanalysis tests structural sensitivity; land,
   ocean, precipitation, and soil products have specialist roles; independent
   regional observations validate peril-specific claims.
2. Preserve native spatial/temporal support. A later analysis crosswalk is not
   a production-grid decision, and no dense global cubes are permitted.
3. Begin with physical hypotheses and event systems. Do not mine every
   variable-pair correlation and infer a relationship from its p-value.
4. Remove or condition on seasonality and report both trend-sensitive and
   detrended results. Climate dependence can change through margins,
   dependence, or both.
5. Validate associations by time, climate regime, region, and source. Random
   pixel/day splits are prohibited.
6. Treat conditional independence after shared drivers as the default. Add a
   residual cross-peril edge only after mechanism, support, lineage, stable
   blocked validation, tail diagnostics, and uncertainty evidence are present.
7. Move from global shared context to regional response models with partial
   pooling; never force a single worldwide peril-response coefficient.

## Evidence base

The first foundation evidence is in the shared corpus: ERA5
(Hersbach et al., 2020), ERA5-Land (Muñoz Sabater et al., 2021), MERRA-2
(Gelaro et al., 2017), JRA-3Q product documentation, the compound-event
typology (Zscheischler et al., 2020), causal-discovery guidance (Runge et al.,
2019), and spatial-extremes guidance (Huser and Wadsworth, 2022). See
[GLOBAL_FOUNDATION_EVIDENCE_SYNTHESIS.md](GLOBAL_FOUNDATION_EVIDENCE_SYNTHESIS.md)
and the [literature index](literature_review.md).

## Parallel agent waves

| Wave | Parallel lanes | Integrator-only files | Stop condition |
|---|---|---|---|
| A: evidence | Variable/driver ontology; reanalysis comparison; dependence methods; regionalization/teleconnections | Plan, methodology, indexes, decision records | Evidence cards/audit memos complete |
| B: design review | Terms/lineage; validation/leakage; independent science review | Data inventory, Global Foundation documents | GF1--GF3 owner-review package ready |
| C: GF4 proposal | Chunked-analysis feasibility; statistical protocol; reproducibility review | Global Foundation documents and proposed decision package only | Exact GF4 package accepted or declined; no config, schema, pipeline, or shared-code edit |
| D: scale-in | Peril model, validation, contract/docs owners | Shared constants/schemas/orchestrator | Compatible D2--D7 package accepted |

Every agent has exclusive file ownership. The integrator is the sole writer for
shared indexes, data inventory, decisions, methodology, plans, constants,
schemas, CI, and dependencies.

## Current state and next work

GF0 is accepted through [Decision 0004](decisions/0004-global-foundation-resequencing.md).
The all-peril GF1--GF3 package is now ready for owner review in
[GLOBAL_FOUNDATION_OWNER_REVIEW.md](GLOBAL_FOUNDATION_OWNER_REVIEW.md): it
contains the source-agnostic variable/physical-hypothesis matrix,
source-role/lineage comparison controls, and dependence/regionalization
protocol. The next action is to accept, revise, or defer GF1, GF2, and GF3,
then review the separately requested
[GF4 controlled-study package](GF4_CONTROLLED_STUDY_PACKAGE.md). A controlled
numerical correlation study remains a later, separately approved GF4 decision.

Every later regional/peril package must use the
[PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) to state which shared
context roles are relevant, which are excluded, and which cross-peril
relationships remain diagnostic only.
