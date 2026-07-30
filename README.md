# Global Unified Catastrophe Model — Hazard Module (GUCM-H)

> **Status:** Active development on branch [`v0.0.1`](https://github.com/cmelhauser/global-unified-cat-model/tree/v0.0.1) (package `0.0.1`). Phases 0–2 scaffolding is in place (`gucm/`, six peril skeletons, offline CI). Treat all numerical hazard claims as **design intent** until tagged, validated science releases land. See [`docs/implementation_plan.md`](docs/implementation_plan.md) for the build-out roadmap.

The Global Unified Catastrophe Model — Hazard Module (GUCM-H) is an open, reproducible, multi-peril hazard generation platform built organically from publicly available Numerical Weather Prediction (NWP) reanalysis data. ERA5 (and ERA5-Land) provides a shared physical backbone across all in-scope perils; statistical-dynamical generators, parametric footprints, and **governed** machine learning compose on top of that backbone to produce long-horizon stochastic event catalogs and analytical return-period hazard surfaces suitable for (re)insurance capital modeling, regulatory stress testing, and climate-risk disclosure.

---

## Why this exists

The quantitative core of commercial catastrophe modeling — stochastic event catalogs, parametric intensity footprints, frequency–severity distributions, and their uncertainty characterizations — is built from public data but maintained as proprietary by a small number of vendors. Adjacent fields (seismic hazard via the GEM OpenQuake engine, the U.S. National Seismic Hazard Model; flood via LISFLOOD-FP and Fathom Global; multi-peril analytics via ETH Zürich's CLIMADA) have demonstrated that open, peer-reviewable hazard infrastructure is feasible. The (re)insurance catastrophe modeling industry remains the conspicuous exception. The GUCM-H is a direct attempt to change that — not by reverse-engineering commercial systems, but by building an auditable hazard platform from public data, with NWP reanalysis as the common backbone across perils.

The full scientific rationale is in the draft manuscript:

- [`docs/pnas_unified_multipleril_article.md`](docs/pnas_unified_multipleril_article.md) — *NWP-Driven Organic Hazard Generation for a Global Unified Catastrophe Model* (PNAS-style draft).

The methodology context, peril-by-peril literature review, and reading-list plan are in:

- [`docs/Literature_and_methodology_review.md`](docs/Literature_and_methodology_review.md) — combined literature review and exhaustive methodology plan.

---

## Scientific scope

The GUCM-H is the **hazard module** layer of the broader Global Unified Catastrophe Model. It produces, for each in-scope peril:

1. Calibrated historical event catalogs with source provenance manifests.
2. Regional frequency–severity distributions with quantified credible intervals.
3. Sparse stochastic event catalogs at return periods relevant for (re)insurance capital modeling (target: 100,000 simulated years).
4. Analytical return-period hazard intensity surfaces with propagated uncertainty.

These outputs are designed to be consumed by any vulnerability and financial analytics layer — including the broader GUCM, but not exclusively.

### Perils in scope

Six peril classes, all meteorologically or hydrologically driven, all conditionable on the shared ERA5 backbone:

| # | Peril class | Subcomponents | Primary NWP predictors |
|---|-------------|---------------|------------------------|
| 1 | Tropical cyclone | wind, storm surge, inland flood | SST, 850 hPa vorticity, 200–850 hPa shear, 600 hPa RH, ENSO 3.4 |
| 2 | Severe convective storm and hail | hail (and large-scale wind) | mixed-layer CAPE, CIN, 0–6 km bulk shear, freezing-level height |
| 3 | Riverine and pluvial flood | basin flood, urban pluvial | total/convective precipitation, soil moisture, blocking index |
| 4 | Wildfire | ignition + spread | ERA5-derived FWI components, NDVI anomaly, PDSI |
| 5 | Drought | meteorological / agricultural / hydrological + compound drought–heat | SPI-3/6/12, soil-water index, surface-temperature anomaly |
| 6 | Coastal inundation | sea-level-rise + storm-surge convolution | TC track surge + Kopp et al. (2014) SLR; ERA5 coastal forcing |

### Perils explicitly out of scope

**Earthquake (and the closely related geophysical perils — tsunami and volcanic eruption) is intentionally out of scope.** Earthquake is a major driver of insured and economic catastrophe loss and any complete portfolio risk view must address it. However, earthquake hazard is not driven by atmospheric state and therefore cannot share the ERA5 NWP conditioning backbone that defines this architecture. Embedding it inside the same generation engine would either (i) require a parallel seismic source model whose physics is independent of ERA5 — defeating the architectural rationale for "unified" — or (ii) reduce earthquake to a co-occurrence layer with no physical basis.

The pragmatic position is to leave earthquake to the mature, openly governed seismic-hazard infrastructure already in production use — the **GEM OpenQuake engine** (Pagani et al. 2014; Silva et al. 2020), the **U.S. National Seismic Hazard Model** (Petersen et al. 2020), and the **European Seismic Risk Model** (Crowley et al. 2021) — and to compose with it at the **exposure / loss aggregation stage** rather than inside this hazard generation engine. The earthquake / tsunami / volcanic literature review is preserved in full in `docs/Literature_and_methodology_review.md` Section 3 for completeness and future extensibility.

---

## Architecture (four layers)

1. **NWP feature extraction and climate conditioning.** ERA5 / ERA5-Land (and CMIP6 where relevant) → interpretable, peril-specific environmental predictors. Annual climate-state indices (ENSO, AMO, PDO) condition event frequency in Layer 2 so multi-peril co-occurrence in the stochastic catalog reflects shared climate drivers rather than independent draws.
2. **Physically constrained stochastic event generation.** Statistical-dynamical generators anchored to historical observations and expanded through physically bounded perturbation. Per-peril event frequency is conditioned on the Layer 1 ERA5 climate state — not a static unconditional historical rate.
3. **First-order parametric hazard footprint construction.** The simplest credible parametric model for each peril (Holland-type TC vortex with Kaplan–DeMaria inland decay; sparse MESH75 templates for hail; rainfall-runoff proxies for flood; Rothermel spread for wildfire; etc.) — modeling complexity matched to the decision variable.
4. **Selective, governed ML refinement.** ML is deployed only when **all five** governance components are satisfied: (i) documented physical/statistical baseline, (ii) out-of-sample validation design, (iii) pre-specified error tolerance, (iv) out-of-support detector, (v) fallback rule. Canonical applications: residual bias correction; surrogate emulation of computationally expensive local operators (ADCIRC storm surge, LISFLOOD-FP hydraulic flood); ingredient-based hazard classification.

All peril events, at every stage of stochastic simulation, are stored in a shared **sparse `(rows, cols, vals)`** schema. Dense `(n_events, n_rows, n_cols)` arrays are never materialized; the sparse-safety constraint is enforced by CI tests, not just convention.

The implementation is governed by an explicit pipeline contract:

- **15-stage peril pipelines** (uniform stage numbering across perils; stage 14 reserved for governed ML; stage 15 hazard diagnostics only).
- **Registry-driven orchestration**: perils, stable IDs, and intensity metrics live in a single registry (`gucm/perils/registry.py`).
- **Shared `ClimateState` stream**: every simulated year uses a single per-year climate-state draw derived from the shared ERA5/ERA5-Land backbone; each peril’s stochastic catalog consumes the same stream and records it in manifests.
- **Output/manifest contracts enforced by CI**: sparse event catalogs (`event_peaks.npz`), Stage 11/13 manifests, and Stage 15 RP GeoTIFF metadata have explicit, versioned contracts (see `docs/implementation_plan.md`).

---

## Development branch

| Branch | Role |
|--------|------|
| `v0.0.1` | **Active development** — base all new work here |
| `main` | Stable mirror; lagging until merges from `v0.0.1` |

CI (`.github/workflows/tests.yml`) runs lint, format, and offline pytest on every push and pull request.

## Repository layout

```
global-unified-cat-model/
├── README.md                          ← this file
├── AGENTS.md                          ← guidance for humans + theonlymuffinbot
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── LICENSE
├── CHANGELOG.md
├── pyproject.toml                     ← package metadata; ruff/pytest/mypy config
├── environment.yml                    ← conda/micromamba env (Python 3.11)
├── Dockerfile
├── run_pipeline.py                    ← registry-driven Phase 2 orchestrator
├── .github/workflows/tests.yml        ← offline CI
├── hooks/                             ← pre-commit local hooks (forbidden tokens)
│
├── docs/
│   ├── README.md                      ← docs index
│   ├── pnas_unified_multipleril_article.md
│   ├── Literature_and_methodology_review.md
│   └── implementation_plan.md
│
├── gucm/                              ← shared library (config, schema, ClimateState, ERA5 cache, ML governance)
├── perils/                            ← 15-stage skeletons: tc, hail, flood, wildfire, drought, coastal
├── tests/                             ← offline unit/contract tests (+ fixtures)
│
└── (planned — later phases)
    ├── runs/                          ← run artifacts + manifests (gitignored)
    ├── stochastic/                    ← multi-peril catalog integration
    ├── uq/                            ← uncertainty-quantification outer loop
    └── figures/                       ← generated diagnostics (gitignored)
```

The companion CONUS hail and US hurricane proof-of-concept models — which establish the 15-stage pipeline pattern, the sparse-event architecture, and theonlymuffinbot collaboration workflow — live in separate repositories:

- **CONUS hail (Melhauser 2026a):** [`github.com/cmelhauser/us-hail-cat-model`](https://github.com/cmelhauser/us-hail-cat-model)
- **US hurricane (Melhauser 2026b):** [`github.com/cmelhauser/us-hurricane-cat-model`](https://github.com/cmelhauser/us-hurricane-cat-model)

The GUCM-H reuses their pipeline pattern, lifts CONUS-specific outputs (sparse hail event templates; HURDAT2-calibrated TC track perturbation parameters) into the global model, and extends to perils and regions outside their CONUS domain through the shared ERA5 backbone.

---

## Limitations (read before consuming any output)

These limitations are deliberately surfaced at the top level so that consumers do not mistake them for fine print. They are propagated in detail in the manuscript Limitations section and the implementation plan's risk register.

- **Earthquake out of scope.** As described above, the GUCM-H does not generate seismic events. Pair with an external seismic module at the exposure/loss aggregation stage if needed.
- **ERA5 spatial resolution.** ERA5 is ~31 km — it does not resolve individual convective updrafts, mesoscale TC inner-core structure, or fine-scale topographic effects on wind or flood. Layers 3 and 4 add parametric and ML refinement, but the conditioning uncertainty for sub-synoptic perils is irreducibly larger than for synoptic ones.
- **Pre-1979 ERA5 quality.** ERA5 covers 1940–present, but quality degrades substantially before the modern satellite era (1979). The era-stratified observational uncertainty framework propagates this explicitly; it does not eliminate it.
- **Global ML extrapolation.** Convective-occurrence and wildfire ML components are trained on US-dense observations and extrapolated globally. Geographic cross-validation (ESWD, GFED) constrains performance, but credible intervals widen in proportion to feature-space distance from the training support, and out-of-distribution failure modes may not be fully bounded.
- **TC coupling.** TC wind, surge, and inland flood are forced by the same simulated track but through partially independent physical models; full coupling requires a TC-rainfall model calibrated against observed TC precipitation datasets (a v2.0 priority).
- **Exposure, vulnerability, and financial layers are out of scope.** This is a *hazard* module. The GUCM-H does not include exposure inventories, fragility curves, mean damage ratios, claims-calibrated impact functions, or any policy-condition / treaty / financial-loss logic. No insured-loss number, ground-up loss number, or damage-ratio number is produced. The composition pattern with external exposure / vulnerability / financial layers is documented as future work in the manuscript Discussion.
- **Design intent vs validated implementation.** Until pipelines are built and outputs are tagged with provenance and validation reports, all quantitative claims in the manuscript are design intent.

---

## Reproducibility and governance

Every decision that materially affects hazard outputs is intended to be auditable:

- **Versioned constants registry.** All grid dimensions, physical constants, return-period definitions, and intensity-metric units are defined once in a single registry and imported by every module.
- **Provenance manifests.** Every pipeline stage emits a manifest recording what data entered, what quality flags were applied, and what assumptions were active.
- **Sparse-event schema CI enforcement.** A test suite fails any commit that materializes dense global event arrays exceeding a configured memory threshold.
- **Offline contract tests by default.** Unit and contract tests run without downloading data; integration tests that touch real datasets are opt-in and run only when explicitly requested (see `docs/implementation_plan.md`).
- **ML governance is mandatory, not aspirational.** Every ML component must pass the five-component governance standard (baseline / OOS validation / pre-specified tolerance / out-of-support detector / fallback) before deployment.
- **AI-assisted development is disclosed.** All AI assistance is attributed to the collaborator pseudonym **theonlymuffinbot** and recorded in the manuscript's AI-disclosure section; theonlymuffinbot is not an author and is not an accountable scientific contributor.

### Quality bar

This repository enforces a dual quality bar:

- **Production-quality engineering**: deterministic runs for fixed seeds, well-documented code (docstrings), typed interfaces where practical, offline-by-default unit/contract tests, and CI-gated lint/format/type/test checks.
- **PhD-quality scientific standards**: explicit assumptions, citations for hazard-science claims, pre-specified validation designs for new model components, uncertainty treatment appropriate to the component, and audit-ready provenance manifests.

The implementation plan ([`docs/implementation_plan.md`](docs/implementation_plan.md)) defines the CI gates and the sequencing of governance checks across the build-out.

---

## Getting oriented

For first-time readers, the recommended order is:

1. This README — scope and limitations.
2. [`AGENTS.md`](AGENTS.md) — operating principles for humans and theonlymuffinbot in this repo.
3. [`docs/pnas_unified_multipleril_article.md`](docs/pnas_unified_multipleril_article.md) — full hazard-module design.
4. [`docs/Literature_and_methodology_review.md`](docs/Literature_and_methodology_review.md) — broader literature and methodology context.
5. [`docs/implementation_plan.md`](docs/implementation_plan.md) — phase-by-phase build-out plan.

For contributors, also read [`CONTRIBUTING.md`](CONTRIBUTING.md) and the methodology change policy described there.

---

## License

See [`LICENSE`](LICENSE).
