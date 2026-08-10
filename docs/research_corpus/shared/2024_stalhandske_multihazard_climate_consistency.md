# Stalhandske et al. (2024) — climate-consistent multi-hazard construction

## Citation and access

Stalhandske, Z., Steinmann, C. B., Meiler, S., et al. (2024). *Global
multi-hazard risk assessment in a changing climate*. Scientific Reports, 14,
5875. https://doi.org/10.1038/s41598-024-55775-2. The article is open access
at https://www.nature.com/articles/s41598-024-55775-2.

## What is new relative to the first shared pass

This 2024 study provides a recent example of combining hazard components driven
by common climate-model realizations and discusses common physical drivers,
climate-conditioned stochastic sampling, sample-size limits, and cross-hazard
dependencies. It is newer evidence for retaining shared conditioning provenance
instead of post-hoc independent catalog aggregation.

## GUCM-H-safe relevance and boundary

The article is a **design reference only** for climate-consistent hazard
conditioning, catalog provenance, and dependency diagnostics. Its exposure,
vulnerability, and impact calculations are strictly out of scope for GUCM-H and
must not be copied, inferred, or implemented here.

## Method and validation implications

A future `ClimateState` decision should identify its conditioning variables,
source realization/version, temporal support, sampling policy, and which peril
catalogs share it. Cross-peril diagnostics should distinguish shared-driver
co-occurrence from physical coupling claims. Limited climate-realization sample
sizes and emulator/downscaling assumptions are uncertainty dimensions, not
evidence of a selected GUCM-H dependence model.

## GUCM-H decision supported

Supports a future shared climate-conditioning/provenance decision only. It does
not select a GCM, scenario, statistical-dynamical model, grid, or dependence
distribution.
