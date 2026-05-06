# Global Unified Catastrophe Model — Hazard Module (GUCM-H)

Research repository for a **Global Unified Catastrophe Hazard Module (GUCM-H)** built from **public Numerical Weather Prediction (NWP) reanalysis**, principally **ERA5**, as a shared physical backbone across peril classes. Exposure, vulnerability, and financial analytics are treated as downstream consumers of hazard outputs.

## Scientific scope

The design aims at auditable, regulator-ready hazard science for **(re)insurance** and climate-risk disclosure: calibrated historical catalogs, frequency–severity distributions with uncertainty, long-horizon **stochastic event catalogs**, and return-period intensity surfaces—with explicit provenance and reproducibility governance.

**Perils covered in the architecture:** tropical cyclone (wind, surge, inland flood), severe convective storm / hail, riverine and pluvial flood, wildfire, drought, and coastal inundation under sea-level rise. **Earthquake / seismic hazard is explicitly out of scope** for this NWP-grounded hazard module (see manuscript).

## Architecture (four layers)

1. **NWP feature extraction and climate conditioning** — ERA5 / ERA5-Land (and CMIP6 where relevant) → interpretable environmental predictors per peril.  
2. **Physically constrained stochastic event generation** — frequencies conditioned on shared climate state so multi-peril co-variation stays physically coherent.  
3. **First-order parametric footprints** — simplest credible physics/statistics before heavier machinery (Holland-type TC wind, radar-informed hail templates where available, rainfall-runoff and wildfire spread parametrizations, etc.).  
4. **Selective ML refinement** — only where there is reference truth, a documented baseline, out-of-sample validation, error tolerance, and fallback/out-of-support rules (e.g. surge emulation vs ADCIRC).

Events use a **sparse `(rows, cols, vals)`** representation end-to-end so global catalogs stay memory-safe.

## Primary manuscript

The full scientific rationale, citations, and peril-by-peril design live in:

- [`docs/pnas_unified_multipleril_article.md`](docs/pnas_unified_multipleril_article.md) — draft **PNAS-style** article (*NWP-Driven Organic Hazard Generation for a Global Unified Catastrophe Model*).

Supporting methodology context:

- [`docs/Literature_and_methodology_review.md`](docs/Literature_and_methodology_review.md)

## Status

Documentation- and manuscript-led; implementation will evolve here as pipelines are built. Treat claims as **design intent** until validated releases are tagged.

## License

See [`LICENSE`](LICENSE).
