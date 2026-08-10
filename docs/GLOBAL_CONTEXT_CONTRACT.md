# Proposed Global Context Contract

Status: documentation-only draft; effective only after GF5 acceptance
Date: 2026-08-10

## Purpose

This contract is the future shared handoff from the global research foundation
to regional/peril packages. It defines semantic/provenance requirements without
selecting a grid, source, model, or implementation schema.

## Required contract fields

| Field group | Required content |
|---|---|
| Context identity | Contract version, GF decision IDs, source/product/collection/run, publisher/distributor, role, historical/vintage/as-of policy, terms-artifact ID, and terms review date |
| Variable semantics | Quantity, units, reference/level, aggregation/accumulation, quality flags, missingness, and uncertainty field/method |
| Support | Native CRS/grid/cell support, time/calendar/UTC semantics, domain masks, and analysis-crosswalk transform |
| Conditioning | Reference-time/as-of availability, anomaly baseline/trend/season treatment, climate-mode/regime definition, permitted lag/window, post-event exclusion, and development/final split boundary |
| Regionalization | Region-system ID/version, crosswalk-ledger version and operator order, mask/overlap/area-weighting policy, perturbation sensitivity, and invalid/unsupported-region behavior |
| Peril dependencies | Applicable [PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) section, endpoint/interface exclusions, and cross-peril relationships remaining diagnostic-only |
| Lineage | Versioned source/parent DAG, request/subset, checksums, transform/config/code/environment hashes, target-proxy verdict, and controlled retention locator |
| Analysis estimand | `GF3-H-ID`, mechanism/interface, conditioning set, null/comparator, multiplicity family/outcome, and allowed result classification |
| Validation | Physical hypothesis, role prohibition, pairwise independence/split verdict, purge/block definition, effective support, tail/marginal diagnostic boundary, stability/abstention verdict, and uncertainty scope |

## Invariants

1. Context fields do not claim a peril outcome is observed, generated, or
   independently validated.
2. A source may not serve as input and independent validation without a
   documented lineage/split verdict.
3. A common analysis crosswalk is distinct from the eventual sparse output
   grid. Numeric grid constants remain unselected until a later D6.
4. Context data and derived diagnostics must be chunked/tiled/streamed if
   later authorized; dense global event cubes remain prohibited.
5. A regional/peril decision must name exactly which context-contract version
   it uses, which dependency-map section applies, which variables are
   permitted, and which ones remain diagnostics.
6. A relationship in the dependence atlas is not causal or generative unless a
   later dedicated decision says so.
7. Availability, temporal anchoring, preprocessing, and regionalization fitting
   must not use information beyond the declared development/reference-time
   boundary.

## Acceptance boundary

GF5 may accept this semantic contract only after GF1/GF2 governance is accepted
through Decisions 0007/0008, GF3 is accepted through Decision 0005, and the
H01 design accepted in
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) has first
cleared its hard pre-execution hold through a separate completed, explicitly
owner-approved [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md). Only
then could its exact controlled study be executed and contribute results plus
independent reproducibility review to a later GF5 decision. Design acceptance
does not select a global product: its candidate sources retain H01-scoped
design roles only. It also authorizes no provider terms, credentials, requests,
retrieval, cache, analysis/result, grid, schema, or pipeline. GF5 still does
not select a peril method or authorize an output grid, science stage,
production cache, or a generative multi-peril dependence model.
