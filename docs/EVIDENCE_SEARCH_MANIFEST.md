# Evidence-pass provenance manifest

Status: record of completed initial, recency, TC-pilot, and Global Foundation
evidence passes; GF1/GF2/GF3 governance accepted; H01 research design accepted
with a hard pre-execution hold
Coverage cutoff: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
AI contributor: theonlymuffinbot

## Purpose

This manifest makes the corpus-expansion claim reproducible at the planning
level. It records the discovery rules and the resulting evidence boundaries; it
does not certify product licensing or replace a D4 re-check of live terms.

## Search and screening protocol

- Applied [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md): primary papers,
  official provider catalogues/documentation, and open assessment reports.
- Used the in-scope peril plus hazard/event-catalogue/validation/uncertainty/
  reanalysis/observation/public-product search families.
- Favored 2023--2026 papers and current official product documentation for the
  recency pass; retained foundational sources where they define a method or
  product lineage.
- Screened out incompatible commercial/non-commercial use paths and
  exposure/loss or excluded-peril material. The corpus records the rationale
  rather than silently dropping it.

## Completed lanes and artifacts

| Lane | Corpus location | Evidence outcome |
|---|---|---|
| Shared / governance | `docs/research_corpus/shared/`, `docs/research_corpus/governance/` | Common conditioning, architecture, ML-evaluation, layered reanalysis, correlation/causation, spatial-tail, and statistical-significance boundaries |
| Tropical cyclone | `docs/research_corpus/tc/` | Physics comparator, global parametric-footprint evidence, later ML benchmark, and conditional NBS/CYGNSS/ASCAT ocean-only validation leads; no global validation claim is cleared |
| Hail | `docs/research_corpus/hail/` | Regional observation roles and global-retrieval limits retained |
| Flood | `docs/research_corpus/flood/` | Driver/endpoint separation; extent/depth/terms gaps retained |
| Wildfire | `docs/research_corpus/wildfire/` | Burned-area versus fire-danger roles and lineage controls retained |
| Drought | `docs/research_corpus/drought/` | Component/ensemble/revision and independent-endpoint controls retained |
| Coastal | `docs/research_corpus/coastal/` | Still-water-level versus inundation boundary and datum/terms controls retained |
| Product audits | `docs/data_inventory/` | Access, coverage, terms, provenance, and screen-out findings |

The living index is [literature_review.md](literature_review.md); the findings
are synthesized in [PHASE_1_SYNTHESIS.md](PHASE_1_SYNTHESIS.md) and
[RECENT_EVIDENCE_SYNTHESIS.md](RECENT_EVIDENCE_SYNTHESIS.md).

## Known gaps deliberately retained

- No accepted globally independent TC wind-footprint validation path. NBS v2,
  CYGNSS V3.2, and ASCAT are conditional ocean-only leads with separate
  terms/lineage/support limitations; none substitutes for land, high-latitude,
  or full-field validation.
- Hail targets and observation roles remain regional/mission-sensitive.
- Flood is not a candidate pilot until an eligible driver-specific endpoint and
  validation route are identified.
- Wildfire, drought, and coastal sources require exact product/source-lineage
  and independent-endpoint decisions.
- No universal reanalysis, global variable list, regional partition, raw
  correlation interpretation, causal graph, or generative dependence model is
  accepted. GF0/GF1/GF2/GF3 governance is accepted for all perils; GF4-A is a
  synthetic/no-primary-data rehearsal only; and [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
  accepts the H01 research design with a hard pre-execution hold. Its candidate
  sources are study-scoped design roles only, not global product selections.
  The separate [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md), study
  execution, GF5, and later peril packages retain the remaining work as
  decision-gated; no terms, credentials, requests, retrieval, cache, analysis,
  result, grid, schema, or pipeline is authorized by this evidence record.
- ERA5-Land inherits ERA5 forcing; IMERG Final has documented ERA5/MERRA-2/GPCC
  dependencies; JRA-3Q and ESA CCI soil-moisture terms require intended-use
  review. Cross-product agreement is not independent validation by default.

Future updates must add a dated source card and refresh this manifest only when
they change an evidence boundary, data-access conclusion, or decision gate.
