# AGENTS.md — Global Unified Catastrophe Hazard Model v0.2.0

For AI agents and developers. Read this before touching code, docs, pipeline
state, or git.

**Project identities:** Scientific direction and accountability remain with
**Christopher Melhauser**. All AI collaboration is credited under the
pseudonym **theonlymuffinbot**. The original repository code and documentation
are released under the MIT License (reuse keeps the copyright and permission
notice); crediting the identities in publications is requested, not a legal
condition. The sole code remote is `origin` →
`cmelhauser/global-unified-cat-model`.

`theonlymuffinbot` is a composite AI collaboration identity spanning Anthropic
Claude Opus 5, Opus 5.5, Sonnet 5, and Sonnet 5.5, OpenAI GPT-5.6 Terra and
Sol, the Cursor coding assistant, and xAI Grok 4.5 models. For
manuscripts and reports, use `docs/MANUSCRIPT_ATTRIBUTION.md`. Christopher
Melhauser remains the scientific/accountability identity.

Last reviewed: 2026-09-29 ([documentation and handoff review](docs/DOCUMENTATION_REVIEW.md)
passed; no decision gate changed). Later changes are recorded in
[`CHANGELOG.md`](CHANGELOG.md).

Last state update: 2026-11-30 (the owner erased the WD drive: no H01 data is retained, the retention location `/Volumes/WD/gucm-h01/` is withdrawn, revision C.1 closed unfinished, and all Stage B and C data are to be downloaded again; the Stage D decisions of 2026-11-04 stand). The owner accepted the exact H01 execution
manifest on 2026-10-04, after independent review. Stage A (2026-10-05) and
Stage B (2026-10-14) are complete and their gates recorded. Stage C (dynamic
data) is complete: the owner ran the downloads, all OISST days, MERRA-2 months
and the ERA5 winds file are retained and verified, ledger `1.1.0` is frozen, and
the AI recorded the gate on 2026-10-29 and the owner accepted it on 2026-10-31. Stage D stays held until the data are downloaded and verified again and the owner gives the separate go-ahead. The one forward-looking list is
[`docs/NEXT_STEPS.md`](docs/NEXT_STEPS.md). Releases `v0.1.0` (2026-09-15),
`v0.1.1` (2026-09-22), and `v0.1.2` (2026-10-01) are engineering releases and
move no research gate; `v0.2.0` (release commit 2026-10-31) was tagged by the owner on 2026-11-04. The repository is private, kept ready for publication; making it public
is a separate owner decision. D1 TC intent is retained; GF0/GF3, synthetic-only
GF4-A, and GF1/GF2 governance are accepted; Decision 0010 accepts the
GF4-DP-01 H01 research design, and Decision 0011 accepts only Christopher
Melhauser's Earthdata account/terms review. GF5 and D2--D7 remain blocked. See
"Open owner-only items" below.

## Open owner-only items

None of the items below can be performed by an AI agent; each requires
Christopher Melhauser's personal action. An agent may prepare supporting
documentation but must not perform the action itself.

| # | Item | Blocks |
|---|------|--------|
| 1 | Choose and re-secure a new H01 retention location, then download the Stage B and Stage C data again (the WD drive was erased 2026-11-30) | H01 Stage D |
| 2 | Give or withhold the Stage D go-ahead (decisions made 2026-11-04: the AI runs it, results record `h01-results-v1`, a separate AI agent panel reviews) | H01 Stage D |

Settled 2026-09-15 by the owner: release `v0.1.0`; SHA-256 as the H01 checksum algorithm; the disclosed-conflict independent-reviewer arrangement; force-push and deletion protection on `main`. The repository was private at that date and stays private; it is kept ready for publication, and making it public is a separate owner decision (2026-10-16).

Settled 2026-09-22 by the owner: release `v0.1.1`; the full H01 statistical pre-registration (inner split, season-year block unit and eligibility, effective-support rule, resampling and interval method, multiplicity family and Benjamini--Yekutieli procedure, climate regimes out of scope (replaced on 2026-10-03 by R2 option (b), a RONI regime sensitivity), and the stability and result-class criteria), recorded in [manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md) section 3, reviewed and accepted with the manifest on 2026-10-04.

