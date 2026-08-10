# CEMS/ECMWF (2026) — GloFAS v5 hydrological reanalysis

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve GloFAS v5, a data retrieval, a grid, a feature cache, a flood endpoint,
or a validation route.

**Peril(s):** riverine flood; context relevant to, but not interchangeable
with, pluvial or coastal flood pathways.

**GUCM-H decision supported:** proposed **GF2**, for source role, exact-vintage,
lineage, and validation-boundary review. A later accepted GF5 contract and
compatible flood-local D2--D7 package would still be required before any peril
use.

## Citation, access, and licence status

Copernicus Emergency Management Service (CEMS), *GloFAS v5 reanalysis*,
technical documentation, updated 14 July 2026,
<https://confluence.ecmwf.int/spaces/CEMS/pages/690294321/GloFAS%2Bv5%2Breanalysis>;
and CEMS, *GloFAS v5 calibration data*, updated 10 July 2026,
<https://confluence.ecmwf.int/spaces/CEMS/pages/673567677/GloFAS%2Bv5%2Bcalibration%2Bdata>.
The provider identifies the v5 reanalysis as a CEMS Early Warning Data Store
product; any later use must cite the exact selected record, release, access
date, and provider-prescribed citation.

The documentation is publicly accessible, but this card has not accepted any
data-store terms, created an account, queried an API, or retrieved an asset.
The exact Early Warning Data Store route, product-level licence, attribution,
authentication, redistribution rights, and retention conditions remain **terms
pending**. A service or documentation page is not evidence that a specific
download or derivative is permitted for GUCM-H.

## Product domain, inputs, and lineage

CEMS describes the v5 reanalysis as daily, 0.05-degree semi-global LISFLOOD
v5.0.0 output for 1 January 1980 through 31 December 2025, with simulations
starting in 1975 for model spin-up. It reports daily discharge, root-zone soil
wetness, snow-water equivalent, and runoff-related outputs. These are modelled
hydrological quantities; they are not observed flood extent, depth, damage,
or a complete representation of every flood process.

The documented lineage requires a future source graph at least as specific as:

```text
C3S ERA5 meteorological forcing (precipitation, 2-m temperature,
reference evapotranspiration)
  -> LISFLOOD v5.0.0 / v5 static inputs and configuration
  -> GloFAS v5 daily hydrological reanalysis

in-situ discharge plus reservoir inflow/outflow/volume observations
  -> calibration and regionalisation evidence
  -> GloFAS v5 configuration and output
```

The source documents that v5 calibration used ERA5 meteorological forcings and
in-situ historical discharge observations, with reservoir observations added
to calibration. Therefore a GloFAS v5 field is downstream of ERA5 and of its
model/calibration chain. It cannot be called independent validation of an
ERA5-informed hydrological result, a GloFAS-informed result, or a target/model
that used overlapping calibration observations. Different release names or
finer output support do not change that verdict.

The public/open status of each parent input and calibration observation is not
established by this card. Any later proposal must identify exact ERA5 vintage,
LISFLOOD release/configuration, static-input versions, calibration-data
provenance, and whether each parent is public and reuse-compatible.

## Candidate roles and explicit exclusions

The following roles remain **UNSELECTED**:

- a release-pinned riverine context, diagnostic, or structural-sensitivity
  comparator;
- a modelled-discharge benchmark with a documented non-circular evaluation
  design; or
- evidence for a later source-role and provenance decision.

This card does not support treating GloFAS v5 as direct flood observation,
inundation-depth truth, universal riverine hazard endpoint, or independent
validation. It does not select a discharge threshold, event-definition rule,
spatial crosswalk, output grid, or a production source.

## Vintage, reproducibility, and uncertainty controls

GloFAS v5 is a distinct major release, not a silent update of v4. A future
study or proposal must retain the exact v5 product ID, data-store URL and terms
review date, release/configuration, coverage period, request payload, issue or
retrieval time, source and local checksums, quality/mask fields, raw retention
locator outside git, and every transformation/configuration/environment hash.
It must state whether the analysis uses a frozen v5 historical period or a
provider-extended/reprocessed record; v4 and v5 values must not be mixed
without a declared comparison design.

Reported limitations include dependence on ERA5 forcing, hydrological-model
structure and static inputs, calibration/regionalisation choices, uneven
observation support, and process/domain coverage. A 0.05-degree modelled
discharge value does not establish local resolved accuracy. Uncertainty work
must distinguish forcing sensitivity, model/configuration sensitivity,
calibration/observation overlap, region/catchment support, and endpoint error.

## Validation and non-adoption boundary

Any later evaluation must pre-register the claimed observable (for example,
modelled discharge rather than inundation extent or depth), preserve complete
event/time/catchment blocks, and use a documented non-overlapping observation
or source-family design. It must stratify outcomes by catchment, region,
hydroclimatic regime, observation support, and known forcing limitations.
Agreement with a product sharing ERA5 forcing or calibration observations is
diagnostic/sensitivity evidence, not independent confirmation.

This card supplies current GF2 evidence only. It does not authorize a GF4
retrieval, GF5 acceptance, a flood-local data decision, a cache, or flood
science implementation.
