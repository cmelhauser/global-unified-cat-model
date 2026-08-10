# JMA (2025) — JRA-3Q global reanalysis and access conditions

**Status:** **UNSELECTED — research-only evidence.** This card does not
approve JRA-3Q, a feature cache, a grid, a variable list, or a retrieval.

## Citation and stable access

Japan Meteorological Agency (JMA) (2025). *Introduction to Reanalysis and
JRA-3Q*; official JMA training material:
https://www.data.jma.go.jp/tcc/tcc/library/library2024/lectures/3_Reanalysis_and_JRA-3Q_20250116.pdf.
The current authoritative product page is [JMA's JRA-3Q
project page](https://www.data.jma.go.jp/jra/html/JRA-3Q/index_en.html). The
underlying comprehensive paper is Kosaka, Y., Kobayashi, S., Harada, Y., et al.
(2024), *The JRA-3Q reanalysis*, Journal of the Meteorological Society of
Japan, 102, 49–109, https://doi.org/10.2151/jmsj.2024-004.

**Access/reuse status (checked 2026-08-10):** JMA says collaborative
distributors provide JRA-3Q for non-commercial purposes with separate
registration and terms; DIAS is currently inaccessible. NCAR GDEX's JRA-3Q
record lists CC BY-NC-SA 4.0:
https://gdex.ucar.edu/datasets/d640000/. A future intended-use and exact
distributor/terms audit is mandatory. Public access does not make this an
implementation-compatible production input.

## Peril and domain scope

JRA-3Q is a global atmospheric reanalysis from September 1947 onward, produced
with a JMA system based on the December 2018 operational configuration. JMA
documents roughly 40 km native horizontal resolution, 100 vertical levels, and
six-hourly core output, with some hourly or daily products. It can provide
long-record global physical-context research across in-scope perils, not
hazard observations, event footprints, or independent peril validation.

## Proposed role and unselected options

The only role supported here is **a candidate long-record
cross-reanalysis-sensitivity source**, conditional on a compatible access and
reuse route. It can help test whether large-scale relationships persist outside
one assimilation system.

Unselected options include using JRA-3Q as the primary backbone, treating it
as independent truth, selecting the 1.25° distribution grid or native model grid
as GUCM-H's grid, mixing it with another reanalysis into an uncited mean, or
retrieving any data. None is selected by this card.

## Lineage, method, and validation implications

JMA identifies a lower-boundary transition: JRA-3Q uses COBE-SST2 through May
1985 and MGDSST from June 1985; JRA-3Q-COBE exists for June 1985–December 1990
to evaluate this change. That transition, the precise distributor collection,
near-real-time versus consolidated status, temporal convention, variable
semantics, masks, transformation, and checksum must be explicit in any future
lineage manifest.

JRA-3Q shares the general reanalysis limitation of assimilating observations
and prescribed boundary data; it is not automatically independent from a
candidate validation product simply because it is produced by JMA. A future
source-role proposal applying GF2 governance must map shared observations and
parent products before claiming validation independence. The official
distributor documentation also includes a JRA-3Q local sea-ice quality-issue
record, which must remain in the
source-specific screening evidence.

## Limitations and uncertainty

JRA-3Q's long historical coverage does not remove changes in the observing
system, boundary inputs, product distribution, or local quality limitations.
No general ensemble uncertainty product has been established in this evidence
card. Treat it as one member of a deliberately non-independent
cross-reanalysis sensitivity set, with uncertainty assessed through
cross-product agreement, independent observation checks, temporal blocking,
and regional/seasonal stratification. Do not infer local extreme skill from
native nominal resolution.

## GUCM-H decision supported

Supports accepted [GF2 governance](../../decisions/0008-gf2-global-source-role-governance.md)
for shared global-substrate source roles, provenance, and validation boundaries.
That governance does not select JRA-3Q or accept its terms, access route,
source role, or retrieval. This card supports only a later eligibility and
lineage decision for JRA-3Q; it does not authorize data access, a cache, a
grid, a schema, or any peril method.