Settled 2026-10-01 by the owner: release `v0.1.2`; the H01 basin/ocean-mask selection (owner choice 3), made by delegation to the AI contributor from the [basin ledger option set](docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md) and recorded in [manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md) section 3, reviewed and accepted with the manifest on 2026-10-04 (the divides passed a coastline check on 2026-10-02).

Settled 2026-10-04 by the owner: **the exact H01 execution manifest accepted (section 5); Stage A only is authorized.** Stage A is complete: its gate (code `61e0b7f`, lock `65d50807…1d05`, configuration digest `606a9c0d…dfef`, peak memory under 0.5 GiB; revised A.1 to A.5, current source digest `0be2d5c7…03bd`) was recorded and reviewer-accepted on 2026-10-05.

Settled 2026-10-03 by the owner: the OISST, ERA5, and MERRA-2 terms rows (product line, licence review, attribution, and H01-only use, private five-year retention, and no redistribution for all three), a storage cap of 1 TB on the WD drive so full MERRA-2 granules are kept; the WD retention volume re-secured (encrypted, ownership enabled, `gucm-h01` mode `700`) and re-verified; the Decision 0011 Earthdata evidence (ESDIS Earthdata Login Guidelines v1.2, accepted 2026-10-03, no restrictions), which closes that exception; and the reviewer's acceptance of the review plan; recorded in [manifest](docs/GF4_DP_01_EXECUTION_MANIFEST.md) sections 1 and 4.

## What this project is

A **global multi-peril catastrophe hazard module** built from free public NWP
and observational data, with an AI-first development and operations loop
(theonlymuffinbot). Hazard-only. Starts from a research corpus before science
stages are implemented.

- Version: **0.2.0** (tag `v0.2.0`, 2026-11-04, on the 2026-10-31 release commit)
- Active branch: **`develop`**; releases are tags `vX.Y.Z` on `main` (see [release process](docs/RELEASE_PROCESS.md))
- Output: gridded multi-peril hazard (eventual); not financial loss
- Pipeline: the H01 Stage A analysis package (`scripts/h01/`) is complete, Stage C data retrieval is complete (gate recorded 2026-10-29) and Stage D is held; peril stages are TBD from PLAN
- Python: 3.10+ (current immutable macOS ARM64 development lock: Python 3.12.14)

## Non-negotiable rules

| # | Rule |
|---|------|
| 1 | Public / open data only. No paywalled primary inputs. |
| 2 | Hazard-only. No exposure, vulnerability, MDR, or insured-loss code. |
| 3 | Earthquake / tsunami / volcanic eruption are out of scope. |
| 4 | Sparse `(rows, cols, vals)` for events. Never materialize dense global cubes. |
| 5 | Grid / physical constants shared across stages live in `scripts/_config.py`; stage-local constants live with their stage. |
| 6 | Sole remote: **`origin`** (`cmelhauser/global-unified-cat-model`). See `docs/GIT_REMOTES.md`. |
| 7 | Credit AI work as **theonlymuffinbot**. |
| 8 | Before every commit: `./scripts/quality_gate.sh`. No `--no-verify` unless user orders it. |
| 9 | Keep **100%** statement *and branch* coverage on `scripts/` + `run_pipeline.py` and on `gucm_aws` + `run_pipeline_aws.py`, and keep `mypy` clean on both and Pylint at 10.00/10 (`scripts/run_pylint.sh`). |
| 10 | Update tests + docs in the same change. Sync `AGENTS.md` / `docs/ai_instructions.md`. |
| 11 | Research corpus first: do not invent shared/global or peril science without citing corpus entries in `docs/literature_review.md` / `docs/research_corpus/`. |
| 12 | Physics → statistics → ML. ML requires baseline, OOS validation, tolerance, OOD detector, fallback. |
| 13 | For macOS ARM64 reproducibility, use `environment/osx-arm64-explicit.lock`; changes require the documented new-lock protocol and full quality gate. |
| 14 | Do not edit the frozen H01 source set (`scripts/__init__.py`, `scripts/_config.py`, `scripts/_logging.py`, `scripts/h01/*.py`) without an owner-approved Stage A revision: the Stage D plan binds its digest (`scripts.h01.runner.source_digest()`). |

## Repository layout

