# Aznar-Siguan and Bresch (2019) — global event-based architecture

## Citation and access

Aznar-Siguan, G., & Bresch, D. N. (2019). *CLIMADA v1: a global weather and
climate risk assessment platform*. Geoscientific Model Development, 12,
3085–3097. https://doi.org/10.5194/gmd-12-3085-2019. The paper is open access
under CC BY 4.0 at https://gmd.copernicus.org/articles/12/3085/2019/.

## Relevance and proposed role

CLIMADA is evidence that a modular, event-based, global multi-hazard software
architecture can be engineered for scalable calculation. GUCM-H may learn from
its separation of hazard representation and execution concerns.

## Boundary for GUCM-H

The cited platform includes exposure, vulnerability, and impact calculations.
Those components are explicitly out of scope for GUCM-H. This record supports
only hazard-catalog, modularity, provenance, and scalable-execution design
considerations; it must not be cited to justify financial or exposure code.

## Method and validation implications

Event-level metadata, explicit module boundaries, and reproducible catalog
construction should be contract-tested. Hazard validation remains independent of
any impact/loss validation used by the cited platform.

## Limitations and uncertainty

This is an architecture exemplar, not evidence that its hazard modules,
calibration, resolutions, or data choices transfer to GUCM-H.

## GUCM-H decision supported

Supports the architecture decision for modular event catalogs and strict
hazard-only boundaries; it does **not** approve copied science or APIs.
