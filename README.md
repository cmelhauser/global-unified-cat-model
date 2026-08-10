# Global Unified Catastrophe Hazard Model (GUCM-H) — v0.0.1

[![Version](https://img.shields.io/badge/version-v0.0.1-blue)]()
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()
[![CI](https://github.com/cmelhauser/global-unified-cat-model/actions/workflows/tests.yml/badge.svg)](https://github.com/cmelhauser/global-unified-cat-model/actions/workflows/tests.yml)

An open, AI-first, research-driven **global multi-peril catastrophe hazard module**
built only from free public NWP/reanalysis and observational data. Hazard-only —
no exposure, vulnerability, or financial loss.

**Active development branch:** `v0.0.1` · **AI collaborator:** `theonlymuffinbot`

> Greenfield reset (2026-08-09). Prior scaffold removed. This repository now
> mirrors the engineering structure and governance of
> [`us-hail-cat-model`](https://github.com/cmelhauser/us-hail-cat-model) and
> starts from a research corpus + plan before pipeline science lands.
> See [`docs/PLAN.md`](docs/PLAN.md),
> [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md), and
> [`docs/AGENT_OPERATING_MODEL.md`](docs/AGENT_OPERATING_MODEL.md).

## Project status

The initial evidence and research-lead discovery inventory, including a
2023--2026 recency review, is complete and remains **unselected**. No peril
science, production data retrieval, grid, or schema has been approved or
implemented. [Decision 0001](docs/decisions/0001-phase-1-evidence-gate.md) and
[Decision 0002](docs/decisions/0002-global-retrospective-tc-wind-pilot-intent.md)
are accepted: the pilot intent is global retrospective tropical-cyclone local
wind hazard. Before resuming its deliberately blocked D2--D7 proposal, the
project has accepted [Decision 0004](docs/decisions/0004-global-foundation-resequencing.md),
the **Global Foundation** charter for every in-scope
peril: common variables, comparative reanalysis roles, descriptive dependence
research, and regionalization. This prevents any peril model from being
designed around unexamined global assumptions; see the
[Global Foundation plan](docs/GLOBAL_FOUNDATION_PLAN.md) and
[all-peril dependency map](docs/PERIL_DEPENDENCY_MAP.md).

---

## Vision

Build, test, and validate a global catastrophe **hazard** model that:

1. Uses **only free public data** (NOAA, ECMWF/ERA5, radar, satellite, METAR/ASOS,
   surface networks, open TC archives, open fire/flood products, etc.).
2. Starts from a curated **research corpus** and state-of-the-art methods.
3. Uses **AI (theonlymuffinbot) wherever possible** for literature synthesis,
   algorithm design, coding, testing, monitoring, and pipeline operation —
   with minimal human intervention beyond scientific direction and acceptance.
4. Produces auditable sparse stochastic catalogs and return-period hazard surfaces.

## Non-negotiables

| # | Rule |
|---|------|
| 1 | Public / open data only — no paywalled primary inputs |
| 2 | Hazard-only — no exposure, vulnerability, or insured-loss modules |
| 3 | Earthquake / tsunami / volcanic eruption out of scope (not ERA5-conditionable) |
| 4 | Sparse `(rows, cols, vals)` event representation — never dense global cubes |
| 5 | Sole remote is `origin` → `cmelhauser/global-unified-cat-model` |
| 6 | All AI work credited as **theonlymuffinbot** |
| 7 | `./scripts/quality_gate.sh` before every commit; CI green on `main` / `v*` |

## Repository layout

```text
global-unified-cat-model/
|-- AGENTS.md                 <- agent operating guide (read first)
|-- docs/PLAN.md              <- master build plan (research → pipeline → validate)
|-- docs/                     <- methodology, corpus, operator docs
|-- scripts/                  <- shared helpers + future numbered stages
|-- run_pipeline.py           <- orchestrator (dry-run ready)
|-- tests/                    <- offline unit/contract tests (100% scripts coverage)
|-- aws/                      <- optional cloud adapter skeleton (gucm_aws)
|-- data/                     <- generated outputs (gitignored)
|-- logs/                     <- run logs (gitignored)
|-- .github/                  <- CI + issue/PR templates
|-- .cursor/                  <- commit quality-gate hook
```

Companion pattern references (not upstream remotes):

- [`us-hail-cat-model`](https://github.com/cmelhauser/us-hail-cat-model)
- [`us-hurricane-cat-model`](https://github.com/cmelhauser/us-hurricane-cat-model)

## Quick start

```bash
micromamba create -f environment.yml
micromamba activate gucm
pip install -e ".[aws,dev]"
./scripts/quality_gate.sh
python3 run_pipeline.py --dry-run
```

## Documentation

| Doc | Purpose |
|-----|---------|
| [`docs/PLAN.md`](docs/PLAN.md) | Master plan — research corpus → algorithms → pipeline → validation |
| [`docs/GLOBAL_FOUNDATION_PLAN.md`](docs/GLOBAL_FOUNDATION_PLAN.md) | Accepted all-peril GF0 sequencing; GF1--GF3 research/design gates and parallel agent waves |
| [`docs/GLOBAL_VARIABLE_ONTOLOGY.md`](docs/GLOBAL_VARIABLE_ONTOLOGY.md) | Proposed source-agnostic common-variable roles and admission rules |
| [`docs/REANALYSIS_SELECTION_PROTOCOL.md`](docs/REANALYSIS_SELECTION_PROTOCOL.md) | Proposed layered reanalysis/source-role comparison protocol |
| [`docs/GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md`](docs/GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md) | Proposed global association/dependence research safeguards |
| [`docs/REGIONALIZATION_FRAMEWORK.md`](docs/REGIONALIZATION_FRAMEWORK.md) | Proposed global-to-regional crosswalk and transfer framework |
| [`docs/PERIL_DEPENDENCY_MAP.md`](docs/PERIL_DEPENDENCY_MAP.md) | Shared-context, regionalization, validation, and cross-peril boundaries for every in-scope peril |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Target repository, provenance, and sparse-contract boundaries |
| [`docs/AGENT_OPERATING_MODEL.md`](docs/AGENT_OPERATING_MODEL.md) | Parallel work lanes and single-writer integration rules |
| [`docs/AGENT_HANDOFF.md`](docs/AGENT_HANDOFF.md) | Tool-neutral, current-state onboarding and handoff guide |
| [`AGENTS.md`](AGENTS.md) | Rules for humans + theonlymuffinbot |
| [`docs/ai_instructions.md`](docs/ai_instructions.md) | Always / never for agents |
| [`docs/GIT_REMOTES.md`](docs/GIT_REMOTES.md) | Origin-only git policy |
| [`docs/DATA_AVAILABILITY.md`](docs/DATA_AVAILABILITY.md) | Public research leads and data-admission status |
| [`docs/literature_review.md`](docs/literature_review.md) | Living research corpus index |
| [`docs/RECENT_EVIDENCE_SYNTHESIS.md`](docs/RECENT_EVIDENCE_SYNTHESIS.md) | Current state-of-the-art evidence and decision gates |
| [`docs/DECISION_REGISTER.md`](docs/DECISION_REGISTER.md) | Ordered owner decisions, status, and implementation boundaries |
| [`docs/PRE_DECISION_READINESS.md`](docs/PRE_DECISION_READINESS.md) | Final readiness audit and no-go boundaries |
| [`docs/PILOT_DECISION_PACKAGE.md`](docs/PILOT_DECISION_PACKAGE.md) | Required D2--D7 peril-local decision template |
| [`docs/methodology.md`](docs/methodology.md) | Corpus- and decision-backed methods (currently intentionally unselected) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Branch / PR / quality-gate workflow |

## License

MIT — see [`LICENSE`](LICENSE). Copyright (c) 2026 Christopher Melhauser and theonlymuffinbot.