```text
|-- AGENTS.md
|-- LICENSE                        # MIT License
|-- AUTHORS.md                     # courtesy credit; not a legal condition of reuse
|-- CITATION.cff                   # citation metadata (version tracks pyproject.toml)
|-- .zenodo.json                   # archive metadata (version tracks pyproject.toml)
|-- CHANGELOG.md
|-- docs/MANUSCRIPT_ATTRIBUTION.md # reusable AI model-provenance statement
|-- docs/PLAN.md
|-- docs/ai_instructions.md
|-- docs/AGENT_HANDOFF.md          # start here for live decision state
|-- docs/DOCUMENTATION_REVIEW.md   # 2026-09-29 snapshot, superseded by the manifest and CHANGELOG
|-- docs/ENVIRONMENT_LOCK.md       # immutable development-lock scope and update protocol
|-- docs/DECISION_REGISTER.md
|-- docs/decisions/0001..0011.md   # accepted / paused owner records
|-- docs/GF4_DP_01_REVIEW_PACKAGE.md
|-- docs/GF4_DP_01_EXECUTION_MANIFEST.md   # owner-accepted; Stage A, B and C gates recorded
|-- docs/GF4_DP_01_H01_OWNER_REVIEW.md
|-- docs/GF4_DP_01_H01_ACCESS_AUDIT.md
|-- docs/GF4_DP_01_H01_LINEAGE_AUDIT.md
|-- docs/GF4_DP_01_H01_EXECUTION_DESIGN.md
|-- docs/GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md      # owner option set; selection recorded 2026-10-01
|-- docs/GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md   # option set; selections recorded 2026-09-22
|-- docs/GLOBAL_FOUNDATION_PLAN.md
|-- docs/PERIL_DEPENDENCY_MAP.md
|-- docs/GIT_REMOTES.md
|-- docs/RELEASE_PROCESS.md        # branch, tag, and release structure
|-- docs/NEXT_STEPS.md             # the one forward-looking list; update it when a step finishes
|-- docs/literature_review.md
|-- docs/methodology.md
|-- docs/research_corpus/
|-- docs/ARCHITECTURE.md
|-- docs/AGENT_OPERATING_MODEL.md
|-- schemas/
|-- environment/osx-arm64-explicit.lock
|-- environment.yml                # reviewable solver specification, not a lock
|-- scripts/_config.py
|-- scripts/_logging.py
|-- scripts/_io.py
|-- scripts/h01/                   # H01 analysis package (Stage A, frozen at the bound source digest)
|-- scripts/check_policy_consistency.py
|-- scripts/gf4a_synthetic_rehearsal.py  # Decision 0006 synthetic control; hash bound in the H01 manifest
|-- scripts/h01_stage_c.py         # H01 Stage C request records, fetch lists, verification, ledger plan and comparison (no credential; the owner ran the fetches)
|-- scripts/h01_stage_c_fetch.sh   # the owner-run Stage C fetch script
|-- scripts/setup_git_remotes.sh
|-- scripts/quality_gate.sh
|-- scripts/run_pylint.sh          # Pylint wrapper (10.00/10 required)
|-- .pre-commit-config.yaml        # optional hooks; the installed set runs the full quality gate
|-- run_pipeline.py
|-- tests/
|-- aws/gucm_aws/
|-- aws/tests/
|-- .github/                       # CI, Dependabot, issue and PR templates
|-- aws/run_pipeline_aws.py
```

## Default workflow for theonlymuffinbot

