# Evidence-pass provenance manifest

Status: record of completed initial and recency evidence passes
Coverage cutoff: 2026-08-09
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
| Shared / governance | `docs/research_corpus/shared/`, `docs/research_corpus/governance/` | Common conditioning, architecture, and ML-evaluation boundaries |
| Tropical cyclone | `docs/research_corpus/tc/` | Physics comparator and later ML benchmark; wind-validation gap retained |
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

- No accepted globally independent TC wind-footprint validation path.
- Hail targets and observation roles remain regional/mission-sensitive.
- Flood is not a candidate pilot until an eligible driver-specific endpoint and
  validation route are identified.
- Wildfire, drought, and coastal sources require exact product/source-lineage
  and independent-endpoint decisions.

Future updates must add a dated source card and refresh this manifest only when
they change an evidence boundary, data-access conclusion, or decision gate.
