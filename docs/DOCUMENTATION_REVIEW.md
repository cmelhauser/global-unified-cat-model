# Repository documentation and handoff review

Review status: passed — documentation and handoff consistency only; no
scientific or data-execution gate changed

Reviewed: 2026-08-25 (supersedes the 2026-08-17 review)

AI contributor: theonlymuffinbot

Reviewed published baseline: `a8ce8bfc8ff07323d10c3ee4c915290aca068514`
(`develop`), identical in tree to `e8f3076af5425c456bea1e682157816e71fd4b3e`
(`main`)

## Scope

This review read every tracked Markdown file in the repository — 155 files
across the root, `docs/`, `docs/decisions/`, `docs/data_inventory/`,
`docs/research_corpus/`, and `tests/` — and checked each against the accepted
Decision 0001--0011 state, the current repository contents, and the live remote
and CI state. It verifies documentation integrity, navigation, and freshness;
it does not re-review provider terms, create or inspect an Earthdata account,
request or retrieve data, or make a scientific conclusion.

It was commissioned specifically to find stale statements after the 2026-08-22
environment-lock refresh, the 2026-08-22 manifest drafting, the 2026-08-23
branch/tag/release restructure, and the 2026-08-24 manifest evidence rebind.

## Verified current state

| Area | Verified statement |
|---|---|
| Decision boundary | GF0/GF1/GF2/GF3 governance and synthetic-only GF4-A are accepted; H01 design is accepted under a hard pre-execution hold. |
| H01 non-actions | No H01 data retrieval, cache, analysis, result, GF5 handoff, or peril-local D2--D7 work is authorized. |
| Owner-only action | Decision 0011 permits only Christopher Melhauser's Earthdata account/terms review. Its evidence remains required before the execution manifest can be completed. |
| Reproducibility | The macOS ARM64 development environment lock was refreshed on 2026-08-22 and its hash, code revision, and seed scope are bound in manifest section 4 as of 2026-08-24. This is an engineering control, not an H01 execution approval. |
| Licensing and attribution | The Unlicense public-domain dedication, the courtesy-credit record, and the composite AI model-provenance statement agree across `LICENSE`, `AUTHORS.md`, `CITATION.cff`, `.zenodo.json`, `docs/MANUSCRIPT_ATTRIBUTION.md`, and every agent entry point. |
| Environment lock | `environment/osx-arm64-explicit.lock` hashes to `bb115841a9b867f6c0ddd28ddfaf8ffe427666b2a8cb38ab7ab28a14e0e08c74`, matching `docs/ENVIRONMENT_LOCK.md`. Python `3.12.14`, Ruff `0.16.4`, and mypy `2.3.1` agree across the lock, `pyproject.toml`, and `.pre-commit-config.yaml`. |
| Release metadata | `pyproject.toml`, `scripts/_config.py` `MODEL_VERSION`, `CITATION.cff`, and `.zenodo.json` all read `0.0.1` and are mutually consistent. The changelog's `[Unreleased]` section is non-empty, so the next release requires an owner version decision. |
| Repository integrity | Local Markdown links, required policy files/phrases, corpus indexing, and release-metadata versions passed `scripts/check_policy_consistency.py`; `git fsck --no-dangling` reported nothing; the working tree is clean and build artifacts remain ignored. |
| Branch, tag, and remote | `origin` is the sole fetch/push remote. `main` (trunk/default) and `develop` (active) are content-identical; `v0.0.1` exists only as an annotated tag at `651811e`. No version-named branch remains. See [RELEASE_PROCESS.md](RELEASE_PROCESS.md). |
| CI | The reviewed baseline is green on both branches: [`develop`](https://github.com/cmelhauser/global-unified-cat-model/actions/runs/32731384309) and [`main`](https://github.com/cmelhauser/global-unified-cat-model/actions/runs/32731479731), both completed 2026-08-24. |
| Quality gate | All eight steps passed locally at the reviewed baseline, including 100% statement and branch coverage on both suites (277 statements / 86 branches substrate; 36 / 6 AWS adapter). |

## Corrections made by this review

1. `README.md` still listed non-negotiable rule 7 as "CI green on `main` / `v*`".
   `v*` is now a **tag** pattern, not a branch pattern, so that rule named a
   branch class CI no longer builds. It now reads `main` / `develop`.
2. `docs/GF4_DP_01_H01_OWNER_REVIEW.md` was the most stale document in the
   repository. Its owner-decision table still recorded the independent reviewer
   as "pending" after the owner named one on 2026-08-22, still asked for the
   lock/code-revision/seed-scope binding completed on 2026-08-24, and still
   asked for a retention confirmation performed on 2026-08-22. Its completion
   ledger likewise predated the 2026-08-22 manifest drafting of the lineage DAG,
   the basin ledger scaffold, and the checksum recording format. All six rows
   now state the current evidence and the genuinely remaining boundary.
3. `docs/GF4_DP_01_EXECUTION_MANIFEST.md` contradicted itself: its section 4
   prose said the manifest binding and code revision/seed scope "remain
   pending" while the table immediately below recorded them. The prose now
   matches the table and names what is actually still pending — the
   configuration digest and reviewer acceptance.
4. `docs/GF4_A_SYNTHETIC_REHEARSAL.md` recorded its 2026-08-11 execution
   environment (Python `3.12.13`, Ruff `0.16.2`) without noting that the control
   digest was later reproduced byte-identically under the refreshed stack. The
   dated environment is deliberately preserved; the later exact-match
   reproductions are now cross-referenced so the record does not read as stale.
5. `AGENTS.md` repository layout omitted `scripts/gf4a_synthetic_rehearsal.py`
   — the module whose SHA-256 is bound as manifest reproducibility evidence —
   along with `scripts/setup_git_remotes.sh` and `.pre-commit-config.yaml`.
   All three are now listed.

## Checked and found current — no change needed

- `docs/GIT_REMOTES.md`, `CONTRIBUTING.md`, `SECURITY.md`, `docs/reproduce.md`,
  `docs/RUN_NOTES.md`, and `docs/ai_instructions.md` already reflect the
  `main`/`develop`/tag structure and the refreshed Python version.
- `docs/DECISION_REGISTER.md` correctly carries Decision 0011 and the H01
  pre-execution hold.
- The 58 `docs/research_corpus/` evidence cards, the `docs/data_inventory/`
  files, and the dated `docs/decisions/` records are frozen-by-design
  artifacts. Their `Date:` fields are authored dates and are correctly not
  updated.
- Remaining `3.12.13` / `0.16.2` / `2.3.0` and superseded-hash mentions appear
  only inside dated historical records (the changelog, the environment-lock
  supersession note, the rehearsal record) and are correctly past-tense.

## Verification commands

The following read-only checks passed during this review before its final
quality gate:

```bash
./scripts/quality_gate.sh
shasum -a 256 environment/osx-arm64-explicit.lock
git fsck --no-dangling
git ls-remote origin
git diff origin/develop origin/main --stat
gh run list --repo cmelhauser/global-unified-cat-model --limit 3
```

Run `./scripts/quality_gate.sh` after any documentation change and before a
commit. A future review must verify CI for the resulting commit separately;
historical green CI is not evidence for a newer SHA.

## Still intentionally open

- Decision 0011 account/terms evidence; exact MERRA-2 terms/access conclusion.
- Exact OISST/ERA5/MERRA-2 asset lists, vintage state, attribution, and
  checksums; owner confirmation of SHA-256 as the checksum algorithm.
- Exact WGS84 basin geometry, names, CRS, and ocean mask; the resulting
  completed support ledger.
- Resolution of all 11 lineage-DAG arrows, each currently `unresolved`.
- The manifest configuration digest.
- Independent reviewer acceptance of the review plan and a completed review.
  The reviewer is named (`theonlymuffinbot`) with a recorded conflict-of-interest
  disclosure, since the named reviewer authored the documents under review.
- Separate owner acceptance of a complete H01 execution manifest.
- The next release version decision across the five version sources.

Do not treat this review, the development lock, or the passed GF4-A rehearsal
as authority to remove any item from this list.
