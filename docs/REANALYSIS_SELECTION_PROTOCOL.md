# Reanalysis and global-source selection protocol

Status: accepted GF2 governance; [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts the H01 research design under a hard pre-execution hold; no source/product is globally selected or accepted, and no retrieval is authorized
Date: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
Governance authority: GF2, accepted by Decision 0008

## Core rule

Select source roles, not one universal “best” reanalysis. Decision 0008 accepts
the source-admission governance in this protocol; it does not globally select
or accept any product, source role, terms conclusion, credential, request, or
retrieval.
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts the
H01 research design and its three narrow
candidate design roles, but they remain unselected and execution-held. Before
any H01 retrieval, the owner must approve the completed
[H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md), including terms,
credentials, access, exact requests, checksums, and retention. No H01 data
analysis or scientific result is authorized by the design acceptance. A
separately accepted GF5-linked peril D4 package remains required for any
regional/peril role. Decision 0006's synthetic GF4-A rehearsal cannot promote a
source.

The permitted role is assessed separately for each in-scope peril using the
[all-peril dependency map](PERIL_DEPENDENCY_MAP.md). A source that is suitable
as common context for one question is not thereby an input or validator for
another.

## Layered selection model

| Layer | Intended role | Candidate families to compare | Required limitation |
|---|---|---|---|
| Common physical context | Coherent global atmosphere/ocean/land context and uncertainty signal | ERA5 final; its ensemble where appropriate | Not local hazard truth or independent validation |
| Structural sensitivity | Test response sensitivity to a materially different assimilation/model system | MERRA-2; JRA-3Q if intended-use terms permit | Agreement is robustness evidence, not independent truth |
| Surface specialist | Add a variable where a common reanalysis is insufficient | ERA5-Land; audited SST, precipitation, soil-moisture, snow, and wave products | Preserve forcing/assimilation lineage; do not call a downstream product independent |
| Observation/validation | Peril-specific external validation | Regional stations, radar, gauges, satellite products, event surveys | Must prove non-overlap in observations, calibration, and transforms |

## H01-scoped candidate design roles — not source selection

[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) applies only to
`GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1`. It accepts no
global source/product and does not authorize retrieval, analysis, or results.
The exact H01-scoped candidates are:

| Exact product | Candidate design role within H01 only | Prohibited interpretation |
|---|---|---|
| NOAA OISST v2.1 | Monthly SST-anomaly context/diagnostic | Not SST truth, a TC target, independent validation, or a selected/global source |
| ERA5 monthly pressure levels `reanalysis-era5-pressure-levels-monthly-means` | Monthly 200–850-hPa wind-difference reference context path | Not local wind truth, independent validation, a production backbone, or a selected/global source |
| MERRA-2 `M2IMNPASM_5.12.4` | Monthly 200–850-hPa wind-difference structural-sensitivity path | Not independent truth/validation or a selected/global source |

All three remain at their existing data-admission state until the owner approves
the [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md). That manifest,
not the design decision, must resolve the terms/access, credential, exact
request, checksum, retention, lineage, and execution controls before retrieval.

## Comparative scorecard

The source-role audit required by accepted GF2 governance must compare each
exact product/version by:

- public access, reuse terms, authentication, attribution, and redistribution
  constraints;
- record period, geographic/vertical coverage, native grid/cadence, latency,
  finalization, revisions, and archive stability;
- variable definitions, uncertainty/ensemble availability, quality flags, and
  observing-system changes;
- physical fitness for each proposed variable role and known regional/extreme
  limitations;
- shared observations, forcing, gauge adjustment, assimilation, or
  transformation lineage;
- final-only historical, retrospective/as-of, checksum/request, retention, and
  deprecation policy; and
- independent validation and alternate-source sensitivity design.

## Mandatory GF2 evidence row and pairwise-independence register

Independence is a verdict about a proposed pair and claim, not an attribute
inferred from different provider names, grids, or product names. Before a
source can progress beyond a research lead, the source-role register required
by GF2 governance records:

| Field | Required audit content |
|---|---|
| Identity | Family, exact product/collection/run/release, publisher, distributor, DOI, and official landing page |
| Role | Candidate role, prohibited roles, applicable peril/dependency-map boundary, and explicit unselected status |
| Terms and access | Exact terms URL/version/review date, account/authentication, attribution, redistribution/derivative/commercial limits, and who may accept terms |
| Vintage and lifecycle | Final/preliminary/NRT state, replacement/reprocessing/deprecation rule, as-of date, temporal cutoff, and immutable asset/checksum path |
| Support and semantics | Native and delivery support, cadence, calendar, units/accumulation, masks/QC, uncertainty/ensemble, and known coverage gaps |
| Lineage DAG | Upstream observations, assimilation, forcing, gauge adjustment, calibration, static masks, transforms, and algorithm release; every arrow is versioned and time-bounded |
| Pairwise independence | `dependent`, `unproven`, or `conditionally viable`; name the overlap route and required holdout, exclusion, or other remedy |
| Provenance plan | Request/query, checksum, raw-retention locator outside git, and transform/config/code/environment identifiers |
| Source status under GF2 governance | Research lead, audited lead, terms pending, or screened out; an H01-scoped candidate design role is not a state promotion; name the later gate required before a proposal or retrieval |

Known lineage warnings already require at least the following graph entries:

```text
ERA5 -> ERA5-Land
ERA5 -> GloFAS reanalysis
ERA5 -> GTSM-ERA5-E
ERA5 -> CHIRPS v3 daily-rnl
MERRA-2 + GPCC + ERA5-linked retrievals -> IMERG Final V07
IMERG Late V07 -> CHIRPS v3 daily-sat
```

These arrows are provenance warnings, not a complete DAG or a selection of any
source. They rule out automatic independent-validation claims.

## Preliminary evidence limits

ERA5-Land is forced by ERA5 and therefore cannot validate an ERA5-driven
result. MERRA-2 and ERA5 disagreeing is an epistemic sensitivity test rather
than a truth test. IMERG Final has documented dependencies on reanalysis and
gauge inputs, so its lineage must be audited before use in any validation
claim. JRA-3Q distribution terms need an explicit intended-use determination.
The detailed audit belongs in
[data_inventory/reanalysis_comparison.md](data_inventory/reanalysis_comparison.md).

Current audit flags include ERA5/ERA5-Land finalisation and `expver` policy;
the transition from IMERG V07 Final, whose record ends in September 2025, to a
later V08 audit; and product-specific terms/vintage review for every specialist
or derived field. A current-source status card is evidence only, not a source
admission decision.

## Final-vintage and reproducibility policy

Historical analysis must use a declared final-vintage policy. Preliminary
products that are later overwritten may be inspected as research metadata but
cannot be silently mixed with final records. For H01, no request may be made
until the owner approves the [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
(manifest accepted 2026-10-04; Stages A--C authorized, Stage D held). Any subsequently authorized request must retain its source identifier, exact
product/collection/run, final/preliminary state, `product_type`/`expver` where
relevant, terms URL/review date, request payload, retrieval time, source time
coverage, as-of cutoff, checksums, quality masks, transform version,
code/environment lock, and parent lineage.

## Evidence required for a later source-role proposal

Decision 0008 has accepted GF2 governance, not a source-selection outcome.
[Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) accepts the
H01 design but not a source/product admission. A
later source-role proposal is ready for owner review only when its role matrix
identifies a candidate reference layer, at least one sensitivity path or
documented reason it is infeasible, specialist/observation boundaries, every
known dependency arrow, a pairwise-independence verdict for each proposed
input/validation or sensitivity comparison, the applicable peril-dependency
boundaries, and the evidence needed before data retrieval. For H01, the
additional owner-approved [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
is mandatory before retrieval. No document may choose a production grid, declare
any source globally accepted, or turn the H01 design into data analysis/results.
