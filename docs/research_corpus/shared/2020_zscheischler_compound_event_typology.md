# Zscheischler et al. (2020) — compound-event typology

## Citation and access

Zscheischler, J., Martius, O., Westra, S., et al. (2020). *A typology of
compound weather and climate events*. Nature Reviews Earth & Environment, 1,
333–347. https://doi.org/10.1038/s43017-020-0060-z. An author-hosted open copy
is available from the University of Bern:
https://www.oeschger.unibe.ch/e54493/e54523/e961983/e962131/e962134/pane962202/e962226/files962229/Zscheischler_et_al_2020_eng.pdf.
Access status: open copy located; verify reuse terms before redistribution.

## Relevance and proposed role

The review distinguishes preconditioned, multivariate, temporally compounding,
and spatially compounding events. It is evidence for requiring an explicit,
auditable dependence/conditioning contract across perils rather than assuming
independence or conflating all event types.

## Method and validation implications

`ClimateState` should initially be a neutral metadata and conditioning interface:
it must identify its input features, time support, sampling rule, and shared
randomness without embedding an unreviewed dependence model. Cross-peril
validation should report both marginal peril performance and any approved
co-occurrence diagnostics.

## Limitations and uncertainty

This is a typology and review, not a fitted global dependence model or a
prescription for a single probability distribution. GUCM-H needs subsequent
peril/data-specific evidence before selecting a dependence representation.

## GUCM-H decision supported

Supports a proposed decision to define the minimal `ClimateState` contract and
the scope of cross-peril diagnostics; it does **not** select a dependence model.
