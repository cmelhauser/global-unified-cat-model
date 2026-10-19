# Repository documentation and handoff review

> **Snapshot of 2026-09-29; superseded for current state by the
> [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) and the
> [CHANGELOG](../CHANGELOG.md).** This record is kept as written. Its gate and
> version statements describe 2026-09-29, before the owner accepted the manifest
> on 2026-10-04 and before `0.2.0` development began.

Review status: passed — documentation, handoff, CLI-help, code-comment, and
coverage consistency only; no scientific or data-execution gate changed

Reviewed: 2026-09-29 (supersedes the 2026-08-25 review)

AI contributor: theonlymuffinbot

Reviewed published baseline: `b93a658ba6e072ad04f925df75605503711a9a47`
(`develop`), one commit ahead of `6c05e01696468812ab2ba327af785f6c59c86006`
(`main`, tag `v0.1.1`). The lead is deliberate: the owner's 2026-09-22
statistical pre-registration is held on `develop` until the basin/ocean-mask
selections land, and both ship together as `0.1.2`.

## Scope

This review covered all 141 tracked Markdown files plus the agent entry points,
every command-line `--help` surface, the code comments and docstrings in
`run_pipeline.py`, `scripts/`, and `aws/`, and the coverage gates.

- The 66 living documents were read in full: root files, `docs/`, the
  `docs/data_inventory/`, `docs/research_corpus/`, and `docs/decisions/`
  indexes, and the `tests/`, `scripts/`, `schemas/`, `environment/`, and `aws/`
  READMEs. Each was checked against the accepted Decision 0001--0011 state, the
  owner determinations of 2026-09-15 and 2026-09-22, the repository contents,
  and the live remote and CI state.
- The 75 frozen-by-design records — the 58 research-corpus cards, the six
  data-inventory product records, and the eleven decision records — were
  checked mechanically: local links, corpus indexing, and dates. They were not
  rewritten.

The review verifies documentation integrity, navigation, and freshness. It
does not re-review provider terms, create or inspect an Earthdata account,
request or retrieve data, or make a scientific conclusion.

It was commissioned to find statements made stale by the 2026-09-15 and
2026-09-22 owner settlements, the `v0.1.0` and `v0.1.1` releases, and the two
H01 option sets added on 2026-09-20 and 2026-09-22.

## Verified current state

