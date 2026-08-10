# AI Instructions — GUCM-H v0.0.1

**AI collaborator identity:** Credit all AI work as **theonlymuffinbot**.
Scientific accountability: Christopher Melhauser. Sole remote: `origin`
(`cmelhauser/global-unified-cat-model`). See `docs/GIT_REMOTES.md`.

## Always do

1. Read `README.md`, `AGENTS.md`, `docs/AGENT_HANDOFF.md`, accepted
   `docs/decisions/0004-global-foundation-resequencing.md`,
   `docs/decisions/0005-gf3-descriptive-dependence-governance.md`,
   `docs/decisions/0006-gf4a-synthetic-protocol-rehearsal.md`,
   `docs/decisions/0007-gf1-global-variable-governance.md`,
   `docs/decisions/0008-gf2-global-source-role-governance.md`,
   `docs/decisions/0009-gf4dp01-package-preparation-authorization.md`,
   `docs/DECISION_REGISTER.md`, and `docs/PLAN.md` before implementing.
   Decision 0004 governs all-peril sequencing; Decision 0005 accepts GF3
   governance and Decision 0006 permits only the synthetic/no-primary-data
   GF4-A rehearsal. Decisions 0007 and 0008 accept GF1/GF2 governance only;
   Decision 0009 permits preparation of the proposed H01 review package only.
   Decision 0003 is a paused TC-only branch. When Global Foundation work is
   active, also read `docs/GLOBAL_FOUNDATION_PLAN.md`,
   `docs/GF4_DP_01_REVIEW_PACKAGE.md`, and
   `docs/PERIL_DEPENDENCY_MAP.md`.
2. Prefer research-corpus-backed methods; cite sources.
3. Keep sparse event representation; import constants from `scripts/_config.py`.
4. Add tests + docs with every behavior change.
5. Run `./scripts/quality_gate.sh` before every commit.
6. Keep 100% coverage on `scripts`+`run_pipeline` and `gucm_aws`+`run_pipeline_aws`.
7. Push only to `origin`; target `v0.0.1` for ongoing work and `main` only
   when stabilizing a release, as specified in `CONTRIBUTING.md`.
8. Use `docs/AGENT_OPERATING_MODEL.md` for parallel work; preserve single-writer
   ownership for shared contracts, constants, indexes, CI, and dependency files.
9. Apply the accepted GF1/GF2/GF3 governance under the accepted GF0 charter.
   Decision 0006 permits only synthetic/no-primary-data GF4-A checks, and
   Decision 0009 permits only preparation of the proposed
   `GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1` review package.
   The data-bearing GF4-DP study remains unaccepted: do not select a source or
   product, accept terms or credentials, retrieve data, create a cache, choose
   a grid or schema, claim a method or result, or begin peril work. A peril
   science stage, primary input, grid choice, schema, or methodology claim
   requires an accepted GF5 handoff plus a compatible accepted D2--D7
   peril-local package. This applies to every in-scope peril; each package must
   declare which accepted Global Context Contract roles it consumes or excludes
   and which cross-peril relationships remain diagnostic only.

## Never do

1. Add paywalled primary datasets.
2. Add exposure / vulnerability / insured-loss modules.
3. Add earthquake / tsunami / volcanic generation.
4. Materialize dense global event cubes.
5. Invent citations.
6. Use a second git remote or `--no-verify` without explicit user order.
7. Lower coverage `fail_under` without user sign-off and a versioned policy change.
8. Treat a corpus note, a candidate dataset, or a parallel agent's finding as
   authorization to implement science without an accepted decision.
