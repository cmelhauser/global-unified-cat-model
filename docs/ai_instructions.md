# AI Instructions — GUCM-H v0.0.1

**AI collaborator identity:** Credit all AI work as **theonlymuffinbot**.
Scientific accountability: Christopher Melhauser. Sole remote: `origin`
(`cmelhauser/global-unified-cat-model`). See `docs/GIT_REMOTES.md`.

## Always do

1. Read `README.md`, `AGENTS.md`, `docs/AGENT_HANDOFF.md`, accepted
   `docs/decisions/0004-global-foundation-resequencing.md`,
   `docs/DECISION_REGISTER.md`, and `docs/PLAN.md` before implementing.
   Decision 0004 governs current GF1--GF3 work; Decision 0003 is a paused
   TC-only branch. When Global Foundation work is active, also read
   `docs/GLOBAL_FOUNDATION_PLAN.md` and `docs/PERIL_DEPENDENCY_MAP.md`.
2. Prefer research-corpus-backed methods; cite sources.
3. Keep sparse event representation; import constants from `scripts/_config.py`.
4. Add tests + docs with every behavior change.
5. Run `./scripts/quality_gate.sh` before every commit.
6. Keep 100% coverage on `scripts`+`run_pipeline` and `gucm_aws`+`run_pipeline_aws`.
7. Push only to `origin`; target `v0.0.1` for ongoing work and `main` only
   when stabilizing a release, as specified in `CONTRIBUTING.md`.
8. Use `docs/AGENT_OPERATING_MODEL.md` for parallel work; preserve single-writer
   ownership for shared contracts, constants, indexes, CI, and dependency files.
9. Keep GF1--GF3 and GF5 documentation/evidence work research-only under the
   accepted GF0 charter. A controlled global numerical study requires an
   accepted GF4 package; a peril science stage, primary input, grid choice,
   schema, or methodology claim requires an accepted GF5 handoff plus a
   compatible accepted D2--D7 peril-local package. This applies to every
   in-scope peril; each package must declare which accepted Global Context
   Contract roles it consumes or excludes and which cross-peril relationships
   remain diagnostic only.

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