| Area | Verified statement |
|---|---|
| Decision boundary | GF0/GF1/GF2/GF3 governance and synthetic-only GF4-A are accepted; the H01 design is accepted under a hard pre-execution hold. |
| H01 non-actions | No H01 data retrieval, cache, analysis, result, GF5 handoff, or peril-local D2--D7 work is authorized. |
| Owner-only items | Three at review time: the Decision 0011 Earthdata account/terms evidence; the exact OISST/ERA5/MERRA-2 terms rows; and the basin/ocean-mask selection. *Update 2026-10-01:* the basin/ocean-mask selection was recorded by owner delegation, leaving two. *Update 2026-10-03:* the terms rows were recorded; the WD retention volume was re-secured and re-verified the same day, leaving one owner-only item, the Decision 0011 evidence. That was recorded the same day, so none remains. |
| Statistical lock | Owner choice 4 was answered on 2026-09-22 and is recorded in manifest section 3; it awaits independent review. It makes an execution seed scope mandatory; the per-stratum seeds are not yet recorded. |
| Reproducibility | Manifest section 4 bindings were re-verified on 2026-09-29: rehearsal module SHA-256 `d554d66b…05da`, control digest `c67c2b8a…3c2c`, and lock SHA-256 `bb115841…0c74` are unchanged. |
| Licensing and attribution | The MIT License notice (relicensed from The Unlicense on 2026-10-14), credit record, and composite AI model-provenance statement agree across `LICENSE`, `AUTHORS.md`, `CITATION.cff`, `.zenodo.json`, `docs/MANUSCRIPT_ATTRIBUTION.md`, and every agent entry point. |
| Environment lock | Python `3.12.14`, Ruff `0.16.4`, and mypy `2.3.1` agree across the lock, `pyproject.toml`, and `.pre-commit-config.yaml`. |
| Release metadata | `pyproject.toml`, `scripts/_config.py` `MODEL_VERSION`, `CITATION.cff`, `.zenodo.json`, and `aws/gucm_aws` all read `0.1.1`. `[Unreleased]` is non-empty by design (see the baseline note). |
| Branch, tag, and remote | `origin` is the sole remote. Annotated tags `v0.0.1`, `v0.1.0`, and `v0.1.1` exist; no version-named branch exists. `main` protection blocks force-pushes and deletion, enforced for administrators. See [RELEASE_PROCESS.md](RELEASE_PROCESS.md). |
| CI | The baseline is green: [`develop` at `b93a658`](https://github.com/cmelhauser/global-unified-cat-model/actions/runs/35742884622) and [`main`/`v0.1.1` at `6c05e01`](https://github.com/cmelhauser/global-unified-cat-model/actions/runs/35725418367), both 2026-09-22. |
| Quality gate | All eight steps pass locally, including 100% statement and branch coverage on both suites. |
| Repository integrity | Local Markdown links, required files and phrases, corpus indexing (58 cards), and release-metadata versions pass `scripts/check_policy_consistency.py`; `git fsck --no-dangling` reports nothing. |

## Corrections made by this review

### Code, `--help`, and tests

1. `run_pipeline.py --help` showed `--from` and `--only` with no description.
   Both now say what they select and that they apply only with `--dry-run`.
2. `scripts/check_policy_consistency.py` ignored `--help` and ran the check. It
   now has a parser with a description.
3. `scripts/setup_git_remotes.sh` ignored its arguments. Running it with
   `--help` would have removed and re-added `origin`. That script and
   `scripts/quality_gate.sh` now print usage for `-h`/`--help` and reject
   unknown arguments.
4. New tests require every option of all three Python CLIs to carry help text.
5. `scripts/_config.py` held an unused `RNG_SEED = 42` that nothing imported.
   After the owner's 2026-09-22 per-stratum PCG64 seed requirement, it could be
   mistaken for an H01 seed, and it contradicted the manifest's 2026-08-24
   "no seed exists" record. It was removed, and a dated correction was added to
   manifest section 4.
6. The two H01 option sets were added to the policy checker's required files.

### Stale status statements

7. Several "next step" passages named only the Decision 0011 action and
   omitted the other two owner-only items:
   - the handoff (immediate objective, the Do-next section, the workstream
     table, the decision-state row, and definition of ready);
   - the README;
   - the readiness audit, the controlled-study package, and the rehearsal
     record.
8. The owner-review ledger was brought up to date:
   - SHA-256 had still read as proposed (it was settled 2026-09-15);
   - the rehearsal's seed scope ("none required") was distinguished from the
     now-required execution seeds;
   - each required owner choice now carries a status marker;
   - the outcome paragraph now lists every open item.
9. The manifest was brought up to date:
   - its "Last drafted: 2026-08-22" header is now a revision history;
   - the older FDR/calendar-year wording is cross-referenced to the 2026-09-22
     season-year and Benjamini--Yekutieli refinements;
   - the `P4` and `P7` rows read as selected.
10. The basin option set still called the statistical lock open.
11. The H01 access audit and design lock now point to the later owner values
    recorded in the manifest.
12. The Decision 0011 owner-only carve-out was added to unqualified
    "no terms or credentials" statements in the living documents: the
    architecture map, the operating model, the literature index, and the
    data-inventory index.
13. `AGENTS.md`:
    - the state date and the repository layout were updated (the two option
      sets were missing);
    - it no longer tells agents to open PRs against `main`.
    `CONTRIBUTING.md`, `docs/GIT_REMOTES.md`, and `docs/ai_instructions.md`
    now agree with the promote-only route to `main`.
14. Release procedure step 1 required green CI on `main` at the commit to be
    tagged, which does not exist until step 4. It now checks `develop`. The tag
    example used the existing `v0.0.1`; it now uses placeholders.

### Other fixes

15. Smaller freshness fixes:
    - the environment README lock date;
    - PLAN's pre-protection branch note and its unscoped release gate;
    - the environment-lock "reviewer identity" gate;
    - the readiness audit's review date, `D2--D11` typo, and missing
      Decision 0011;
    - the decision register's missing Decision 0011;
    - the Global Foundation owner-review reply prompt, which is now a record of
      recorded outcomes;
    - the Phase 1 "next work" pointer;
    - the "Proposed" title of the accepted regionalization framework;
    - the research-protocol and validation status lines;
    - the uncertainty-taxonomy rule scope;
    - the incomplete data-inventory index;
    - the README documentation table, which was missing three H01 records.
16. The pre-registration option set gave the Benjamini--Yekutieli harmonic
    factor for 128 tests as about 5.8; it is about 5.4 (H₁₂₈ ≈ 5.43). This was
    corrected inline and dated. It changes no selection.

## Content tensions left for the independent reviewer

These are scientific consistency questions, not stale text. This review does
not resolve them:

- The owner's `P6-a` puts climate regimes out of H01 scope. The GF3 dependence
  protocol and the Global Foundation owner review still describe
  climate-regime stability checks as required safeguards.
- The design lock and the accepted review package list four transform IDs
  (raw, seasonally adjusted, trend-sensitive, detrended). The owner-recorded
  family has three (raw, season-adjusted, linearly detrended).
- The design lock's "replicated descriptive" class requires eligible
  spatial-transfer checks. The owner's `P7` criteria do not mention them.

## Checked and found current — no change needed

- `SECURITY.md`, `AUTHORS.md`, `CODE_OF_CONDUCT.md`, `CITATION.cff`,
  `.zenodo.json`, the GitHub templates, `docs/methodology.md`,
  `docs/RUN_NOTES.md`, `docs/reproduce.md`, `docs/MANUSCRIPT_ATTRIBUTION.md`,
  `docs/decisions/README.md`, and the lineage audit.
- The dated historical mentions of `3.12.13`, `0.16.2`, and superseded hashes
  are correctly past-tense.
- Code comments and docstrings match behaviour. The Decision 0006 rehearsal
  module was deliberately not edited, because its SHA-256 is manifest-bound.

## Verification commands

```bash
QUALITY_GATE_FORCE=1 ./scripts/quality_gate.sh
shasum -a 256 environment/osx-arm64-explicit.lock scripts/gf4a_synthetic_rehearsal.py
git fsck --no-dangling
git ls-remote origin
gh run list --repo cmelhauser/global-unified-cat-model --limit 4
```

Run `./scripts/quality_gate.sh` after any documentation change and before a
commit. A future review must verify CI for the resulting commit separately;
historical green CI is not evidence for a newer SHA.

## Still intentionally open

- The owner-only items: the Decision 0011 Earthdata evidence, and the exact
  OISST/ERA5/MERRA-2 asset lists, vintage state, and attribution. The
  basin/ocean-mask selection (owner choice 3) was recorded on 2026-10-01, and
  its divides passed a coastline check on 2026-10-02.
- The completed ledger: the frozen static water sets and the ledger digest.
  The sea-ice/error rule and the operator order were selected on 2026-10-01,
  and the source-support rows and membership rules were recorded on
  2026-10-03.
- Resolution of all 11 lineage-DAG arrows, each `unresolved` at review time.
  *Update 2026-10-01:* evidence was drafted for six; all eleven still await
  review.
- The execution per-stratum seeds and the manifest configuration digest.
- The named reviewer's (`theonlymuffinbot`) acceptance of the review plan, and
  a completed independent review. The review covers the recorded statistical
  pre-registration and the content tensions above.
- Separate owner acceptance of a complete H01 execution manifest.
- Promotion of `develop` as `0.1.2` once the basin selections are recorded
  (done 2026-10-01; see the changelog).

Do not treat this review, the development lock, or the passed GF4-A rehearsal
as authority to remove any item from this list.
