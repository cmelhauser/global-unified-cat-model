# AI Instructions — GUCM-H v0.2.0

**Project identities:** Credit scientific direction and accountability to
**Christopher Melhauser**. Credit all AI work as **theonlymuffinbot**.
Original repository code and documentation are released under the MIT License
(reuse keeps the copyright and permission notice); crediting the identities in
publications is requested, not a legal condition. Sole remote: `origin`
(`cmelhauser/global-unified-cat-model`). See `docs/GIT_REMOTES.md`.

`theonlymuffinbot` is a composite AI collaboration identity spanning Anthropic
Claude Opus 5, Opus 5.5, Sonnet 5, and Sonnet 5.5, OpenAI GPT-5.6 Terra and Sol, the Cursor coding assistant, and xAI Grok 4.5 models. Use
`docs/MANUSCRIPT_ATTRIBUTION.md` for publication wording; do not describe the
AI systems as holding scientific authority, copyright, or legal rights.

## Always do

1. Read `README.md`, `AGENTS.md`, `docs/AGENT_HANDOFF.md`, accepted
   `docs/decisions/0004-global-foundation-resequencing.md`,
   `docs/decisions/0005-gf3-descriptive-dependence-governance.md`,
   `docs/decisions/0006-gf4a-synthetic-protocol-rehearsal.md`,
   `docs/decisions/0007-gf1-global-variable-governance.md`,
   `docs/decisions/0008-gf2-global-source-role-governance.md`,
   `docs/decisions/0009-gf4dp01-package-preparation-authorization.md`,
   `docs/decisions/0010-gf4dp01-h01-design-acceptance.md`,
   `docs/decisions/0011-gf4dp01-h01-earthdata-terms-review.md`,
   `docs/GF4_DP_01_REVIEW_PACKAGE.md`,
   `docs/GF4_DP_01_EXECUTION_MANIFEST.md`,
   `docs/GF4_DP_01_H01_OWNER_REVIEW.md`,
   `docs/GF4_DP_01_H01_ACCESS_AUDIT.md`,
   `docs/GF4_DP_01_H01_LINEAGE_AUDIT.md`,
   `docs/GF4_DP_01_H01_EXECUTION_DESIGN.md`,
   `docs/ENVIRONMENT_LOCK.md`,
   `docs/DOCUMENTATION_REVIEW.md`,
   `docs/DECISION_REGISTER.md`, and `docs/PLAN.md` before implementing.
   Decision 0004 governs all-peril sequencing; Decision 0005 accepts GF3
   governance and Decision 0006 permits only the synthetic/no-primary-data
   GF4-A rehearsal; its [passed control record](GF4_A_SYNTHETIC_REHEARSAL.md)
   supplies no H01 execution authority. Decisions 0007 and 0008 accept GF1/GF2 governance only;
   Decision 0009 permits H01 review-package preparation and Decision 0010
   accepts the H01 research design with a hard pre-execution hold. Decision
   0011 permits only the owner's Earthdata account/terms review. Candidate
   sources retain H01-scoped proposed roles only. Decision 0003 is a paused
   TC-only branch. When Global Foundation work is active, also read
   `docs/GLOBAL_FOUNDATION_PLAN.md`, `docs/GF4_DP_01_REVIEW_PACKAGE.md`,
   `docs/GF4_DP_01_EXECUTION_MANIFEST.md`, its owner-review package and three
   companion audit/lock documents, and
   `docs/PERIL_DEPENDENCY_MAP.md`.
2. Prefer research-corpus-backed methods; cite sources.
3. Keep sparse event representation; import constants from `scripts/_config.py`.
4. Add tests + docs with every behavior change.
5. Run `./scripts/quality_gate.sh` before every commit. For a macOS ARM64
   setup, reproduce the checked-in explicit environment lock; do not replace
   it with a live solve or edit its package/checksum lines.
6. Keep 100% statement and branch coverage on `scripts`+`run_pipeline` and
   `gucm_aws`+`run_pipeline_aws`, keep the `mypy` static type check clean on
   the same targets, and keep Pylint at 10.00/10 (`scripts/run_pylint.sh`).
7. Push only to `origin`; target `develop`. `main` changes only through the
   promote merge in `docs/RELEASE_PROCESS.md`.
8. Use `docs/AGENT_OPERATING_MODEL.md` for parallel work; preserve single-writer
   ownership for shared contracts, constants, indexes, CI, and dependency files.
9. Apply the accepted GF1/GF2/GF3 governance under the accepted GF0 charter.
   Decision 0006 permits only synthetic/no-primary-data GF4-A checks. Decision
   0010 accepts the research design for
   `GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1`, but imposes a
   hard pre-execution hold. Its candidate sources are H01-scoped proposed roles,
   not a global source or product acceptance. Do not accept provider terms or
   credentials, retrieve data, create a cache, analyze data, claim a scientific
   result, advance GF5, or begin peril-local D2--D7 work. Decision 0011 permits
   only Christopher Melhauser's personal Earthdata account/terms review; an AI
   must not perform it or use its credentials. On 2026-10-04 the
   owner accepted the exact `docs/GF4_DP_01_EXECUTION_MANIFEST.md`, which lifts
   the hold for H01 Stage A only: analysis code tested on synthetic fixtures,
   a new environment lock with NetCDF/GRIB readers, and the configuration
   digest. Stage A was completed on 2026-10-05 (revisions A.1 the same day, A.2 on 2026-10-12, A.3 on 2026-10-14, A.4 on 2026-10-15),
   and Stage B was authorized on 2026-10-05 and completed on 2026-10-14 (files
   verified, ledger `1.0.0` frozen, gate recorded). Stage C was authorized on 2026-10-14 and is complete: all OISST days,
   MERRA-2 months and the ERA5 winds are retained and verified, ledger `1.1.0` is
   frozen, and its gate was recorded on 2026-10-29. Stop there: Stage D needs the
   owner's separate go-ahead. An AI never uses a credential (the AI's public OISST fetch on
   2026-10-21 is disclosed in the manifest, Stage C gate disclosure 4). The companion audit/lock
   records do not accept provider terms, credentials, assets, retention, or
   execution; the owner-review ledger records choices but does not authorize
   execution. A peril science stage,
   primary input, grid choice, schema, or methodology claim still requires an
   accepted GF5 handoff plus a compatible accepted D2--D7 peril-local package.
   This applies to every in-scope peril; each package must declare which
   accepted Global Context Contract roles it consumes or excludes and which
   cross-peril relationships remain diagnostic only.
10. Keep `docs/NEXT_STEPS.md` current: update and date it when a step finishes or changes.

## Never do

1. Add paywalled primary datasets.
2. Add exposure / vulnerability / insured-loss modules.
3. Add earthquake / tsunami / volcanic generation.
4. Materialize dense global event cubes.
5. Invent citations.
6. Use a second git remote or `--no-verify` without explicit user order.
7. Lower coverage `fail_under`, or disable branch coverage, without user sign-off
   and a versioned policy change.
8. Treat a corpus note, a candidate dataset, or a parallel agent's finding as
   authorization to implement science without an accepted decision.
9. Edit the frozen H01 source set (`scripts/__init__.py`, `scripts/_config.py`,
   `scripts/_logging.py`, `scripts/h01/*.py`) without an owner-approved Stage A
   revision; its digest is bound into the Stage D plan.
