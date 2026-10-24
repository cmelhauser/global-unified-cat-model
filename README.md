# Global Unified Catastrophe Hazard Model (GUCM-H) — v0.2.0 (in development; last release v0.1.2)

[![Version](https://img.shields.io/badge/version-v0.2.0--dev-blue)]()
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()
[![CI](https://github.com/cmelhauser/global-unified-cat-model/actions/workflows/tests.yml/badge.svg)](https://github.com/cmelhauser/global-unified-cat-model/actions/workflows/tests.yml)

An open, AI-first, research-driven **global multi-peril catastrophe hazard module**
built only from free public NWP/reanalysis and observational data. Hazard-only —
no exposure, vulnerability, or financial loss.

**Project owner:** Christopher Melhauser · **AI collaborator:**
theonlymuffinbot

`theonlymuffinbot` is a composite AI collaboration identity spanning Anthropic
Claude Opus 5, Opus 5.5, Sonnet 5, and Sonnet 5.5, OpenAI GPT-5.6 Terra and Sol, the Cursor coding assistant, and xAI Grok 4.5 models. For
publication wording, see [`docs/MANUSCRIPT_ATTRIBUTION.md`](docs/MANUSCRIPT_ATTRIBUTION.md).

> The v0.2.0 line (in development) is research-first: it starts from a curated
> corpus and decision plan, and so far holds the H01 Stage A analysis code and
> the Stage B and C data retrieval tooling; peril science has not started.
> See [`docs/PLAN.md`](docs/PLAN.md),
> [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md), and
> [`docs/AGENT_OPERATING_MODEL.md`](docs/AGENT_OPERATING_MODEL.md).

Documentation, handoffs, licensing, release metadata, CLI help, and code
comments were last fully consistency-reviewed on 2026-09-29 (see the
[review record](docs/DOCUMENTATION_REVIEW.md)); later changes are recorded in
[`CHANGELOG.md`](CHANGELOG.md). That review did not change any H01 or
scientific authorization.

## Project status

The initial evidence and research-lead discovery inventory, including a
2023--2026 recency review, is complete and remains **unselected**. No peril
science, peril-local grid, or schema has been approved or implemented.
[Decision 0001](docs/decisions/0001-phase-1-evidence-gate.md) and
[Decision 0002](docs/decisions/0002-global-retrospective-tc-wind-pilot-intent.md)
are accepted: the pilot intent is global retrospective tropical-cyclone local
wind hazard. Before resuming its deliberately blocked D2--D7 proposal, the
project has accepted [Decision 0004](docs/decisions/0004-global-foundation-resequencing.md),
the **Global Foundation** charter for every in-scope
peril: common variables, comparative reanalysis roles, descriptive dependence
research, and regionalization. This prevents any peril model from being
designed around unexamined global assumptions; see the
[Global Foundation plan](docs/GLOBAL_FOUNDATION_PLAN.md) and
[all-peril dependency map](docs/PERIL_DEPENDENCY_MAP.md). The resulting
[GF3 governance](docs/decisions/0005-gf3-descriptive-dependence-governance.md)
is accepted and [Decision 0006](docs/decisions/0006-gf4a-synthetic-protocol-rehearsal.md)
authorizes a synthetic, no-primary-data protocol rehearsal only. Its
[passed control record](docs/GF4_A_SYNTHETIC_REHEARSAL.md) documents no-dense,
split/purge, multiplicity, and resource-declaration checks without data.
[Decision 0007](docs/decisions/0007-gf1-global-variable-governance.md) and
[Decision 0008](docs/decisions/0008-gf2-global-source-role-governance.md)
accept GF1 and GF2 **governance only**. [Decision 0009](docs/decisions/0009-gf4dp01-package-preparation-authorization.md)
authorized review-package preparation. [Decision 0010](docs/decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts the [GF4-DP-01-H01 research design](docs/GF4_DP_01_REVIEW_PACKAGE.md).
H01 candidate sources have proposed roles within that design only; this is not
a global source or product acceptance. H01-only owner terms decisions for
OISST, ERA5 and MERRA-2 are recorded, while
[Decision 0011](docs/decisions/0011-gf4dp01-h01-earthdata-terms-review.md)
permits only Christopher Melhauser's personal Earthdata account/terms review.

### H01 execution (GF4-DP-01)

The owner accepted the exact [H01 execution manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md)
on 2026-10-04, after independent review, and it is the authoritative record of
what is authorized. Execution runs in stages, each with its own gate:

| Stage | Scope | State |
|---|---|---|
| A | Code tested on synthetic data, a new environment lock, the configuration digest | Complete; gate recorded 2026-10-05 (revisions A.1 to A.4) |
| B | Static assets (three files); basin/ocean-mask ledger `1.0.0` | Complete; gate recorded 2026-10-14 |
| C | Dynamic data (OISST, ERA5 winds, MERRA-2); ledger `1.1.0` | Authorized 2026-10-14; OISST and MERRA-2 downloaded by the owner and verified 2026-10-21; the ERA5 winds file is outstanding; gate not recorded |
| D | The analysis run on the verified assets and its review | Held until the Stage C gate and the owner's separate go-ahead |

No scientific result, GF5 handoff, or peril-local D2--D7 work is authorized.
The OISST and MERRA-2 downloads were run and verified on 2026-10-21. What remains
is the ERA5 winds file; the AI then verifies it, freezes ledger `1.1.0`, and
records the Stage C gate, after which the owner gives the Stage D go-ahead (see
[`docs/NEXT_STEPS.md`](docs/NEXT_STEPS.md)). Owner decisions O1--O6 are all made and
recorded in the manifest. The supporting records are the
[owner review](docs/GF4_DP_01_H01_OWNER_REVIEW.md),
[access audit](docs/GF4_DP_01_H01_ACCESS_AUDIT.md),
[lineage audit](docs/GF4_DP_01_H01_LINEAGE_AUDIT.md),
[pre-execution design lock](docs/GF4_DP_01_H01_EXECUTION_DESIGN.md),
[basin ledger option set](docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md), and
[pre-registration option set](docs/GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md).

A version-independent branch/tag/release structure is implemented (`main` /
`develop` / annotated `vMAJOR.MINOR.PATCH` tags; see
[RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md)), and a macOS ARM64
[development environment lock](docs/ENVIRONMENT_LOCK.md) (2026-10-04) is
available; neither changes H01 authorization.

Settled 2026-09-15: release `v0.1.0`; SHA-256 as the H01 checksum algorithm; the
disclosed-conflict independent-reviewer arrangement; force-push and deletion
protection on `main`. The repository was private at that date, stays private,
and is kept ready for publication; making it public is a separate owner
decision (2026-10-16). Settled 2026-09-22: release `v0.1.1`, and the full
statistical pre-registration (inner split, block unit, effective-support rule,
resampling, multiplicity family and procedure, climate-regime scope, and
stability and result-class criteria), recorded in the
[manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md) section 3. Settled 2026-10-01:
release `v0.1.2` and the basin/ocean-mask selection (owner choice 3), made by
delegation from the
[basin ledger option set](docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md) and
recorded in the same section. The v0.2.0 release is prepared after the Stage C
gate; the owner tags it.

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
| 7 | `./scripts/quality_gate.sh` before every commit; CI green on `main` / `develop` |

## Repository layout

```text
global-unified-cat-model/
|-- AGENTS.md                 <- agent operating guide (read first)
|-- docs/PLAN.md              <- master build plan (research → pipeline → validate)
|-- docs/                     <- methodology, corpus, operator docs
|-- scripts/                  <- shared helpers, the H01 analysis package (scripts/h01/), Stage C tools
|-- run_pipeline.py           <- orchestrator (dry-run ready)
|-- tests/                    <- offline unit/contract tests (100% statement+branch coverage)
|-- aws/                      <- optional cloud adapter skeleton (gucm_aws)
|-- data/                     <- generated outputs (gitignored)
|-- logs/                     <- run logs (gitignored)
|-- .github/                  <- CI + issue/PR templates
```

## Quick start

```bash
micromamba create --name gucm --file environment/osx-arm64-explicit.lock
micromamba activate gucm
python -m pip install --no-build-isolation --no-deps -e ".[aws,dev]"
./scripts/quality_gate.sh
python3 run_pipeline.py --dry-run
```

The checked-in lock is for macOS ARM64. See
[`docs/ENVIRONMENT_LOCK.md`](docs/ENVIRONMENT_LOCK.md) for package integrity,
the platform boundary, and how to create a new lock.

## Documentation

| Doc | Purpose |
|-----|---------|
| [`docs/PLAN.md`](docs/PLAN.md) | Master plan — research corpus → algorithms → pipeline → validation |
| [`docs/GLOBAL_FOUNDATION_PLAN.md`](docs/GLOBAL_FOUNDATION_PLAN.md) | All-peril GF0 sequence, accepted GF1/GF2/GF3 governance and GF4-A controls, and the staged H01 execution (Stage D held) |
| [`docs/GLOBAL_FOUNDATION_OWNER_REVIEW.md`](docs/GLOBAL_FOUNDATION_OWNER_REVIEW.md) | Owner-review evidence for accepted GF1/GF2 governance and the H01 design decision |
| [`docs/GF4_DP_01_REVIEW_PACKAGE.md`](docs/GF4_DP_01_REVIEW_PACKAGE.md) | Accepted H01 research design; candidate sources have H01-scoped proposed roles only |
| [`docs/GF4_DP_01_EXECUTION_MANIFEST.md`](docs/GF4_DP_01_EXECUTION_MANIFEST.md) | Owner-accepted (2026-10-04) H01 execution manifest: pre-registration, basin/ocean-mask selection, the Stage A and B gate records, and the Stage C gate draft |
| [`docs/GF4_DP_01_H01_OWNER_REVIEW.md`](docs/GF4_DP_01_H01_OWNER_REVIEW.md) | Owner pre-execution review ledger: recorded owner choices; no evidence action remains; not itself an execution acceptance |
| [`docs/GF4_DP_01_H01_ACCESS_AUDIT.md`](docs/GF4_DP_01_H01_ACCESS_AUDIT.md) | Documentation-only official-source/access evidence; Decision 0011 permits only the owner's Earthdata account/terms review, not a data or retention decision |
| [`docs/GF4_DP_01_H01_LINEAGE_AUDIT.md`](docs/GF4_DP_01_H01_LINEAGE_AUDIT.md) | Documentation-only provenance/pairwise-restriction evidence; no validation or execution conclusion |
| [`docs/GF4_DP_01_H01_EXECUTION_DESIGN.md`](docs/GF4_DP_01_H01_EXECUTION_DESIGN.md) | No-data support, split, UQ, reproducibility, and review locks behind the accepted manifest |
| [`docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md`](docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md) | Owner option set for the basin/ocean-mask ledger (owner choice 3); selection recorded 2026-10-01 by delegation |
| [`docs/GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md`](docs/GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md) | Owner option set for the statistical lock (owner choice 4); selections recorded 2026-09-22 |
| [`docs/GF4_A_SYNTHETIC_REHEARSAL.md`](docs/GF4_A_SYNTHETIC_REHEARSAL.md) | Passed Decision 0006 synthetic-only control record; no data or H01 execution authority |
| [`docs/GF4_CONTROLLED_STUDY_PACKAGE.md`](docs/GF4_CONTROLLED_STUDY_PACKAGE.md) | Accepted synthetic GF4-A scope and data-bearing GF4-DP-01 acceptance requirements |
| [`docs/GLOBAL_VARIABLE_ONTOLOGY.md`](docs/GLOBAL_VARIABLE_ONTOLOGY.md) | Accepted source-agnostic GF1 governance; no variable, product, or method selection |
| [`docs/REANALYSIS_SELECTION_PROTOCOL.md`](docs/REANALYSIS_SELECTION_PROTOCOL.md) | Accepted GF2 source-role governance; no source, terms, or validation selection |
| [`docs/GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md`](docs/GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md) | Accepted GF3 descriptive-association/dependence safeguards; no generative model |
| [`docs/REGIONALIZATION_FRAMEWORK.md`](docs/REGIONALIZATION_FRAMEWORK.md) | Accepted GF3 global-to-regional crosswalk and transfer governance |
| [`docs/PERIL_DEPENDENCY_MAP.md`](docs/PERIL_DEPENDENCY_MAP.md) | Shared-context, regionalization, validation, and cross-peril boundaries for every in-scope peril |
| [`docs/NEXT_STEPS.md`](docs/NEXT_STEPS.md) | What happens next: Stage C downloads and gate, promotion, v0.2.0, Stage D, owner decisions that can wait |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Target repository, provenance, and sparse-contract boundaries |
| [`docs/AGENT_OPERATING_MODEL.md`](docs/AGENT_OPERATING_MODEL.md) | Parallel work lanes and single-writer integration rules |
| [`docs/AGENT_HANDOFF.md`](docs/AGENT_HANDOFF.md) | Canonical current-state handoff for Cursor, Claude, Codex, ChatGPT, and human collaborators |
| [`docs/DOCUMENTATION_REVIEW.md`](docs/DOCUMENTATION_REVIEW.md) | 2026-09-29 snapshot of the documentation/handoff consistency review |
| [`docs/ENVIRONMENT_LOCK.md`](docs/ENVIRONMENT_LOCK.md) | Immutable macOS ARM64 development environment, validation record, and new-lock protocol |
| [`AGENTS.md`](AGENTS.md) | Rules for humans + theonlymuffinbot |
| [`docs/ai_instructions.md`](docs/ai_instructions.md) | Always / never for agents |
| [`docs/GIT_REMOTES.md`](docs/GIT_REMOTES.md) | Origin-only git policy |
| [`docs/DATA_AVAILABILITY.md`](docs/DATA_AVAILABILITY.md) | Public research leads and data-admission status |
| [`docs/literature_review.md`](docs/literature_review.md) | Living research corpus index |
| [`docs/RECENT_EVIDENCE_SYNTHESIS.md`](docs/RECENT_EVIDENCE_SYNTHESIS.md) | Current state-of-the-art evidence and decision gates |
| [`docs/DECISION_REGISTER.md`](docs/DECISION_REGISTER.md) | Ordered owner decisions, status, and implementation boundaries |
| [`docs/decisions/0007-gf1-global-variable-governance.md`](docs/decisions/0007-gf1-global-variable-governance.md) | Accepted GF1 physical-variable and leakage governance only |
| [`docs/decisions/0008-gf2-global-source-role-governance.md`](docs/decisions/0008-gf2-global-source-role-governance.md) | Accepted GF2 source-role, terms, and lineage governance only |
| [`docs/decisions/0009-gf4dp01-package-preparation-authorization.md`](docs/decisions/0009-gf4dp01-package-preparation-authorization.md) | Scope-limited authorization to prepare the proposed GF4-DP-01 review package only |
| [`docs/decisions/0010-gf4dp01-h01-design-acceptance.md`](docs/decisions/0010-gf4dp01-h01-design-acceptance.md) | Accepted H01 research design with a hard pre-execution hold; no execution authority |
| [`docs/decisions/0011-gf4dp01-h01-earthdata-terms-review.md`](docs/decisions/0011-gf4dp01-h01-earthdata-terms-review.md) | Accepted owner-only Earthdata account/terms review exception; no data action |
| [`docs/PRE_DECISION_READINESS.md`](docs/PRE_DECISION_READINESS.md) | Audit snapshot (2026-10-03) and no-go boundaries |
| [`docs/PILOT_DECISION_PACKAGE.md`](docs/PILOT_DECISION_PACKAGE.md) | Required D2--D7 peril-local decision template |
| [`docs/methodology.md`](docs/methodology.md) | Corpus- and decision-backed methods (currently intentionally unselected) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Branch / PR / quality-gate workflow |

## Data sources and attribution

This project is independent: it is not affiliated with, endorsed by, or
sponsored by NOAA, NASA, ECMWF, the Copernicus programme, or any other data
provider named in this repository. The repository contains no provider data;
each source's terms apply to anyone who downloads it, and the owner's reading of
them is recorded in [`docs/DATA_AVAILABILITY.md`](docs/DATA_AVAILABILITY.md) and
the [H01 manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md). Cite the data
providers as their attribution notices require.

## License

MIT License — see [`LICENSE`](LICENSE). The repository's original code and
documentation are released under the MIT License, copyright (c) 2026
Christopher Melhauser (GitHub: cmelhauser). Reuse must keep the copyright and permission notice;
crediting Christopher Melhauser and theonlymuffinbot in publications is
requested, and see [`AUTHORS.md`](AUTHORS.md).
