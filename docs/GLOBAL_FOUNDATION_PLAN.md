# Global Foundation plan

Status: GF0/GF1/GF2/GF3 governance and GF4-A synthetic rehearsal accepted;
[GF4-A control record](GF4_A_SYNTHETIC_REHEARSAL.md) passed; H01 research design
accepted with a hard pre-execution hold
Date: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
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
      |- GF1 source-agnostic global variable ontology (accepted governance; Decision 0007)
      |- GF2 comparative reanalysis/source-role selection (accepted governance; Decision 0008)
      `- GF3 descriptive-dependence and regionalization governance (accepted)
          `- GF4-A synthetic/no-primary-data protocol rehearsal (accepted; record passed)
    [GF1 + GF2 + GF3 accepted] -> GF4-DP-01 review-package preparation
        (Decision 0009)
        -> H01 research design accepted (Decision 0010; hard pre-execution hold)
        -> separate execution manifest completed and explicitly owner-approved
        -> any permitted H01 controlled study, results, and independent review
    [those later evidence gates complete] -> GF5 Global Context Contract and evidence handoff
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
| GF4-A | Synthetic protocol/reproducibility rehearsal | [Passed control record](GF4_A_SYNTHETIC_REHEARSAL.md): manifest/chunk/tile, split, multiplicity, resume, and sparse-safety process checks with demonstrably synthetic, no-primary-data inputs only | Data retrieval, scientific result, source promotion, cache, schema, pipeline, or peril work |
| GF4-DP-01 | Controlled data-bearing research-analysis package | [H01 review package](GF4_DP_01_REVIEW_PACKAGE.md) is accepted as a research design by [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md), but remains under a hard pre-execution hold until a separate [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) is complete and explicitly owner-approved. Candidate sources retain H01-scoped design roles only. | Provider-terms or credential acceptance, requests, retrieval, cache creation, numerical analysis/results, production cache, science stages, a numeric output grid, schema, pipeline, GF5, or peril work |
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
| B: design review | Terms/lineage; validation/leakage; independent science review | Data inventory, Global Foundation documents | GF1/GF2/GF3 governance accepted; no product/source/terms conclusion accepted |
| C: GF4 | GF4-A [synthetic control record](GF4_A_SYNTHETIC_REHEARSAL.md) passed; H01 design documentation and execution-manifest review only | GF4-A used only demonstrably synthetic, no-primary-data fixtures; integrator owns package/docs | H01 design is accepted but held; a separate execution manifest must be complete and explicitly owner-approved before any execution. No primary data, requests, retrieval, cache, analysis/result, config, schema, pipeline, or shared-code edit; Decision 0011 is the sole owner-only account/terms exception |
| D: scale-in | Peril model, validation, contract/docs owners | Shared constants/schemas/orchestrator | Compatible D2--D7 package accepted |

Every agent has exclusive file ownership. The integrator is the sole writer for
shared indexes, data inventory, decisions, methodology, plans, constants,
schemas, CI, and dependencies.

## Current state and next work

GF0 is accepted through [Decision 0004](decisions/0004-global-foundation-resequencing.md),
GF3 descriptive governance through [Decision 0005](decisions/0005-gf3-descriptive-dependence-governance.md),
GF4-A through [Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md)
with its [passed control record](GF4_A_SYNTHETIC_REHEARSAL.md),
GF1 governance through [Decision 0007](decisions/0007-gf1-global-variable-governance.md),
and GF2 governance through [Decision 0008](decisions/0008-gf2-global-source-role-governance.md).
[Decision 0009](decisions/0009-gf4dp01-package-preparation-authorization.md)
authorized documents-only preparation of the
[GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md), and
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts its
research design with a hard pre-execution hold. Decision 0011 permits only
Christopher Melhauser's Earthdata account/terms review. The owner accepted the
separate [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) on 2026-10-04,
which authorizes Stages A--C only; the next gates are the Stage C gate and then
the owner's separate Stage D go-ahead. H01 design acceptance
does not approve data access, terms, credentials, requests, retrieval, cache,
analysis/results, a global source/product, grid, schema, pipeline, GF5, or
peril work.

Every later regional/peril package must use the
[PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) to state which shared
context roles are relevant, which are excluded, and which cross-peril
relationships remain diagnostic only.
