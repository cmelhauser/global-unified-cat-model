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
| Context identity | Contract version, GF decision IDs, source/product/version, role, historical/vintage policy, and terms review date |
| Variable semantics | Quantity, units, reference/level, aggregation/accumulation, quality flags, missingness, and uncertainty field/method |
| Support | Native CRS/grid/cell support, time/calendar/UTC semantics, domain masks, and analysis-crosswalk transform |
| Conditioning | Anomaly baseline/trend/season treatment, climate-mode/regime definition, lag/window, and development/final split boundary |
| Regionalization | Region-system ID/version, crosswalk/mask policy, overlap/area weighting, and invalid/unsupported-region behavior |
| Peril dependencies | Applicable [PERIL_DEPENDENCY_MAP.md](PERIL_DEPENDENCY_MAP.md) section, endpoint/interface exclusions, and cross-peril relationships remaining diagnostic-only |
| Lineage | Source/parent products, request/subset, checksums, transform/config/code/environment hashes, and controlled retention locator |
| Validation | Physical hypothesis, role prohibition, source-independence verdict, blocked stability tests, diagnostics, and uncertainty scope |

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

## Acceptance boundary

GF5 may accept this semantic contract only after GF1--GF3 evidence/reviews and
the GF4 disposition are complete. If GF4 was accepted, its controlled study
results/reproducibility review are required; if GF4 was declined, the contract
must state that it is evidence-only. GF5 still does not select a peril method
or authorize an output grid, science stage, production cache, or a generative
multi-peril dependence model.
