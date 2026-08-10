# Copernicus Global Flood Monitoring (GFM) v4 evidence card

**Record type:** public-product and validation-method evidence; not a method
adoption
**Peril:** flood (observed inundation extent; cause is not resolved by this
product)
**GUCM-H decision supported:** `FLOOD-01` candidate event-extent validation
route, product/version policy, and observation-uncertainty requirement.

## Citation and access

Copernicus Emergency Management Service (CEMS), *Global Flood Monitoring
(GFM): technical information*, current service documentation,
[CEMS GFM technical page](https://global-flood.emergency.copernicus.eu/technical-information/glofas-gfm/);
[CEMS Flood data and services](https://global-flood.emergency.copernicus.eu/general-information/data-and-services/);
and [CEMS data-access page](https://emergency.copernicus.eu/data/), accessed
2026-08-09. The service documentation describes a global, Sentinel-1-based
near-real-time product and archive from 2015 onward; current material describes
GFM v4.0, 20 m sampling (except polar areas), ensemble flood extent,
likelihood, exclusion masks, advisory flags, and product access through
WMS-T, REST APIs, push notifications, and a web application.

The service states that Copernicus information is freely and openly accessible,
but that statement is not a substitute for a product-level reuse review. Before
any use, pin the exact GFM version/collection, retrieval route, asset metadata,
terms then in force, Sentinel-1 input lineage, and access date. In particular,
the project must not assume that a web-service response is redistributable or
stable merely because it is publicly viewable. No GFM artifact has been
accepted or downloaded by GUCM-H.

## What is new versus existing flood evidence

The existing flood synthesis identifies GloFAS discharge, IMERG precipitation,
and the non-commercial Global Flood Database. This card adds a current,
high-resolution *open operational observation product* with explicit
per-pixel/scene uncertainty-related layers and an archive extending beyond the
Global Flood Database's 2018 endpoint. It does not cure the existing validation
gap by itself: SAR-detected extent is neither depth nor discharge, and the
product does not reliably identify a riverine, pluvial, coastal, or compound
cause.

## Product scope and data roles

GFM processes Sentinel-1 SAR analysis-ready data with three flood-detection
algorithms and forms an ensemble product. The service documents uncertainty
harmonisation across individual algorithms and supplies likelihood values plus
exclusion/advisory information. These features make it a stronger candidate for
observability-aware extent evaluation than a binary map alone.

Candidate roles, all **UNSELECTED**, are:

1. A final-holdout or fixed-case-set source for observed flood *extent* and
   timing, where the candidate GUCM-H model does not use the same GFM label or
   Sentinel-1-derived target for fitting.
2. A qualitative event-context source for checking whether a modelled hazard
   footprint is plausible.
3. A benchmark for comparing observation algorithms, not a forcing, depth
   measurement, discharge observation, or an automatic flood-cause label.

It is not evidence that an extent-derived or SAR-derived model can claim depth,
duration, discharge, or pluvial/riverine attribution skill.

## Validation design and uncertainty implications

- Curate cases before model fitting. Require acquisition time, product version,
  likelihood, exclusion/advisory state, reference-water information, scene
  coverage, and independent event-cause evidence.
- Score only observable, temporally compatible locations. Report precision,
  recall, intersection-over-union, timing, and positional error with results
  stratified by likelihood, exclusion mask, land cover, terrain, region,
  observation lag, and suspected flood process.
- Hold out whole events and spatially coherent regions rather than randomly
  splitting pixels. A label, hand interpretation, or related source image used
  in calibration cannot be presented as independent validation.
- Treat detection uncertainty, change-detection reference choice, SAR layover/
  shadow, vegetation, urban fabric, permanent/seasonal water, revisit timing,
  and missed narrow or under-canopy water as explicit error sources. A
  non-detection is not dry-ground truth.

## Limitations and decision gate

SAR's all-weather and day/night advantages do not remove ambiguity in complex
land cover or about the hydrological driver. The archive begins in 2015, its
coverage follows Sentinel-1 acquisition rather than a designed validation
sample, and operational product revisions can change comparability. The method
must also avoid contaminating a candidate trained on Sentinel-1, GFM, or
derivative labels.

`FLOOD-01` must decide whether the exact product terms and provenance are
compatible with GUCM-H, whether it is validation-only, event eligibility and
cause-attribution criteria, and the predeclared rule for uncertainty-aware
scoring. Until then, all GFM roles remain **UNSELECTED** and no production use
is authorised.