1. Read `README.md` → this file → `docs/AGENT_HANDOFF.md` → accepted
   `docs/DOCUMENTATION_REVIEW.md` →
   `docs/decisions/0004-global-foundation-resequencing.md` →
   `docs/decisions/0005-gf3-descriptive-dependence-governance.md` →
   `docs/decisions/0006-gf4a-synthetic-protocol-rehearsal.md` →
   `docs/decisions/0007-gf1-global-variable-governance.md` →
   `docs/decisions/0008-gf2-global-source-role-governance.md` →
   `docs/decisions/0009-gf4dp01-package-preparation-authorization.md` →
   `docs/decisions/0010-gf4dp01-h01-design-acceptance.md` →
   `docs/decisions/0011-gf4dp01-h01-earthdata-terms-review.md` →
   `docs/GF4_DP_01_REVIEW_PACKAGE.md` →
   `docs/GF4_DP_01_EXECUTION_MANIFEST.md` →
   `docs/GF4_DP_01_H01_OWNER_REVIEW.md` →
   `docs/GF4_DP_01_H01_ACCESS_AUDIT.md` →
   `docs/GF4_DP_01_H01_LINEAGE_AUDIT.md` →
   `docs/GF4_DP_01_H01_EXECUTION_DESIGN.md` →
   `docs/DECISION_REGISTER.md` → `docs/PLAN.md` → relevant docs. Decision
   0004 governs all-peril sequencing; Decision 0005 accepts GF3 governance and
   Decision 0006 permits only synthetic/no-primary-data GF4-A checks; its
   completed [control rehearsal record](docs/GF4_A_SYNTHETIC_REHEARSAL.md)
   supplies no H01 execution authority.
   Decisions 0007 and 0008 accept governance only; Decision 0009 permits
   review-package preparation; Decision 0010 accepts H01's research design
   only, subject to a hard pre-execution hold. Decision 0011 permits only the
   owner's Earthdata account/terms review, not a data action. Candidate sources retain
   H01-scoped proposed roles and are not globally accepted. The owner-review
   package records scoped owner decisions; the execution manifest it fed is
   accepted, but do not infer execution authority from the review ledger. The companion audits/lock records do not accept
   terms, credentials, assets, retention, or execution; the owner-review ledger
   itself never authorizes execution. Decision 0003 is a paused TC-only branch.
   Before proposing any
   GF4-DP review or regional/peril work, also read
   `docs/GLOBAL_FOUNDATION_PLAN.md`, `docs/GF4_DP_01_REVIEW_PACKAGE.md`,
   `docs/GF4_DP_01_EXECUTION_MANIFEST.md`, `docs/PERIL_DEPENDENCY_MAP.md`, and,
   after it is accepted, the applicable `docs/GLOBAL_CONTEXT_CONTRACT.md`.
2. Prefer corpus-backed method choices; flag missing citations.
3. Only after the applicable decisions are accepted, implement the smallest
   vertical slice with tests + docs.
4. Run `./scripts/quality_gate.sh` before committing, and update `docs/NEXT_STEPS.md` when a step finishes or changes.
5. Push only to `origin`. Topic-branch PRs target `develop`; `develop` reaches
   `main` only through the promote step in
   [RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md).

## Parallel AI work

Use `docs/AGENT_OPERATING_MODEL.md` when dividing work. Give each agent a
bounded deliverable and exclusive file ownership. Keep a single writer for
shared contracts, constants, plans, methodology, data indexes, CI, and package
configuration. Research agents collect comparable evidence. GF0 applies to
every in-scope peril. GF1, GF2, and GF3 governance are accepted, while Decision
0006 authorizes only a synthetic/no-primary-data rehearsal, whose completed
control record supplies no H01 execution authority. Decision 0010
accepts the H01 research design with a hard pre-execution hold; its candidate
source roles are proposed within H01 only and are not a global source or product
acceptance. Decision 0011 permits only the owner's Earthdata account/terms
review. On 2026-10-04 the owner accepted the exact H01 execution manifest (section 5), lifting the hard pre-execution hold for Stage A only: H01 analysis code tested on synthetic fixtures, a new environment lock with NetCDF/GRIB readers, and the configuration digest. Stage A is complete: its gate (code `61e0b7f`, lock `65d50807…1d05`, configuration digest `606a9c0d…dfef`, peak memory under 0.5 GiB; revised A.1 to A.5, current source digest `0be2d5c7…03bd`) was recorded and reviewer-accepted on 2026-10-05. Stage C is complete, so every further provider request, credential use, retrieval, cache, and analysis stays held. An AI agent never uses a credential. No GF5 handoff or
peril D2--D7 work is authorized. Stage B was authorized on 2026-10-05 and completed on 2026-10-14: its files
are retained and verified, ledger `1.0.0` is frozen, and its gate is recorded.
Stage C was authorized on 2026-10-14: the AI prepared the request records and
fetch lists and the owner ran the downloads. The Stage C gate was recorded on
2026-10-29 (all assets retained and verified, ledger `1.1.0` frozen; the owner
accepted it on 2026-10-31), and Stage D stays held; the next steps are in
[`docs/NEXT_STEPS.md`](docs/NEXT_STEPS.md). Every later regional or
peril package must declare its applicable Global Context Contract and
dependency-map boundaries. Only GF5 plus a compatible accepted D2--D7 package
authorizes a peril science implementation.
