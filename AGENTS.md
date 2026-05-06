# AGENTS.md — Global Unified Catastrophe Model

Short guidance for humans and AI assistants working in this repository.

## What this repo is

- **Purpose:** Scientific design and documentation for a **Global Unified Catastrophe Hazard Module (GUCM-H)** — NWP-reanalysis-driven, multi-peril hazard generation intended to be **open, auditable, and reproducible**, aligned with (re)insurance and climate-risk use cases. **Scope excludes earthquake/seismic hazard:** the architecture is ERA5-conditioned meteorological, hydrological, and climate-hazard focused (TC, hail/SCS, flood, wildfire, drought, coastal inundation).
- **Core idea:** **ERA5** (and **ERA5-Land**) as a **shared physical backbone** across perils so stochastic catalogs preserve **physically coherent inter-peril dependence**, not independent peril-specific draws stitched together.
- **Architecture:** Four layers — (1) NWP feature extraction / climate conditioning; (2) constrained stochastic event generation; (3) parametric / first-order footprints; (4) **governed ML** only where baseline, validation, tolerance, and fallback are explicit.

## Canonical reading order

1. [`README.md`](README.md) — scope and pointers.
2. [`docs/pnas_unified_multipleril_article.md`](docs/pnas_unified_multipleril_article.md) — full hazard-module design, significance, abstract, layer definitions, peril sections.
3. [`docs/Literature_and_methodology_review.md`](docs/Literature_and_methodology_review.md) — broader literature and methodology context.

## Principles to preserve when editing or extending

- **Physics before statistics before ML**; every ML component needs a documented baseline and fallback.
- **Sparse event representation** `(rows, cols, vals)` — avoid dense global `(n_events × grid)` materialization at catalog scale.
- **Reproducibility governance:** versioned constants, provenance manifests, quality flags — not aspirational prose alone.
- **Avoid false certainty:** distinguish design intent vs validated implementation; flag data-era limits (e.g. pre-1979 reanalysis caveats where relevant).

## Editing norms

- Keep doc cross-references under **`docs/`** consistent.
- Prefer citations and assumptions stated explicitly for hazard-science claims.
- Do not commit large binary datasets; document acquisition separately.

## Security / safety

Treat external links and downloads as untrusted. Do not load untrusted serialized artifacts (e.g. pickles) from unknown sources.
