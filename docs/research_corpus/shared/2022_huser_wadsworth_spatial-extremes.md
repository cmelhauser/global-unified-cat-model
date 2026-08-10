# Huser & Wadsworth (2022) — spatial extremes and tail dependence

**Status:** **UNSELECTED — research-only evidence.** This card does not
select a spatial-extremes family, threshold, grid, covariance model, or
cross-peril dependence model.

## Citation and access

Huser, R., & Wadsworth, J. L. (2022). *Advances in statistical modeling of
spatial extremes*. **WIREs Computational Statistics**, 14(1), e1537.
https://doi.org/10.1002/wics.1537. The publisher's version is listed as CC BY
4.0; an author-hosted final version is available through the
[Lancaster repository](https://eprints.lancs.ac.uk/id/eprint/148601/).
Access and licence checked 2026-08-10.

## Scope, data, and proposed role

This peer-reviewed methods review concerns inference for spatial environmental
extremes. It discusses max-stable and r-Pareto processes, random-scale
constructions, and conditional spatial-extremes models. It is not a global
hazard dataset, does not supply a public primary input, and does not validate a
specific GUCM-H peril. Its environmental applications are method examples, not
recommended data sources.

Role in accepted GF3 governance: evidence for **global
correlation/dependence research controls** and for later regional, peril-specific
evaluation of spatial/tail dependence alternatives.

## Relevance and method implications

The review distinguishes the spatial joint behavior of high values from
ordinary covariance or correlation. Classical asymptotic spatial-extremes
models can impose persistent tail dependence that is too rigid at finite
levels; the authors describe more flexible candidates that can bridge
asymptotic dependence classes and conditional models that condition on a high
value at one location.

For GUCM-H, this supports a research path that first defines an event and its
spatial/temporal support, then measures footprint coherence, co-exceedance,
and tail behavior at that support. It supports considering conditional or
flexible spatial-extremes methods *only* when a later peril has enough aligned
extreme-event evidence and a stated validation target. It does not justify
fitting one global spatial process across heterogeneous perils or regions.

Spatial or tail dependence is not evidence of causation: a shared atmospheric
driver, an event's physical propagation, a common observation system, or a
model artifact can each produce it. Likewise, a causal hypothesis does not
specify a tail distribution. Cross-peril dependence requires separate
mechanism, support, lineage, and held-out evidence; it cannot be inferred from
within-peril spatial dependence alone.

## Validation, leakage, and uncertainty implications

- Validate margins and dependence separately: event frequency/intensity,
  footprint extent, pair or region co-exceedance, tail-dependence behavior,
  and spatially aggregated extremes require distinct diagnostics.
- Split on complete events plus contiguous time and spatial/regime blocks;
  do not distribute cells from the same storm, flood, fire episode, or drought
  window across development and final evaluation sets.
- Pre-specify threshold, marginal transformation, conditioning location/event
  rule, spatial support, and model-selection criterion. Selecting these with a
  final holdout produces optimistic tail skill.
- Quantify sensitivity to threshold, marginal model, spatial resolution,
  regionalization, missing observations, and dependence family. High dimension
  and rare extremes make apparent model precision especially fragile.

The review flags both misspecification and computational limits in classical
spatial-extremes models. Non-stationary margins or dependence, changing
observation coverage, and regional heterogeneity require explicit evaluation;
they are not resolved by a single covariance, correlation, or max-stable
assumption.

## GUCM-H decision supported

Supports **accepted GF3 global correlation/dependence governance
(Decision 0005)**:
separate global driver diagnostics from event-scale spatial/tail-dependence
research, and defer all spatial-extremes selections until a regional peril
package defines its target, support, data lineage, validation, uncertainty, and
fallback. It does **not** select a tail model, copula, threshold, grid, or
catalog-generation method.
