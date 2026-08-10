# NASA GPM (2026) — IMERG V08 transition and Final-run lineage

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve an IMERG version, a data retrieval, a precipitation variable, a flood
method, or an independent-validation claim.

**Peril(s):** shared water-and-energy context; potentially relevant to flood,
drought, wildfire, severe-convection/hail, and tropical-cyclone rainfall
research, subject to later peril-specific decisions.

**GUCM-H decision supported:** proposed **GF2**, for source vintage, product
role, terms, lineage, and validation-boundary review. It does not support GF4
or GF5 acceptance.

## Citation, access, and licence status

NASA Global Precipitation Measurement (GPM) Mission, *IMERG V08 Transition
Schedule*, 28 April 2026,
<https://gpm.nasa.gov/data/news/imerg-v08-transition-schedule>; and NASA GPM
Mission, *IMERG: Integrated Multi-satellitE Retrievals for GPM*, current
product documentation,
<https://gpm.nasa.gov/data/imerg>. For the V07 algorithm and its stated inputs,
also see NASA GPM, *IMERG Version 07 Algorithm Theoretical Basis Document*,
13 July 2023,
<https://gpm.nasa.gov/sites/default/files/2023-07/IMERG_V07_ATBD_final_230712.pdf>.

NASA makes IMERG product information publicly discoverable, but product access
can require the selected NASA/GES DISC/PPS route, an Earthdata account, and
current provider terms. This card has not accepted terms, used credentials, or
retrieved data. Exact collection/run/version, product-level reuse statement,
attribution, redistribution conditions, request route, and retention policy
remain **terms pending** until a later decision evaluates the exact asset.

## Version transition and historical-vintage boundary

The provider's 28 April 2026 transition notice states that the **V07 Final Run
record ends in September 2025** because parent CORRA and GPROF products are
transitioning to V08. The same notice says V08 Final was planned as a full
retrospective processing from January 1998 to present, with the usual
approximately four-month latency. It also states that V07 Early and Late were
operating in a hybrid state using V08 GPROF inputs and could contain
discontinuities before the full system transition.

That notice is evidence of a live product transition, not proof that V08 Final
has since been released. Before any future proposal, re-check the current NASA
release status and pin its exact collection/run/version, record cutoff,
algorithm documentation, and access date. A historical analysis must not
silently append V07 Final through a post-September-2025 period, mix a hybrid
V07 Early/Late period with Final, or combine V07 and V08 without a declared
version-break and sensitivity policy.

## Domain, inputs, and provenance lineage

IMERG is a multi-satellite precipitation estimate, not direct measurement of
local flood extent/depth/discharge, hail, wildfire, drought impact, or tropical
cyclone wind. Its spatial/temporal support, fields, quality information, and
coverage must be taken from the exact run and release under review rather than
inferred from this transition record.

NASA documents the following V07 Final-run parents:

```text
satellite precipitation retrievals + geostationary infrared information
  -> IMERG precipitation processing
MERRA-2 vertically integrated water vapour
  -> Final-run motion/displacement processing
GPCC monthly gauge analysis
  -> Final-run monthly gauge adjustment
ERA5-linked revised retrieval inputs
  -> V07 Final-run lineage
```

The public/reuse status and exact versions of each parent input must be checked
separately. The V08 lineage must also be re-audited from its own released
algorithm documentation; this V07 diagram must not be assumed unchanged.

These verified parent edges mean that V07 Final cannot be presumed independent
validation of a result informed by MERRA-2, ERA5-linked inputs, GPCC gauges,
or a downstream product built from those sources. A different
provider name, precipitation grid, or processing run does not establish
independence. A future validation claim needs a documented source-family,
station/gauge, time, event, and transformation non-overlap verdict.

## Candidate roles and exclusions

All roles remain **UNSELECTED**. Subject to a later accepted decision, an
exact final-vintage IMERG release could be evaluated as a precipitation-context
or diagnostic/sensitivity source, or as one part of a support-aligned
precipitation assessment. It is not automatically a flood endpoint, a local
extreme observation, a calibration target, or independent validation.

Early, Late, and Final runs have different latency, parent inputs, and
calibration behavior. They are separate candidate products, not interchangeable
vintages. Any later work must state whether it evaluates precipitation amount,
rate, phase, timing, or another named field, with units and accumulation
semantics fixed before comparison.

## Uncertainty, validation, and non-adoption boundary

The GF2 audit must retain product version/run, parent-data lineage,
gauge-adjustment state, satellite/sensor availability, quality flags,
near-real-time versus final status, coverage limits, request payload,
checksums, retrieval time, and transform/environment versions. It must assess
version-transition sensitivity separately from meteorological variation.

Any later evaluation must use complete temporal/event/region blocks and an
independent or explicitly lineage-limited observation design. Report support
mismatch, gauge/sensor coverage, terrain/snow/ice limitations, aggregation,
and revision uncertainty rather than treating a gridded retrieval as universal
truth. Downstream products that use IMERG must retain the same parent edge in
their own provenance graph.

This record is evidence for GF2 only. It does not authorize data access, an
analysis cache, a numerical grid, a precipitation/flood method, or a hazard
implementation.
