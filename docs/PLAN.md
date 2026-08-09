# GUCM-H Master Plan (v0.0.1)

> Living plan. Owned by the maintainer; executed primarily by **theonlymuffinbot**
> under human scientific direction. Branch: `v0.0.1`.

## Goal

Produce an auditable, reproducible **global multi-peril catastrophe hazard
module** using only free public data, grounded in a research corpus and
state-of-the-art methods, with AI-first construction and operation of the
pipeline (code, literature synthesis, algorithm design, testing, monitoring).

## Design principles

1. **Research corpus first** — methods are chosen from cited literature, not invented ad hoc.
2. **Public data only** — NOAA, ECMWF/CDS (ERA5), open radar/satellite, METAR/ASOS, IBTrACS/HURDAT2, GFED/MTBS, GloFAS/open flood, etc.
3. **AI-first execution** — theonlymuffinbot drives implementation, research synthesis, and pipeline ops; human accepts scientific decisions.
4. **Physics → statistics → governed ML** — ML only with baseline, OOS design, tolerance, OOD detector, fallback.
5. **Sparse end-to-end** — `(rows, cols, vals)` event schema; no dense global cubes.
6. **Hazard-only** — no exposure / vulnerability / financial loss in this repo.
7. **Hail-repo engineering mirror** — quality gate, 100% coverage, origin-only remotes, numbered stages, manifests.

## Phased roadmap

### Phase A — Repository substrate (this commit)

- [x] Wipe prior scaffold; mirror hail engineering structure
- [x] Governance: AGENTS, ai_instructions, GIT_REMOTES, quality gate, CI
- [x] Minimal `scripts/_config|_logging|_io`, `run_pipeline.py --dry-run`
- [x] AWS adapter skeleton (`gucm_aws`) with 100% coverage gate
- [x] Plan + empty research corpus directory

### Phase B — Research corpus

- [ ] Systematic literature harvest per peril (TC, SCS/hail, flood, wildfire, drought, coastal/SLR)
- [ ] Populate `docs/research_corpus/` with bibliographic records + method notes
- [ ] Fill `docs/literature_review.md` and draft `docs/methodology.md`
- [ ] Data inventory in `docs/DATA_AVAILABILITY.md` with license/access notes
- [ ] Pre-specify validation designs and uncertainty taxonomy

### Phase C — Shared physical backbone

- [ ] ERA5 / ERA5-Land feature cache (versioned checksums)
- [ ] Shared `ClimateState` stream for inter-peril dependence
- [ ] Global grid registry in `scripts/_config.py` (resolution versioned)
- [ ] Sparse event schema + CI dense-allocation guard

### Phase D — Per-peril pipelines (hail-style numbered stages)

For each in-scope peril, implement stages roughly:

`01 ingest → 02 NWP features → 03 validation obs → 04–08 historical events → 09–11 EVT/freq → 12 mask → 13 stochastic → 14 figures/ML-gov`

- [ ] Tropical cyclone (wind; later surge/inland flood coupling)
- [ ] Severe convective storm / hail (global extension from CONUS patterns)
- [ ] Riverine / pluvial flood
- [ ] Wildfire
- [ ] Drought
- [ ] Coastal inundation / SLR convolution

### Phase E — Multi-peril integration + UQ

- [ ] Shared catalog integration preserving climate-conditioned co-occurrence
- [ ] Outer-loop uncertainty quantification
- [ ] Cross-peril consistency audits (theonlymuffinbot + CI)

### Phase F — Validation + release

- [ ] Independent observational validation (stations, gauges, reports — validation only)
- [ ] Manuscript + Zenodo archive
- [ ] Tagged `v1.0.0` hazard release

## AI operating loop

```text
scientific intent → corpus synthesis → algorithm proposal → human accept/reject
  → theonlymuffinbot implements → quality_gate + CI → dry-run/smoke → human review
  → harden → manifest + docs → next slice
```

Human intervention is reserved for: scope, method acceptance, citation
integrity, release tagging, and secrets/credentials.

## Out of scope

- Earthquake / tsunami / volcanic eruption
- Exposure inventories, vulnerability/MDR, financial/treaty loss
- Paywalled datasets as primary inputs
- Dense global event cubes

## Immediate next actions

1. Expand `docs/DATA_AVAILABILITY.md` with concrete product IDs and access APIs.
2. Seed `docs/research_corpus/` with priority papers per peril.
3. Propose global grid + ClimateState contracts in `docs/methodology.md`.
4. Add Stage-01 ERA5 download skeleton once corpus + data licenses are listed.
