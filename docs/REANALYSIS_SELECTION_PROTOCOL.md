# Reanalysis and global-source selection protocol

Status: proposed; no source selected
Date: 2026-08-10
Decision supported: GF2

## Core rule

Select source roles, not one universal “best” reanalysis. Every proposed
source remains a research lead through GF2. An accepted GF4 study package, or
an accepted GF5-linked peril D4 package, must name any exact version, terms
conclusion, role, and provenance policy before use.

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

## Comparative scorecard

The GF2 audit must compare each exact product/version by:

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

## Preliminary evidence limits

ERA5-Land is forced by ERA5 and therefore cannot validate an ERA5-driven
result. MERRA-2 and ERA5 disagreeing is an epistemic sensitivity test rather
than a truth test. IMERG Final has documented dependencies on reanalysis and
gauge inputs, so its lineage must be audited before use in any validation
claim. JRA-3Q distribution terms need an explicit intended-use determination.
The detailed audit belongs in
[data_inventory/reanalysis_comparison.md](data_inventory/reanalysis_comparison.md).

## Final-vintage and reproducibility policy

Historical analysis must use a declared final-vintage policy. Preliminary
products that are later overwritten may be inspected as research metadata but
cannot be silently mixed with final records. Any authorized request must retain
its source identifier, version, terms URL/review date, request payload,
retrieval time, source time coverage, checksums, quality masks, transform
version, code/environment lock, and parent lineage.

## GF2 exit evidence

GF2 is ready for owner review only when its role matrix identifies a candidate
reference layer, at least one sensitivity path or documented reason it is
infeasible, specialist/observation boundaries, every known dependency arrow,
the applicable peril-dependency boundaries, and the evidence needed before
data retrieval. It must not choose a production grid or declare any source
accepted.
